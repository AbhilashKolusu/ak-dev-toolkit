# LiteLLM — Universal LLM Gateway

> Examples may be version-sensitive. Verify current official documentation, compatibility, license, and security guidance before adoption.

**Category:** [AI tools index](README.md)

```bash
pip install litellm

## Use any provider with one interface
import litellm
response = litellm.completion(
    model="claude-sonnet-4-6",
    messages=[{"role": "user", "content": "Hello"}]
)
## Supports: Anthropic, OpenAI, Gemini, Groq, Ollama, 100+ providers
```

---
