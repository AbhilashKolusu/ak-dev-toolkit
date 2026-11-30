# GitHub Copilot

> Examples may be version-sensitive. Verify current official documentation, compatibility, license, and security guidance before adoption.

**Category:** [AI tools index](README.md)

**Best for**: IDE inline suggestions, PR reviews, code chat.

```bash
## VS Code — install extension
code --install-extension GitHub.copilot
code --install-extension GitHub.copilot-chat

## CLI
gh extension install github/gh-copilot
gh copilot suggest "delete all docker volumes"
gh copilot explain "git rebase -i HEAD~3"

## Authenticate
gh auth login
```

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    App["Application or team"]
    Client["Project client"]
    Topic["GitHub Copilot"]
    Service["Tool or service"]
    Review["Security and operations"]
    App -->|"integrates"| Client
    Client -->|"uses"| Topic
    Topic -->|"connects to"| Service
    Service -->|"requires"| Review
```
