import asyncio
import ast
import importlib
import json
import sys
from pathlib import Path
from unittest.mock import patch

import pytest
from ollama import AsyncClient, ChatResponse, Message


WORKFLOWS = Path(__file__).resolve().parents[1] / "02.Workflow-MultiAgent"
NOTEBOOKS = Path(__file__).resolve().parents[1] / "01.BasicAgent"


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
