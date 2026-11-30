# Langfuse (Open-source LLM observability)

> Examples may be version-sensitive. Verify current official documentation, compatibility, license, and security guidance before adoption.

**Category:** [AI tools index](README.md)

```bash
## Docker
docker compose up -d
pip install langfuse

from langfuse import Langfuse
langfuse = Langfuse(public_key="...", secret_key="...", host="...")
```

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    App["Application or team"]
    Client["Project client"]
    Topic["Langfuse Open-source LLM observability"]
    Service["Tool or service"]
    Review["Security and operations"]
    App -->|"integrates"| Client
    Client -->|"uses"| Topic
    Topic -->|"connects to"| Service
    Service -->|"requires"| Review
```
