# Zed Editor

> Examples may be version-sensitive. Verify current official documentation, compatibility, license, and security guidance before adoption.

**Category:** [AI tools index](README.md)

**Best for**: Fast Rust-based editor with native AI assistant.

```bash
brew install zed

## AI via settings.json
## Supports: Anthropic, GitHub Copilot, Ollama
```

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    App["Application or team"]
    Client["Project client"]
    Topic["Zed Editor"]
    Service["Tool or service"]
    Review["Security and operations"]
    App -->|"integrates"| Client
    Client -->|"uses"| Topic
    Topic -->|"connects to"| Service
    Service -->|"requires"| Review
```
