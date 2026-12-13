import importlib.util
import io
import sys
import types
import unittest
from contextlib import redirect_stdout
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
    class WebService:
        def __init__(self, urls=None, external_url=None):
            self.urls = urls
            self.external_url = external_url

    def __init__(self, **kwargs):
        self.kwargs = kwargs


class WorkshopUtilsTests(unittest.TestCase):
    def setUp(self):
        FakeManager.instance = None
        FakeManager.initialized_with = None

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
        self.assertTrue(FakeManager.instance.web_service_started)
        self.assertEqual(
            FakeManager.initialized_with.kwargs["web"].urls,
            "http://127.0.0.1:0",
        )

    def test_qwen3_no_think_is_opt_in_and_does_not_mutate_messages(self):
        openai_module = types.ModuleType("openai")
        openai_module.OpenAI = lambda **kwargs: None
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
            messages = [{"role": "user", "content": "hello"}]
            updated = module.qwen3_no_think_messages("qwen3-0.6b", messages)
            unchanged = module.qwen3_no_think_messages("phi-4-mini", messages)

        self.assertEqual(updated[0]["content"], "hello\n/no_think")
        self.assertEqual(unchanged[0]["content"], "hello")
        self.assertEqual(messages[0]["content"], "hello")

    def test_incomplete_response_warnings_cover_empty_and_truncated_text(self):
        openai_module = types.ModuleType("openai")
        openai_module.OpenAI = lambda **kwargs: None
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
            output = io.StringIO()
            with redirect_stdout(output):
                module.warn_if_incomplete_response("", "stop")
                module.warn_if_incomplete_response("partial answer", "length")

        self.assertIn("returned no visible answer", output.getvalue())
        self.assertIn("answer may be incomplete", output.getvalue())

    def test_chat_once_warns_when_qwen3_answer_is_cut_off(self):
        request_args = {}

        def fake_create(**kwargs):
            request_args.update(kwargs)
            return types.SimpleNamespace(
                choices=[
                    types.SimpleNamespace(
                        message=types.SimpleNamespace(content=""),
                        finish_reason="length",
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
            output = io.StringIO()
            with redirect_stdout(output):
                text, _ = module.chat_once(
                    "qwen3-0.6b",
                    messages=[{"role": "user", "content": "hello"}],
                    disable_qwen3_thinking=True,
                )

        self.assertEqual(text, "")
        self.assertEqual(request_args["messages"][0]["content"], "hello\n/no_think")
        self.assertIn("output limit before returning visible text", output.getvalue())

    def test_external_endpoint_resolves_variant_without_starting_local_service(self):
        client_args = {}

        def fake_openai(**kwargs):
            client_args.update(kwargs)
            return types.SimpleNamespace(
                models=types.SimpleNamespace(
                    list=lambda: types.SimpleNamespace(
                        data=[types.SimpleNamespace(id="phi-4-mini-cpu:4")]
                    )
                )
            )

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

        self.assertIsNone(manager)
        self.assertEqual(model_id, "phi-4-mini-cpu:4")
        self.assertEqual(client_args["base_url"], "http://localhost:12345/v1")
        self.assertEqual(client_args["api_key"], "none")
        self.assertIsNone(FakeManager.initialized_with)

    def test_external_endpoint_keeps_existing_v1_suffix(self):
        client_args = {}

        def fake_openai(**kwargs):
            client_args.update(kwargs)
            return types.SimpleNamespace(
                models=types.SimpleNamespace(
                    list=lambda: types.SimpleNamespace(
                        data=[types.SimpleNamespace(id="phi-4-mini-cpu:4")]
                    )
                )
            )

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
            _, _, model_id = module.get_client(
                "phi-4-mini", endpoint="http://localhost:12345/v1"
            )

        self.assertEqual(model_id, "phi-4-mini-cpu:4")
        self.assertEqual(client_args["base_url"], "http://localhost:12345/v1")

    def test_external_endpoint_requires_https_for_non_loopback_hosts(self):
        openai_module = types.ModuleType("openai")

        def unexpected_openai_call(**kwargs):
            self.fail("HTTP remote endpoint must be rejected before creating a client")

        openai_module.OpenAI = unexpected_openai_call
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
            with self.assertRaisesRegex(RuntimeError, "must use HTTPS"):
                module.get_client(
                    "phi-4-mini", endpoint="http://192.168.1.50:12345/v1"
                )

        self.assertIsNone(FakeManager.initialized_with)

    def test_external_endpoint_rejects_ambiguous_model_alias(self):
        openai_module = types.ModuleType("openai")
        openai_module.OpenAI = lambda **kwargs: types.SimpleNamespace(
            models=types.SimpleNamespace(
                list=lambda: types.SimpleNamespace(
                    data=[
                        types.SimpleNamespace(id="phi-4-mini-cpu:4"),
                        types.SimpleNamespace(id="phi-4-mini-cuda:4"),
                    ]
                )
            )
        )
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
            with self.assertRaisesRegex(RuntimeError, "multiple variants"):
                module.get_client("phi-4-mini", endpoint="http://localhost:12345/v1")

        self.assertIsNone(FakeManager.initialized_with)


if __name__ == "__main__":
    unittest.main()
