#!/usr/bin/env python3
# Copyright (c) Microsoft Corporation. All rights reserved.
# Licensed under the MIT License.

import os
import sys
from openai import OpenAI

from foundry_local_sdk import Configuration, FoundryLocalManager


def create_azure_client():
    """Create Azure OpenAI client."""
    azure_endpoint = os.environ.get("AZURE_OPENAI_ENDPOINT")
    azure_api_key = os.environ.get("AZURE_OPENAI_API_KEY")
    azure_api_version = os.environ.get("AZURE_OPENAI_API_VERSION", "2024-08-01-preview")
    
    if not azure_endpoint or not azure_api_key:
        raise ValueError("Azure OpenAI endpoint and API key are required")
    
    model = os.environ.get("MODEL", "your-deployment-name")
    client = OpenAI(
        base_url=f"{azure_endpoint}/openai",
        api_key=azure_api_key,
        default_query={"api-version": azure_api_version},
    )
    
    return client, model


def create_foundry_client():
    """Create Foundry Local client with SDK management."""
    alias = os.environ.get("MODEL", "qwen3-0.6b")
    FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-02"))
    manager = FoundryLocalManager.instance
    local_model = manager.catalog.get_model(alias)
    local_model.download()
    local_model.load()
    manager.start_web_service()
    client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
    return client, local_model.id, manager, local_model


def main():
    """SDK integration example for Azure OpenAI and Foundry Local."""
    # Mode selection:
    # - Azure OpenAI: set AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY
    # - Foundry Local (default): uses FoundryLocalManager or fallback configuration
    
    azure_endpoint = os.environ.get("AZURE_OPENAI_ENDPOINT")
    azure_api_key = os.environ.get("AZURE_OPENAI_API_KEY")
    
    try:
        manager = local_model = None
        model_alias = None
        if azure_endpoint and azure_api_key:
            print("Using Azure OpenAI...")
            client, model = create_azure_client()
        else:
            print("Using Foundry Local...")
            model_alias = os.environ.get("MODEL", "qwen3-0.6b")
            client, model, manager, local_model = create_foundry_client()
        
        print(f"Model: {model}")
        
        # Create chat completion with streaming
        print("\nGenerating response...")
        messages = [
            {
                "role": "user",
                "content": "Say hello from the SDK quickstart and explain what Foundry Local is.",
            }
        ]
        max_tokens = 200
        if model_alias and "qwen3" in model_alias.casefold():
            # Ask Qwen3 for a direct answer and leave room for visible text.
            messages[0]["content"] += "\n/no_think"
            max_tokens = max(max_tokens, 512)

        stream = client.chat.completions.create(
            model=model,
            messages=messages,
            max_tokens=max_tokens,
            stream=True
        )
        
        print("\nResponse:")
        streamed_text = ""
        finish_reason = None
        for chunk in stream:
            if chunk.choices:
                choice = chunk.choices[0]
                finish_reason = getattr(choice, "finish_reason", None) or finish_reason
                content = getattr(choice.delta, "content", None)
                if content:
                    print(content, end="", flush=True)
                    streamed_text += content
        print("\n")
        if finish_reason == "length":
            if streamed_text.strip():
                print(
                    "[WARN] The model reached its output limit, so this answer may "
                    "be incomplete. Try a shorter prompt or increase max_tokens."
                )
            else:
                print(
                    "[WARN] The model reached its output limit before returning "
                    "visible text. Try a shorter prompt or increase max_tokens."
                )
        elif not streamed_text.strip():
            print(
                "[WARN] The model returned no visible answer. Try a shorter prompt "
                "or ask again."
            )
        
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
    finally:
        if manager is not None:
            client.close()
            manager.stop_web_service()
            local_model.unload()
            manager.close()


if __name__ == "__main__":
    main()
