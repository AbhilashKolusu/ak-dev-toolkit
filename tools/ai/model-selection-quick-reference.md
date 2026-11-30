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

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    App["Application or team"]
    Client["Project client"]
    Topic["Model Selection Quick Reference"]
    Service["Tool or service"]
    Review["Security and operations"]
    App -->|"integrates"| Client
    Client -->|"uses"| Topic
    Topic -->|"connects to"| Service
    Service -->|"requires"| Review
```
