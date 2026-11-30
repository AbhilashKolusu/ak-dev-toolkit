# Modules

**Category:** [Platform engineering index](README.md)

| Module | Tool | Purpose |
|--------|------|---------|
| `backstage/` | Backstage | Service catalog + developer portal |
| `port/` | Port | Modern IDP with scorecards |
| `golden-paths/` | Cookiecutter/Copier | Service templates |
| `idp/` | Custom | Platform APIs and self-service |
| `scorecard/` | Custom | Service maturity scoring |

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Dev["Developer request"]
    Portal["Portal or template"]
    Topic["Modules"]
    Pipeline["Automated delivery"]
    Platform["Supported platform path"]
    Dev -->|"starts"| Portal
    Portal -->|"selects"| Topic
    Topic -->|"generates"| Pipeline
    Pipeline -->|"delivers to"| Platform
```
