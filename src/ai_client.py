"""
Multi-provider AI client.

Supports three providers out of the box:
  - openai    → OpenAI GPT models  (e.g. gpt-4o)
  - anthropic → Anthropic Claude   (e.g. claude-3-5-sonnet-20241022)
  - google    → Google Gemini      (e.g. gemini-1.5-pro)

Usage
-----
Set the required environment variable for your chosen provider, then:

    from src.ai_client import AIClient

    client = AIClient(provider="anthropic")          # or "google", "openai"
    response = client.chat("Hello, who are you?")
    print(response)

Environment variables (see .env.example):
    OPENAI_API_KEY      – required when provider="openai"
    ANTHROPIC_API_KEY   – required when provider="anthropic"
    GOOGLE_API_KEY      – required when provider="google"
    AI_PROVIDER         – default provider if none given to AIClient()
"""

from __future__ import annotations

import os
from typing import Optional

# ---------------------------------------------------------------------------
# Default model names per provider – override via keyword arguments
# ---------------------------------------------------------------------------
DEFAULT_MODELS: dict[str, str] = {
    "openai": "gpt-4o",
    "anthropic": "claude-3-5-sonnet-20241022",
    "google": "gemini-1.5-pro",
}


class AIClient:
    """Thin wrapper that delegates to the correct SDK based on *provider*."""

    def __init__(
        self,
        provider: Optional[str] = None,
        model: Optional[str] = None,
        *,
        max_tokens: int = 1024,
    ) -> None:
        self.provider = (provider or os.getenv("AI_PROVIDER", "openai")).lower()
        self.model = model or DEFAULT_MODELS.get(self.provider, "")
        self.max_tokens = max_tokens
        self._client = self._build_client()

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def chat(self, message: str, system: Optional[str] = None) -> str:
        """Send *message* and return the assistant reply as a plain string."""
        if self.provider == "openai":
            return self._chat_openai(message, system)
        if self.provider == "anthropic":
            return self._chat_anthropic(message, system)
        if self.provider == "google":
            return self._chat_google(message, system)
        raise ValueError(
            f"Unknown provider '{self.provider}'. "
            "Choose from: openai, anthropic, google."
        )

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _build_client(self):  # noqa: ANN201
        """Instantiate the underlying SDK client (lazy import)."""
        if self.provider == "openai":
            try:
                import openai  # type: ignore[import]
            except ImportError as exc:
                raise ImportError(
                    "openai package is required: pip install openai"
                ) from exc
            api_key = os.getenv("OPENAI_API_KEY")
            if not api_key:
                raise EnvironmentError(
                    "OPENAI_API_KEY environment variable is not set."
                )
            return openai.OpenAI(api_key=api_key)

        if self.provider == "anthropic":
            try:
                import anthropic  # type: ignore[import]
            except ImportError as exc:
                raise ImportError(
                    "anthropic package is required: pip install anthropic"
                ) from exc
            api_key = os.getenv("ANTHROPIC_API_KEY")
            if not api_key:
                raise EnvironmentError(
                    "ANTHROPIC_API_KEY environment variable is not set."
                )
            return anthropic.Anthropic(api_key=api_key)

        if self.provider == "google":
            try:
                import google.generativeai as genai  # type: ignore[import]
            except ImportError as exc:
                raise ImportError(
                    "google-generativeai package is required: "
                    "pip install google-generativeai"
                ) from exc
            api_key = os.getenv("GOOGLE_API_KEY")
            if not api_key:
                raise EnvironmentError(
                    "GOOGLE_API_KEY environment variable is not set."
                )
            genai.configure(api_key=api_key)
            return genai.GenerativeModel(self.model)

        raise ValueError(
            f"Unknown provider '{self.provider}'. "
            "Choose from: openai, anthropic, google."
        )

    def _chat_openai(self, message: str, system: Optional[str]) -> str:
        messages = []
        if system:
            messages.append({"role": "system", "content": system})
        messages.append({"role": "user", "content": message})
        response = self._client.chat.completions.create(
            model=self.model,
            messages=messages,
            max_tokens=self.max_tokens,
        )
        return response.choices[0].message.content or ""

    def _chat_anthropic(self, message: str, system: Optional[str]) -> str:
        kwargs: dict = {
            "model": self.model,
            "max_tokens": self.max_tokens,
            "messages": [{"role": "user", "content": message}],
        }
        if system:
            kwargs["system"] = system
        response = self._client.messages.create(**kwargs)
        return response.content[0].text

    def _chat_google(self, message: str, system: Optional[str]) -> str:
        prompt = f"{system}\n\n{message}" if system else message
        response = self._client.generate_content(prompt)
        return response.text
