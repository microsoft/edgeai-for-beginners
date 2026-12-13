"""Workshop Utilities for Foundry Local Samples.

Centralizes:
  * Cached manager + client creation (avoid repeated init work)
  * Simple chat helper returning (text, usage)
  * Optional usage printing (guarded by SHOW_USAGE=1)
  * Basic retry logic for transient errors

Environment Variables:
  SHOW_USAGE=1               -> Print token usage when available
  FOUNDRY_LOCAL_ALIAS=<name> -> Default single-model alias (used by some samples)
  FOUNDRY_LOCAL_ENDPOINT=<url> -> Use an existing OpenAI-compatible service (optional)
  FOUNDRY_LOCAL_BIND_URL=<url>  -> Bind the local SDK web service to a custom URL

SDK Reference:
  https://github.com/microsoft/Foundry-Local
  https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

NOTE: Workshop requires foundry-local-sdk 2.5.0 and openai.
"""
from __future__ import annotations
from typing import Dict, Tuple, List, Any, Optional
import ipaddress
import os, time, logging
from urllib.parse import urlsplit
from openai import OpenAI
try:
    from foundry_local_sdk import Configuration, FoundryLocalManager
except ImportError:
    raise ImportError(
        "foundry-local-sdk 2.5.0 is required. Install with: "
        "pip install foundry-local-sdk==2.5.0"
    )

_LOGGER = logging.getLogger("workshop_utils")
if not _LOGGER.handlers:
    _h = logging.StreamHandler()
    _h.setFormatter(logging.Formatter("[workshop] %(levelname)s: %(message)s"))
    _LOGGER.addHandler(_h)
_LOGGER.setLevel(logging.INFO)

# Simple in-memory cache: alias + endpoint -> (optional manager, client, model_id)
_CACHE: Dict[str, Tuple[Optional[FoundryLocalManager], OpenAI, str]] = {}
_MANAGER: Optional[FoundryLocalManager] = None
_CONFIGURED_BIND_URL: Optional[str] = None


def _normalize_service_url(endpoint: Optional[str]) -> Optional[str]:
    """Return a service root URL without a trailing OpenAI API path."""
    if not endpoint:
        return None
    service_url = endpoint.rstrip("/")
    if service_url.endswith("/v1"):
        service_url = service_url[:-3]
    return service_url


def _api_base_url(endpoint: str) -> str:
    """Return an OpenAI-compatible API base URL with a /v1 suffix."""
    base_url = endpoint.rstrip("/")
    return base_url if base_url.endswith("/v1") else f"{base_url}/v1"


def _validate_remote_endpoint(endpoint: str) -> None:
    """Require TLS for remote services while allowing local loopback HTTP."""
    parsed = urlsplit(endpoint)
    if parsed.scheme == "https" and parsed.hostname:
        return

    is_loopback = parsed.hostname == "localhost"
    if parsed.hostname:
        try:
            is_loopback = ipaddress.ip_address(parsed.hostname).is_loopback
        except ValueError:
            pass

    if parsed.scheme != "http" or not is_loopback:
        raise ValueError(
            "FOUNDRY_LOCAL_ENDPOINT must use HTTPS unless it targets localhost "
            "or a loopback IP address."
        )


def _resolve_remote_model_id(client: OpenAI, alias: str) -> str:
    """Resolve an alias only when the remote service exposes one unique variant."""
    model_ids = [item.id for item in client.models.list().data]
    if alias in model_ids:
        return alias

    variants = [model_id for model_id in model_ids if model_id.startswith(f"{alias}-")]
    if len(variants) == 1:
        return variants[0]
    if not variants:
        raise ValueError(
            f"Remote service has no model matching {alias!r}; "
            "set the model alias to an exact ID returned by /v1/models."
        )
    raise ValueError(
        f"Remote service has multiple variants for {alias!r}; "
        "set the model alias to an exact ID returned by /v1/models."
    )


def _get_manager(bind_url: Optional[str]) -> FoundryLocalManager:
    """Initialize the SDK singleton once, with its OpenAI-compatible web service."""
    global _MANAGER, _CONFIGURED_BIND_URL

    service_url = _normalize_service_url(bind_url)
    if _MANAGER is None:
        web_config = Configuration.WebService(
            urls=service_url or "http://127.0.0.1:0"
        )
        config = Configuration(
            app_name="edgeai-for-beginners-workshop",
            web=web_config,
        )
        FoundryLocalManager.initialize(config)
        _MANAGER = FoundryLocalManager.instance
        _MANAGER.start_web_service()
        _CONFIGURED_BIND_URL = service_url
    elif service_url and service_url != _CONFIGURED_BIND_URL:
        raise RuntimeError(
            "Foundry Local SDK is already initialized with a different bind URL; "
            "set FOUNDRY_LOCAL_BIND_URL before the first model is initialized."
        )

    return _MANAGER

def get_client(
    alias: str, endpoint: Optional[str] = None
) -> Tuple[Optional[FoundryLocalManager], OpenAI, str]:
    """Return (optional manager, OpenAI client, resolved model ID) with caching.
    
    With no endpoint, this initializes Foundry Local in-process, starts its
    optional web service, then downloads and loads the requested catalog model.
    If endpoint is set, it connects to an existing OpenAI-compatible service and
    resolves the model ID from that service's /v1/models response.
    
    Args:
        alias: Model alias to initialize (e.g., 'phi-4-mini', 'phi-3.5-mini')
        endpoint: Existing OpenAI-compatible endpoint (from FOUNDRY_LOCAL_ENDPOINT)
    
    Returns:
        Tuple of (FoundryLocalManager or None, OpenAI client, resolved model_id)
    
    Raises:
        RuntimeError: If manager initialization or model loading fails
    
    Note:
        By using an alias, the most suitable model variant will be selected
        for the user's hardware (CUDA, NPU, or CPU optimized). For an existing
        remote service, an alias must resolve to one variant; otherwise pass the
        exact model ID returned by that service's /v1/models endpoint.
    """
    bind_url = os.getenv("FOUNDRY_LOCAL_BIND_URL") if not endpoint else None
    cache_endpoint = _normalize_service_url(endpoint or bind_url)
    cache_key = f"{alias}:{cache_endpoint or 'default'}"
    if cache_key in _CACHE:
        return _CACHE[cache_key]
    
    try:
        if endpoint:
            _validate_remote_endpoint(endpoint)
            service_endpoint = _api_base_url(endpoint)
            client = OpenAI(base_url=service_endpoint, api_key="none")
            model_id = _resolve_remote_model_id(client, alias)
            manager = None
        else:
            manager = _get_manager(bind_url)
            model = manager.catalog.get_model(alias)
            if model is None:
                raise ValueError(
                    f"Model alias '{alias}' was not found in the Foundry Local catalog"
                )
            model.download()
            model.load()
            model_id = model.id
            service_endpoint = _api_base_url(manager.urls[0])
            client = OpenAI(base_url=service_endpoint, api_key="none")

        _CACHE[cache_key] = (manager, client, model_id)
        _LOGGER.info(f"✓ Initialized Foundry Local client: '{alias}' -> '{model_id}'")
        _LOGGER.info(f"  Endpoint: {service_endpoint}")
        return manager, client, model_id
        
    except Exception as e:
        _LOGGER.error(f"✗ Failed to initialize client for alias '{alias}': {e}")
        _LOGGER.error("✗ Ensure Foundry Local is installed and the model alias is available")
        raise RuntimeError(f"Client initialization failed for '{alias}': {e}") from e

def qwen3_no_think_messages(alias: str, messages: List[dict]) -> List[dict]:
    """Return copied messages with Qwen3's /no_think switch on the latest user turn."""
    prepared = [dict(message) for message in messages]
    if "qwen3" not in alias.casefold():
        return prepared

    for message in reversed(prepared):
        if message.get("role") == "user" and isinstance(message.get("content"), str):
            content = message["content"].rstrip()
            if not content.endswith("/no_think"):
                message["content"] = f"{content}\n/no_think"
            break
    return prepared


def warn_if_incomplete_response(text: Optional[str], finish_reason: Optional[str]) -> None:
    """Print a visible warning when a completion is empty or reaches its token limit."""
    has_text = bool(text and text.strip())
    if finish_reason == "length":
        if has_text:
            print(
                "[WARN] The model reached its output limit, so this answer may be "
                "incomplete. Try a shorter prompt or increase max_tokens."
            )
        else:
            print(
                "[WARN] The model reached its output limit before returning visible "
                "text. Try a shorter prompt or increase max_tokens."
            )
    elif not has_text:
        print(
            "[WARN] The model returned no visible answer. Try a shorter prompt or "
            "ask again."
        )


def chat_once(
    alias: str,
    messages: List[dict],
    *,
    disable_qwen3_thinking: bool = False,
    **kwargs,
) -> Tuple[str, Any]:
    """Execute a single chat completion using Foundry Local, returning (text, usage).

    This follows the official OpenAI SDK pattern with Foundry Local:
    - Uses the OpenAI client configured for local Foundry service
    - Supports streaming and non-streaming completions
    - Retries on transient exceptions (network / load) if RETRY_ON_FAIL=1
    - Uses exponential backoff for retries
    
    Args:
        alias: Model alias to use (e.g., 'phi-4-mini', 'qwen2.5-0.5b')
        messages: Chat messages in OpenAI format [{'role': 'user', 'content': '...'}]
        disable_qwen3_thinking: Add Qwen3's documented /no_think soft switch to the
            latest user message. This is opt-in because reasoning behavior is model-specific.
        **kwargs: Additional parameters for chat.completions.create
                 (max_tokens, temperature, stream, etc.)
    
    Returns:
        Tuple of (response_text, usage_object)
    
    Environment Variables:
        RETRY_ON_FAIL: Enable retry logic (default: "1")
        RETRY_BACKOFF: Initial retry delay in seconds (default: "1.0")
        SHOW_USAGE: Print token usage statistics (default: "0")
        FOUNDRY_LOCAL_ENDPOINT: Existing OpenAI-compatible service (optional)
        FOUNDRY_LOCAL_BIND_URL: Local SDK service bind URL (optional)
    
    Example:
        >>> text, usage = chat_once(
        ...     'phi-4-mini',
        ...     messages=[{'role': 'user', 'content': 'What is AI?'}],
        ...     max_tokens=100,
        ...     temperature=0.7
        ... )
    """
    retries = 1 if os.getenv("RETRY_ON_FAIL", "1") == "1" else 0
    delay = float(os.getenv("RETRY_BACKOFF", "1.0"))
    endpoint = os.getenv("FOUNDRY_LOCAL_ENDPOINT")
    attempt = 0
    last_exception = None
    
    while True:
        attempt += 1
        try:
            # Get cached client and model ID
            _, client, model_id = get_client(alias, endpoint=endpoint)
            
            # Call OpenAI-compatible chat completion API
            # The client may target the local SDK service or an existing endpoint.
            request_messages = (
                qwen3_no_think_messages(alias, messages)
                if disable_qwen3_thinking
                else messages
            )
            resp = client.chat.completions.create(
                model=model_id, messages=request_messages, **kwargs
            )
            
            if not resp.choices:
                raise RuntimeError("No completion choices returned from model")
            
            choice = resp.choices[0]
            text = choice.message.content or ""
            usage = getattr(resp, "usage", None)
            warn_if_incomplete_response(text, getattr(choice, "finish_reason", None))
            
            if os.getenv("SHOW_USAGE") == "1" and usage:
                print_usage(usage)
            
            return text, usage
            
        except Exception as e:  # noqa: BLE001 broad for demo simplicity
            last_exception = e
            if attempt > retries:
                _LOGGER.error(f"✗ chat_once failed after {attempt} attempts: {e}")
                _LOGGER.error(f"  Check if model '{alias}' is available: foundry model list")
                raise
            _LOGGER.warning("⚠ chat_once attempt %d failed (%s); retrying in %.1fs", attempt, e, delay)
            time.sleep(delay)
            delay *= 2  # Exponential backoff

def print_usage(usage: Any) -> None:
    """Pretty print token usage object if present."""
    try:
        total = getattr(usage, "total_tokens", None)
        comp = getattr(usage, "completion_tokens", None)
        prompt = getattr(usage, "prompt_tokens", None)
        print(f"[USAGE] prompt={prompt} completion={comp} total={total}")
    except Exception:  # pragma: no cover - defensive
        print(f"[USAGE] raw={usage}")

__all__ = [
    "get_client",
    "chat_once",
    "print_usage",
    "qwen3_no_think_messages",
    "warn_if_incomplete_response",
]
