# Agno

**Category:** Agent framework and platform  
**Language:** Python  
**Reviewed:** November 2026

Agno provides agent-building components and a platform/runtime for serving and managing agents. Evaluate the open-source framework pieces separately from platform and hosted-service features.

## Good fit

- Python teams building agents with tools, knowledge, and memory.
- Projects that want a path from local development to a managed or self-hosted agent runtime.
- Teams that value integrated sessions and traces.

## Design notes

- Review deployment, data residency, identity, persistence, and operational requirements.
- Understand which capabilities require platform services or external dependencies.
- Compare with a smaller SDK or framework if the application has only one simple model call.

## Start here

- [Agno documentation](https://docs.agno.com/)
- [Agno source repository](https://github.com/agno-agi/agno)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["User or event"]
    Topic["Agno"]
    Model["Model and approved tools"]
    Review["Human review"]
    Trace["Evaluation and traces"]
    User -->|"starts"| Topic
    Topic -->|"coordinates"| Model
    Model -->|"returns for"| Review
    Review -->|"records"| Trace
```
