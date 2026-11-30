# AutoGen — Archived

**Status:** Archived by Microsoft on November 20, 2026; no longer maintained  
**Use:** Historical reference and migration of existing applications only

AutoGen was a framework for multi-agent applications and human/agent collaboration. Microsoft states that the archived repository receives no new features, bug fixes, security fixes, or support. Microsoft advises against new production use.

## Existing projects

- Assess dependency and security risk before continuing to operate an AutoGen system.
- Do not assume archived package versions receive vulnerability fixes.
- For new Microsoft agent projects, use [Microsoft Agent Framework](microsoft-agent-framework.md).
- For migration, follow Microsoft's [AutoGen-to-Agent-Framework migration guide](https://learn.microsoft.com/en-us/agent-framework/migration-guide/from-autogen/).

## Historical sources

- [Archived AutoGen repository and archive notice](https://github.com/microsoft/autogen)
- [AutoGen documentation](https://microsoft.github.io/autogen/)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["User or event"]
    Topic["AutoGen - Archived"]
    Model["Model and approved tools"]
    Review["Human review"]
    Trace["Evaluation and traces"]
    User -->|"starts"| Topic
    Topic -->|"coordinates"| Model
    Model -->|"returns for"| Review
    Review -->|"records"| Trace
```
