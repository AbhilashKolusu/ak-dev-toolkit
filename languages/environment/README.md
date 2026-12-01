# Environment Checks

Documentation for checking a development environment without running a repository-provided installer or diagnostic script.

| Guide | Purpose |
|---|---|
| [Environment check](check-env.md) | Understand the former environment checker, its privacy risk, and safer manual checks. |

Use the [language catalog](../README.md) to choose a language, and the [setup index](../../setup/README.md) for platform-specific setup.

## Check flow

```mermaid
flowchart LR
    Need["Project requirements"]
    Setup["Choose required tools"]
    Check["Check installed versions"]
    Record["Record versions in project"]
    Need --> Setup --> Check --> Record
```
