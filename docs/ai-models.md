# Accessing Additional AI Models — Claude & Google Gemini

> **"goek"** in the original question refers to **Google** (specifically
> **Google Gemini**). This document explains how to access Claude (Anthropic)
> and Gemini (Google) alongside the default GitHub Copilot / OpenAI models.

---

## 1. Via GitHub Copilot Chat (no code required)

GitHub Copilot supports a **model picker** in VS Code, JetBrains IDEs, and
GitHub.com. With a **Copilot Individual, Business, or Enterprise** plan you can
switch between models directly in the chat panel.

### Supported models (as of 2025)

| Model | Provider | Plan required |
|---|---|---|
| GPT-4o | OpenAI | All plans |
| GPT-4.1 | OpenAI | All plans |
| Claude 3.5 Sonnet | Anthropic | All plans |
| Claude 3.7 Sonnet | Anthropic | All plans |
| Gemini 1.5 Pro | Google | All plans |
| Gemini 2.0 Flash | Google | All plans |
| o1 / o3-mini | OpenAI | All plans |

### How to switch models

**VS Code**
1. Open the Copilot Chat panel (`Ctrl+Alt+I` / `⌘⌥I`).
2. Click the model name shown at the top of the chat input box.
3. Select a model from the dropdown.

**GitHub.com**
1. Go to <https://github.com/copilot>.
2. Click the model selector on the right side of the prompt bar.
3. Choose **Claude** or **Gemini** and start chatting.

---

## 2. Via API (Bring-Your-Own-Key)

If you want to call Claude or Gemini **programmatically** from your own code,
you need an API key from each provider.

### 2.1 Get your API keys

| Provider | Console URL |
|---|---|
| OpenAI | <https://platform.openai.com/api-keys> |
| Anthropic (Claude) | <https://console.anthropic.com/> |
| Google (Gemini) | <https://aistudio.google.com/app/apikey> |

### 2.2 Install the SDKs

```bash
pip install openai anthropic google-generativeai
```

### 2.3 Configure environment variables

Copy `.env.example` to `.env` and fill in your keys:

```bash
cp .env.example .env
# then edit .env with your real keys
```

`.env.example` (checked into this repo):

```ini
OPENAI_API_KEY=your_openai_api_key_here
ANTHROPIC_API_KEY=your_anthropic_api_key_here   # Claude
GOOGLE_API_KEY=your_google_api_key_here          # Gemini ("goek" = Google)
AI_PROVIDER=openai   # default; change to anthropic or google
```

> ⚠️ **Never** commit your real `.env` file. It is listed in `.gitignore`.

### 2.4 Use the built-in `AIClient`

This repository ships a ready-made multi-provider client at
`src/ai_client.py`:

```python
from src.ai_client import AIClient

# --- OpenAI (default) ---
client = AIClient(provider="openai")
print(client.chat("Tell me a fun fact."))

# --- Anthropic Claude ---
client = AIClient(provider="anthropic")
print(client.chat("What makes Claude unique?"))

# --- Google Gemini ---
client = AIClient(provider="google")
print(client.chat("Explain Gemini in one paragraph."))

# --- Custom model & system prompt ---
client = AIClient(provider="anthropic", model="claude-3-opus-20240229")
print(client.chat("Hello!", system="You are a concise assistant."))
```

The `AI_PROVIDER` environment variable sets the **default provider** so you
can switch without changing code:

```bash
AI_PROVIDER=google python my_script.py
```

---

## 3. GitHub Models (preview)

GitHub also offers a **Models** marketplace at <https://github.com/marketplace/models>
where you can prototype with Claude, Gemini, Llama, and more using your
**GitHub token** — no separate API key needed.

```python
import openai, os

client = openai.OpenAI(
    base_url="https://models.inference.ai.azure.com",
    api_key=os.environ["GITHUB_TOKEN"],
)
response = client.chat.completions.create(
    model="meta-llama-3.1-405b-instruct",   # or any model from the marketplace
    messages=[{"role": "user", "content": "Hello!"}],
)
print(response.choices[0].message.content)
```

---

## 4. Troubleshooting

| Error | Cause | Fix |
|---|---|---|
| `EnvironmentError: ANTHROPIC_API_KEY not set` | Missing env var | Add key to `.env` |
| `ImportError: anthropic package required` | SDK not installed | `pip install anthropic` |
| `ValueError: Unknown provider 'goek'` | Typo in provider name | Use `"google"` |
| Model picker not visible in VS Code | Extension outdated | Update GitHub Copilot extension |

---

## 5. Further reading

- [GitHub Copilot model documentation](https://docs.github.com/en/copilot/using-github-copilot/ai-models)
- [Anthropic API docs](https://docs.anthropic.com/)
- [Google Gemini API docs](https://ai.google.dev/gemini-api/docs)
- [GitHub Models marketplace](https://github.com/marketplace/models)
