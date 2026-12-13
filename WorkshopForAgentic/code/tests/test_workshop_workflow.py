import asyncio
import ast
import contextlib
import hashlib
import importlib
import json
import pickle
import sys
import types
from pathlib import Path
from unittest.mock import patch

import pytest
from ollama import AsyncClient, ChatResponse, Message


WORKFLOWS = Path(__file__).resolve().parents[1] / "02.Workflow-MultiAgent"
NOTEBOOKS = Path(__file__).resolve().parents[1] / "01.BasicAgent"
AUDIO = Path(__file__).resolve().parents[1] / "03.GenerationAudio"


def load_podcast_audio(monkeypatch):
    monkeypatch.syspath_prepend(str(AUDIO))
    monkeypatch.delitem(sys.modules, "podcast_audio", raising=False)
    return importlib.import_module("podcast_audio")


def test_podcast_audio_splits_script_into_speaker_turns(monkeypatch):
    audio = load_podcast_audio(monkeypatch)
    script = (
        "Here is your script:\n"
        "Speaker 1: Welcome to the show, Ken.\n"
        "Speaker 2： Thanks, Lucy. It’s great to be here.\n"
        "We have a lot to cover today.\n"
        "Speaker 2: Let's start with small models.\n"
        "speaker 1:\n"
    )
    assert audio.parse_turns(script) == [
        ("Speaker 1", "Welcome to the show, Ken."),
        ("Speaker 2", "Thanks, Lucy. It's great to be here. We have a lot to cover today. Let's start with small models."),
    ]


def test_podcast_audio_requires_official_voice_presets(monkeypatch, tmp_path):
    audio = load_podcast_audio(monkeypatch)
    (tmp_path / "en-Emma_woman.pt").write_bytes(b"")
    voices = audio.resolve_voices({"Speaker 1"}, tmp_path, audio.DEFAULT_VOICES)
    assert voices == {"Speaker 1": tmp_path / "en-Emma_woman.pt"}
    assert not audio.is_official_voice("en-Emma_woman", b"")
    with pytest.raises(FileNotFoundError, match="en-Carter_man.*Available voices: en-Emma_woman"):
        audio.resolve_voices({"Speaker 2"}, tmp_path, audio.DEFAULT_VOICES)
    with pytest.raises(ValueError, match="No voice assigned to Speaker 3"):
        audio.resolve_voices({"Speaker 3"}, tmp_path, audio.DEFAULT_VOICES)


def fake_voice_loader(monkeypatch, on_safe_load=None):
    """Replace torch/transformers with fakes that record the bytes each load receives."""
    calls = []

    def load(file, map_location=None, weights_only=True):
        calls.append((file.read(), weights_only))
        if weights_only:
            if on_safe_load:
                on_safe_load()
            raise pickle.UnpicklingError("Can only SETITEMS for dict")
        return "prompt"

    torch = types.ModuleType("torch")
    torch.load = load
    torch.serialization = types.SimpleNamespace(safe_globals=contextlib.nullcontext)
    cache_utils = types.ModuleType("transformers.cache_utils")
    cache_utils.DynamicCache = object
    modeling_outputs = types.ModuleType("transformers.modeling_outputs")
    modeling_outputs.BaseModelOutputWithPast = object
    for name, module in {
        "torch": torch,
        "transformers": types.ModuleType("transformers"),
        "transformers.cache_utils": cache_utils,
        "transformers.modeling_outputs": modeling_outputs,
    }.items():
        monkeypatch.setitem(sys.modules, name, module)
    return calls


def test_unapproved_voice_bytes_never_reach_unsafe_loader(monkeypatch, tmp_path):
    audio = load_podcast_audio(monkeypatch)
    calls = fake_voice_loader(monkeypatch)
    preset = tmp_path / "en-Emma_woman.pt"
    preset.write_bytes(b"tampered")
    with pytest.raises(RuntimeError, match="isn't a verified official voice preset"):
        audio.load_voice_prompt(preset, "cpu")
    assert calls == [(b"tampered", True)]


def test_voice_preset_change_after_read_cannot_change_loaded_bytes(monkeypatch, tmp_path):
    audio = load_podcast_audio(monkeypatch)
    preset = tmp_path / "en-Emma_woman.pt"
    preset.write_bytes(b"approved")
    monkeypatch.setitem(audio.OFFICIAL_VOICE_SHA256, "en-Emma_woman", hashlib.sha256(b"approved").hexdigest())
    calls = fake_voice_loader(monkeypatch, on_safe_load=lambda: preset.write_bytes(b"swapped"))
    assert audio.load_voice_prompt(preset, "cpu") == "prompt"
    assert calls == [(b"approved", True), (b"approved", False)]


@pytest.mark.parametrize("notebook", sorted(NOTEBOOKS.glob("*.ipynb")), ids=lambda path: path.name)
def test_notebook_cells_with_mocked_ollama(notebook, monkeypatch):
    monkeypatch.setenv("OLLAMA_CHAT_MODEL_ID", "qwen3:8b")
    monkeypatch.chdir(NOTEBOOKS)

    async def fake_chat(self, *args, **kwargs):
        return ChatResponse(model="qwen3:8b", message=Message(role="assistant", content="Mock answer"), done=True)

    async def run():
        namespace = {"__name__": "__main__"}
        cells = json.loads(notebook.read_text(encoding="utf-8"))["cells"]
        with patch.object(AsyncClient, "chat", fake_chat):
            for cell in cells:
                if cell["cell_type"] == "code":
                    code = compile("".join(cell["source"]), str(notebook), "exec", flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)
                    result = eval(code, namespace)
                    if result is not None:
                        await result

    asyncio.run(run())


@pytest.mark.parametrize("directory", ["02.WorkflowDevUI", "03.Application"])
def test_review_reject_then_approve(directory, monkeypatch):
    monkeypatch.setenv("OLLAMA_CHAT_MODEL_ID", "qwen3:8b")
    monkeypatch.syspath_prepend(str(WORKFLOWS / directory))
    for name in list(sys.modules):
        if name == "workflow" or name.startswith(("workflow.", "search_agent", "generate_script_agent")):
            monkeypatch.delitem(sys.modules, name)
    module = importlib.import_module("workflow")
    workflow = module.workflow
    scripts = iter(["Research findings", "First draft", "Revised draft"])

    async def fake_chat(self, *args, stream=False, **kwargs):
        text = next(scripts)
        response = ChatResponse(model="qwen3:8b", message=Message(role="assistant", content=text), done=True)
        if stream:
            async def parts():
                yield response
            return parts()
        return response

    async def run():
        with patch.object(AsyncClient, "chat", fake_chat):
            events = [event async for event in workflow.run("topic", stream=True)]
            request = next(event for event in events if event.type == "request_info")
            assert request.data.generated_script == "First draft"
            events = [event async for event in workflow.run(stream=True, responses={request.request_id: "shorter"})]
            request = next(event for event in events if event.type == "request_info")
            assert request.data.generated_script == "Revised draft"
            events = [event async for event in workflow.run(stream=True, responses={request.request_id: "yes"})]
            assert any(event.type == "output" and event.data == "Revised draft" for event in events)

    asyncio.run(run())


def test_console_saves_only_approved_script(monkeypatch, tmp_path):
    monkeypatch.setenv("OLLAMA_CHAT_MODEL_ID", "qwen3:8b")
    monkeypatch.syspath_prepend(str(WORKFLOWS / "03.Application"))
    monkeypatch.chdir(tmp_path)
    for name in list(sys.modules):
        if name in ("workflow", "podcast_app") or name.startswith(("workflow.", "search_agent", "generate_script_agent")):
            monkeypatch.delitem(sys.modules, name)
    app = importlib.import_module("podcast_app")
    replies = iter(["topic", "shorter", "yes"])
    monkeypatch.setattr("builtins.input", lambda _: next(replies))
    scripts = iter(["Research findings", "First draft", "Revised draft"])

    async def fake_chat(self, *args, stream=False, **kwargs):
        response = ChatResponse(model="qwen3:8b", message=Message(role="assistant", content=next(scripts)), done=True)
        if stream:
            async def parts():
                yield response
            return parts()
        return response

    with patch.object(AsyncClient, "chat", fake_chat):
        asyncio.run(app.main())
    assert (tmp_path / "podcast.txt").read_text() == "Revised draft"
