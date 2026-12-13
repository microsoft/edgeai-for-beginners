import importlib.util
import tempfile
import unittest
from pathlib import Path


SCRIPT_PATH = Path(__file__).parents[1] / "scripts" / "lint_markdown_cli.py"
SPEC = importlib.util.spec_from_file_location("lint_markdown_cli_test", SCRIPT_PATH)
CLI_LINTER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CLI_LINTER)


class FoundryCliLinterTests(unittest.TestCase):
    def scan(self, content):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.md"
            path.write_text(content, encoding="utf-8")
            return CLI_LINTER.scan_markdown(path)

    def test_supported_model_subcommands_are_not_flagged(self):
        content = """```bash
foundry model info phi-4-mini
foundry model download phi-4-mini
foundry model unload phi-4-mini
```"""

        self.assertEqual(self.scan(content), [])

    def test_deprecated_model_run_form_is_still_flagged(self):
        content = """```bash
foundry model run phi-4-mini
```"""

        self.assertEqual(len(self.scan(content)), 1)


if __name__ == "__main__":
    unittest.main()
