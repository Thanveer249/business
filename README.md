# business

A sample project demonstrating how to work with multiple AI model providers
(OpenAI, Anthropic Claude, and Google Gemini) from Python.

---

## Accessing Additional AI Models

> **Quick answer:** "goek" = **Google** (Google Gemini).

### Option 1 — GitHub Copilot Chat (no code)

If you have a GitHub Copilot subscription you can switch between models
directly in VS Code or on GitHub.com using the **model picker**:

1. Open Copilot Chat (`Ctrl+Alt+I` in VS Code).
2. Click the model name at the top of the chat box.
3. Select **Claude** or **Gemini** from the list.

Supported models include GPT-4o, Claude 3.5/3.7 Sonnet, Gemini 1.5 Pro/2.0
Flash, and more.

### Option 2 — Direct API access (BYO key)

Install the SDKs:

```bash
pip install openai anthropic google-generativeai
```

Copy `.env.example` → `.env` and add your keys:

```ini
OPENAI_API_KEY=...
ANTHROPIC_API_KEY=...   # Claude
GOOGLE_API_KEY=...       # Gemini
```

Use the included `AIClient`:

```python
from src.ai_client import AIClient

# Claude
client = AIClient(provider="anthropic")
print(client.chat("Hi Claude!"))

# Gemini  (Google)
client = AIClient(provider="google")
print(client.chat("Hi Gemini!"))
```

📄 **Full guide:** [docs/ai-models.md](docs/ai-models.md)

---

## Running the tests

```bash
python -m pytest tests/ -v
```