# Cursor

> Examples may be version-sensitive. Verify current official documentation, compatibility, license, and security guidance before adoption.

**Category:** [AI tools index](README.md)

**Best for**: AI-first IDE, inline code generation, multi-file edits.

```bash
## Install via website: https://cursor.com
## macOS via brew
brew install --cask cursor

## CLI open
cursor .
```

**Key settings** (`.cursorrules` in project root):
```
You are an expert TypeScript developer.
Always use async/await over callbacks.
Prefer functional components in React.
Use Zod for validation.
```

**Models available**: Claude 3.5/4, GPT-4o, Gemini 2.0, local via Ollama

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    App["Application or team"]
    Client["Project client"]
    Topic["Cursor"]
    Service["Tool or service"]
    Review["Security and operations"]
    App -->|"integrates"| Client
    Client -->|"uses"| Topic
    Topic -->|"connects to"| Service
    Service -->|"requires"| Review
```
