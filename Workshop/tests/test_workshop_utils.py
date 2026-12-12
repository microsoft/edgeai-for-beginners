import importlib.util
import sys
import types
import unittest
from pathlib import Path
from unittest.mock import patch


MODULE_PATH = Path(__file__).parents[1] / "samples" / "utils" / "workshop_utils.py"


class FakeManager:
    def __init__(self, alias):
        self.endpoint = "http://localhost:50000/v1"
        self.api_key = "local-key"
        self.model_id = alias

    def get_model_info(self, alias):
        return types.SimpleNamespace(id=self.model_id)


class WorkshopUtilsTests(unittest.TestCase):
    def test_endpoint_override_is_normalized_without_passing_to_manager(self):
        client_args = {}

        def fake_openai(**kwargs):
            client_args.update(kwargs)
            return object()

        openai_module = types.ModuleType("openai")
        openai_module.OpenAI = fake_openai
        foundry_module = types.ModuleType("foundry_local")
        foundry_module.FoundryLocalManager = FakeManager

        spec = importlib.util.spec_from_file_location("workshop_utils_test", MODULE_PATH)
        module = importlib.util.module_from_spec(spec)
        with patch.dict(
            sys.modules,
            {"openai": openai_module, "foundry_local": foundry_module},
        ):
            spec.loader.exec_module(module)
            manager, _, model_id = module.get_client(
                "phi-4-mini", endpoint="http://localhost:12345/"
            )

        self.assertIsInstance(manager, FakeManager)
        self.assertEqual(model_id, "phi-4-mini")
        self.assertEqual(client_args["base_url"], "http://localhost:12345/v1")

    def test_endpoint_override_keeps_existing_v1_suffix(self):
        client_args = {}
        openai_module = types.ModuleType("openai")
        openai_module.OpenAI = lambda **kwargs: client_args.update(kwargs) or object()
        foundry_module = types.ModuleType("foundry_local")
        foundry_module.FoundryLocalManager = FakeManager

        spec = importlib.util.spec_from_file_location("workshop_utils_test", MODULE_PATH)
        module = importlib.util.module_from_spec(spec)
        with patch.dict(
            sys.modules,
            {"openai": openai_module, "foundry_local": foundry_module},
        ):
            spec.loader.exec_module(module)
            module.get_client("phi-4-mini", endpoint="http://localhost:12345/v1")

        self.assertEqual(client_args["base_url"], "http://localhost:12345/v1")


if __name__ == "__main__":
    unittest.main()
