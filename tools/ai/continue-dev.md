# Continue.dev

> Examples may be version-sensitive. Verify current official documentation, compatibility, license, and security guidance before adoption.

**Category:** [AI tools index](README.md)

**Best for**: Open-source Copilot alternative, runs local models.

```bash
## VS Code extension
code --install-extension Continue.continue

## JetBrains plugin available via marketplace
```

**Config** (`~/.continue/config.json`):
```json
{
  "models": [
    {
      "title": "Claude Sonnet",
      "provider": "anthropic",
      "model": "claude-sonnet-4-6",
      "apiKey": "sk-ant-..."
    },
    {
      "title": "Ollama Llama 3.3",
      "provider": "ollama",
      "model": "llama3.3:70b"
    }
  ],
  "tabAutocompleteModel": {
    "title": "Qwen2.5-Coder",
    "provider": "ollama",
    "model": "qwen2.5-coder:7b"
  }
}
```

---
