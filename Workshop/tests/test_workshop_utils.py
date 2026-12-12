import importlib.util
import sys
import types
import unittest
from pathlib import Path
from unittest.mock import patch


MODULE_PATH = Path(__file__).parents[1] / "samples" / "utils" / "workshop_utils.py"


class FakeManager:
    instance = None
    initialized_with = None

    @classmethod
    def initialize(cls, config):
        cls.initialized_with = config
        cls.instance = cls()

    def __init__(self):
        self.urls = None
        self.catalog = FakeCatalog()
        self.web_service_started = False

    def start_web_service(self):
        self.web_service_started = True
        self.urls = ["http://localhost:50000"]


class FakeModel:
    def __init__(self, alias):
        self.id = f"resolved-{alias}"
        self.downloaded = False
        self.loaded = False

    def download(self):
        self.downloaded = True

    def load(self):
        self.loaded = True


class FakeCatalog:
    def __init__(self):
        self.models = {}

    def get_model(self, alias):
        return self.models.setdefault(alias, FakeModel(alias))


class FakeConfiguration:
    def __init__(self, **kwargs):
        self.kwargs = kwargs


class WorkshopUtilsTests(unittest.TestCase):
    def test_chat_once_uses_resolved_variant_id(self):
        request_args = {}

        def fake_create(**kwargs):
            request_args.update(kwargs)
            return types.SimpleNamespace(
                choices=[
                    types.SimpleNamespace(
                        message=types.SimpleNamespace(content="answer")
                    )
                ],
                usage=None,
            )

        fake_client = types.SimpleNamespace(
            chat=types.SimpleNamespace(
                completions=types.SimpleNamespace(create=fake_create)
            )
        )
        openai_module = types.ModuleType("openai")
        openai_module.OpenAI = lambda **kwargs: fake_client
        foundry_module = types.ModuleType("foundry_local_sdk")
        foundry_module.FoundryLocalManager = FakeManager
        foundry_module.Configuration = FakeConfiguration

        spec = importlib.util.spec_from_file_location("workshop_utils_test", MODULE_PATH)
        module = importlib.util.module_from_spec(spec)
        with patch.dict(
            sys.modules,
            {"openai": openai_module, "foundry_local_sdk": foundry_module},
        ), patch.dict("os.environ", {"RETRY_ON_FAIL": "0"}):
            spec.loader.exec_module(module)
            text, usage = module.chat_once(
                "phi-4-mini",
                messages=[{"role": "user", "content": "hello"}],
            )

        self.assertEqual(text, "answer")
        self.assertIsNone(usage)
        self.assertEqual(request_args["model"], "resolved-phi-4-mini")

    def test_endpoint_override_is_normalized_without_passing_to_manager(self):
        client_args = {}

        def fake_openai(**kwargs):
            client_args.update(kwargs)
            return object()

        openai_module = types.ModuleType("openai")
        openai_module.OpenAI = fake_openai
        foundry_module = types.ModuleType("foundry_local_sdk")
        foundry_module.FoundryLocalManager = FakeManager
        foundry_module.Configuration = FakeConfiguration

        spec = importlib.util.spec_from_file_location("workshop_utils_test", MODULE_PATH)
        module = importlib.util.module_from_spec(spec)
        with patch.dict(
            sys.modules,
            {"openai": openai_module, "foundry_local_sdk": foundry_module},
        ):
            spec.loader.exec_module(module)
            manager, _, model_id = module.get_client(
                "phi-4-mini", endpoint="http://localhost:12345/"
            )

        self.assertIsInstance(manager, FakeManager)
        self.assertEqual(model_id, "resolved-phi-4-mini")
        self.assertEqual(client_args["base_url"], "http://localhost:50000/v1")
        self.assertEqual(client_args["api_key"], "none")
        self.assertTrue(manager.web_service_started)
        self.assertEqual(
            FakeManager.initialized_with.kwargs["web"],
            {"urls": "http://localhost:12345"},
        )
        model = manager.catalog.models["phi-4-mini"]
        self.assertTrue(model.downloaded)
        self.assertTrue(model.loaded)

    def test_endpoint_override_keeps_existing_v1_suffix(self):
        client_args = {}
        openai_module = types.ModuleType("openai")
        openai_module.OpenAI = lambda **kwargs: client_args.update(kwargs) or object()
        foundry_module = types.ModuleType("foundry_local_sdk")
        foundry_module.FoundryLocalManager = FakeManager
        foundry_module.Configuration = FakeConfiguration

        spec = importlib.util.spec_from_file_location("workshop_utils_test", MODULE_PATH)
        module = importlib.util.module_from_spec(spec)
        with patch.dict(
            sys.modules,
            {"openai": openai_module, "foundry_local_sdk": foundry_module},
        ):
            spec.loader.exec_module(module)
            module.get_client("phi-4-mini", endpoint="http://localhost:12345/v1")

        self.assertEqual(client_args["base_url"], "http://localhost:50000/v1")
        self.assertEqual(
            FakeManager.initialized_with.kwargs["web"],
            {"urls": "http://localhost:12345"},
        )


if __name__ == "__main__":
    unittest.main()
