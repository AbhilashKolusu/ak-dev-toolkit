# Pydantic AI

**Category:** Typed Python AI framework  
**Language:** Python  
**Reviewed:** November 2026

Pydantic AI is a Python framework for building typed agent applications. It emphasizes validated inputs and outputs, dependency injection, model/provider choices, and integration with the broader Pydantic ecosystem.

## Good fit

- Python applications where structured, validated results are important.
- Teams that prefer explicit types and testable dependency boundaries.
- Applications that need agent behavior without adopting a graph-first workflow model.

## Design notes

- Validate external data independently; type annotations do not secure untrusted inputs by themselves.
- Use deterministic application code for rules that must not be delegated to a model.
- Check current model/provider support and fallback behavior.

## Start here

- [Pydantic AI documentation](https://ai.pydantic.dev/)
- [Pydantic AI source repository](https://github.com/pydantic/pydantic-ai)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["User or event"]
    Topic["Pydantic AI"]
    Model["Model and approved tools"]
    Review["Human review"]
    Trace["Evaluation and traces"]
    User -->|"starts"| Topic
    Topic -->|"coordinates"| Model
    Model -->|"returns for"| Review
    Review -->|"records"| Trace
```
