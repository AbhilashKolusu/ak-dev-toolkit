# Model Selection Quick Reference

> Examples may be version-sensitive. Verify current official documentation, compatibility, license, and security guidance before adoption.

**Category:** [AI tools index](README.md)

| Use Case | Recommended Model | Why |
|---|---|---|
| Complex reasoning | `claude-opus-4-6` | Extended thinking, best accuracy |
| General coding | `claude-sonnet-4-6` | Fast + smart |
| High-volume / cheap | `claude-haiku-4-5` | Fastest, lowest cost |
| Local coding | `qwen2.5-coder:7b` via Ollama | Privacy, offline |
| Local general | `llama3.3:70b` via Ollama | Best open-source |
| Ultra-fast inference | Any model via Groq | 600+ tokens/sec |
| Reasoning tasks | `o3` / `deepseek-r1` | Chain-of-thought |
| Multimodal | `gemini-2.5-pro` / `gpt-4o` | Image + text |
