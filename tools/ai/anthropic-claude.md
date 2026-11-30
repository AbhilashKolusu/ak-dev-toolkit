# Anthropic (Claude)

> Examples may be version-sensitive. Verify current official documentation, compatibility, license, and security guidance before adoption.

**Category:** [AI tools index](README.md)

```bash
pip install anthropic
export ANTHROPIC_API_KEY=sk-ant-...

## Models (April 2026)
## claude-opus-4-6       — most capable, extended thinking
## claude-sonnet-4-6     — balanced speed/intelligence
## claude-haiku-4-5-20251001 — fastest, most affordable
```

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    App["Application or team"]
    Client["Project client"]
    Topic["Anthropic Claude"]
    Service["Tool or service"]
    Review["Security and operations"]
    App -->|"integrates"| Client
    Client -->|"uses"| Topic
    Topic -->|"connects to"| Service
    Service -->|"requires"| Review
```
