# LM Studio

> Examples may be version-sensitive. Verify current official documentation, compatibility, license, and security guidance before adoption.

**Category:** [AI tools index](README.md)

**Best for**: GUI for running local GGUF models, OpenAI-compatible server.

```bash
## Install from: https://lmstudio.ai
brew install --cask lm-studio

## Start local server from GUI or CLI
~/.lmstudio/bin/lms server start

## OpenAI-compatible endpoint
## http://localhost:1234/v1
```

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    App["Application or team"]
    Client["Project client"]
    Topic["LM Studio"]
    Service["Tool or service"]
    Review["Security and operations"]
    App -->|"integrates"| Client
    Client -->|"uses"| Topic
    Topic -->|"connects to"| Service
    Service -->|"requires"| Review
```
