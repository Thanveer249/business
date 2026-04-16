"""
Tests for the multi-provider AI client.

These tests use mocking so that no real API keys are required to run.
Run with:  python -m pytest tests/ -v
"""

from __future__ import annotations

import os
import types
import unittest
from unittest.mock import MagicMock, patch


# ---------------------------------------------------------------------------
# Helper to build a minimal fake module tree quickly
# ---------------------------------------------------------------------------

def _make_module(name: str) -> types.ModuleType:
    mod = types.ModuleType(name)
    return mod


# ===========================================================================
# Tests for provider="openai"
# ===========================================================================

class TestAIClientOpenAI(unittest.TestCase):
    """AIClient with provider='openai'."""

    def _patch_env(self, monkeypatch_style=False):
        return patch.dict(os.environ, {"OPENAI_API_KEY": "test-openai-key"})

    def _make_fake_openai(self):
        """Return a fake openai module."""
        fake = _make_module("openai")
        mock_client_instance = MagicMock()
        mock_response = MagicMock()
        mock_response.choices[0].message.content = "Hello from OpenAI!"
        mock_client_instance.chat.completions.create.return_value = mock_response
        fake.OpenAI = MagicMock(return_value=mock_client_instance)
        return fake

    def test_chat_returns_string(self):
        fake_openai = self._make_fake_openai()
        with self._patch_env(), patch.dict("sys.modules", {"openai": fake_openai}):
            # Re-import after patching so _build_client picks up the fake module
            import importlib
            import src.ai_client as module
            importlib.reload(module)

            client = module.AIClient(provider="openai")
            result = client.chat("Hi!")
            self.assertIsInstance(result, str)
            self.assertEqual(result, "Hello from OpenAI!")

    def test_missing_api_key_raises(self):
        fake_openai = self._make_fake_openai()
        env_without_key = {k: v for k, v in os.environ.items() if k != "OPENAI_API_KEY"}
        with patch.dict(os.environ, env_without_key, clear=True), \
                patch.dict("sys.modules", {"openai": fake_openai}):
            import importlib
            import src.ai_client as module
            importlib.reload(module)

            with self.assertRaises(EnvironmentError):
                module.AIClient(provider="openai")


# ===========================================================================
# Tests for provider="anthropic"
# ===========================================================================

class TestAIClientAnthropic(unittest.TestCase):
    """AIClient with provider='anthropic'."""

    def _make_fake_anthropic(self):
        fake = _make_module("anthropic")
        mock_client_instance = MagicMock()
        mock_response = MagicMock()
        mock_response.content[0].text = "Hello from Claude!"
        mock_client_instance.messages.create.return_value = mock_response
        fake.Anthropic = MagicMock(return_value=mock_client_instance)
        return fake

    def test_chat_returns_string(self):
        fake_anthropic = self._make_fake_anthropic()
        with patch.dict(os.environ, {"ANTHROPIC_API_KEY": "test-anthropic-key"}), \
                patch.dict("sys.modules", {"anthropic": fake_anthropic}):
            import importlib
            import src.ai_client as module
            importlib.reload(module)

            client = module.AIClient(provider="anthropic")
            result = client.chat("What is Claude?")
            self.assertIsInstance(result, str)
            self.assertEqual(result, "Hello from Claude!")

    def test_system_prompt_passed(self):
        fake_anthropic = self._make_fake_anthropic()
        with patch.dict(os.environ, {"ANTHROPIC_API_KEY": "test-anthropic-key"}), \
                patch.dict("sys.modules", {"anthropic": fake_anthropic}):
            import importlib
            import src.ai_client as module
            importlib.reload(module)

            client = module.AIClient(provider="anthropic")
            client.chat("Hello", system="You are a helpful assistant.")
            call_kwargs = fake_anthropic.Anthropic.return_value.messages.create.call_args[1]
            self.assertIn("system", call_kwargs)
            self.assertEqual(call_kwargs["system"], "You are a helpful assistant.")

    def test_missing_api_key_raises(self):
        fake_anthropic = self._make_fake_anthropic()
        env_without_key = {k: v for k, v in os.environ.items() if k != "ANTHROPIC_API_KEY"}
        with patch.dict(os.environ, env_without_key, clear=True), \
                patch.dict("sys.modules", {"anthropic": fake_anthropic}):
            import importlib
            import src.ai_client as module
            importlib.reload(module)

            with self.assertRaises(EnvironmentError):
                module.AIClient(provider="anthropic")


# ===========================================================================
# Tests for provider="google"
# ===========================================================================

class TestAIClientGoogle(unittest.TestCase):
    """AIClient with provider='google' (Gemini)."""

    def _make_fake_google_generativeai(self):
        fake_genai = _make_module("google.generativeai")
        mock_model_instance = MagicMock()
        mock_response = MagicMock()
        mock_response.text = "Hello from Gemini!"
        mock_model_instance.generate_content.return_value = mock_response
        fake_genai.GenerativeModel = MagicMock(return_value=mock_model_instance)
        fake_genai.configure = MagicMock()

        # Build fake google package hierarchy
        fake_google = _make_module("google")
        fake_google.generativeai = fake_genai

        return fake_google, fake_genai

    def test_chat_returns_string(self):
        fake_google, fake_genai = self._make_fake_google_generativeai()
        with patch.dict(os.environ, {"GOOGLE_API_KEY": "test-google-key"}), \
                patch.dict("sys.modules", {
                    "google": fake_google,
                    "google.generativeai": fake_genai,
                }):
            import importlib
            import src.ai_client as module
            importlib.reload(module)

            client = module.AIClient(provider="google")
            result = client.chat("What is Gemini?")
            self.assertIsInstance(result, str)
            self.assertEqual(result, "Hello from Gemini!")

    def test_missing_api_key_raises(self):
        fake_google, fake_genai = self._make_fake_google_generativeai()
        env_without_key = {k: v for k, v in os.environ.items() if k != "GOOGLE_API_KEY"}
        with patch.dict(os.environ, env_without_key, clear=True), \
                patch.dict("sys.modules", {
                    "google": fake_google,
                    "google.generativeai": fake_genai,
                }):
            import importlib
            import src.ai_client as module
            importlib.reload(module)

            with self.assertRaises(EnvironmentError):
                module.AIClient(provider="google")


# ===========================================================================
# Tests for unknown provider
# ===========================================================================

class TestAIClientUnknownProvider(unittest.TestCase):
    def test_unknown_provider_raises(self):
        with self.assertRaises(ValueError):
            # We don't need to mock SDKs; the error fires before any import
            import importlib
            import src.ai_client as module
            importlib.reload(module)
            module.AIClient(provider="unknown_provider")


# ===========================================================================
# Tests for DEFAULT_MODELS mapping
# ===========================================================================

class TestDefaultModels(unittest.TestCase):
    def test_all_providers_have_defaults(self):
        import importlib
        import src.ai_client as module
        importlib.reload(module)

        for provider in ("openai", "anthropic", "google"):
            self.assertIn(provider, module.DEFAULT_MODELS)
            self.assertIsInstance(module.DEFAULT_MODELS[provider], str)
            self.assertTrue(module.DEFAULT_MODELS[provider])  # non-empty


if __name__ == "__main__":
    unittest.main()
