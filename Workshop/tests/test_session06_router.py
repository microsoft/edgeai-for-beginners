import importlib.util
import io
import sys
import types
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch


ROUTER_PATH = (
    Path(__file__).resolve().parents[1]
    / "samples"
    / "session06"
    / "models_router.py"
)


class Session06RouterTests(unittest.TestCase):
    def setUp(self):
        self.calls = []
        utils_package = types.ModuleType("utils")
        utils_package.__path__ = []
        workshop_utils = types.ModuleType("utils.workshop_utils")

        def fake_chat_once(alias, messages, **kwargs):
            self.calls.append((alias, messages, kwargs))
            return "summary", None

        workshop_utils.chat_once = fake_chat_once
        spec = importlib.util.spec_from_file_location(
            "session06_router_test", ROUTER_PATH
        )
        self.router = importlib.util.module_from_spec(spec)
        with patch.dict(
            sys.modules,
            {"utils": utils_package, "utils.workshop_utils": workshop_utils},
        ):
            spec.loader.exec_module(self.router)

    def test_qwen3_summary_disables_thinking_and_raises_output_budget(self):
        with redirect_stdout(io.StringIO()):
            self.router.route("Summarize this short paragraph")

        alias, _, options = self.calls[-1]
        self.assertEqual(alias, "qwen3-0.6b")
        self.assertTrue(options["disable_qwen3_thinking"])
        self.assertEqual(options["max_tokens"], 512)

    def test_non_qwen3_route_keeps_the_default_output_budget(self):
        with redirect_stdout(io.StringIO()):
            self.router.route("Refactor this function")

        alias, _, options = self.calls[-1]
        self.assertEqual(alias, "qwen2.5-coder-0.5b")
        self.assertTrue(options["disable_qwen3_thinking"])
        self.assertEqual(options["max_tokens"], 200)


if __name__ == "__main__":
    unittest.main()
