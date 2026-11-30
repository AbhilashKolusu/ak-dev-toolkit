# Hugging Face smolagents

**Category:** Lightweight agent framework  
**Language:** Python  
**Reviewed:** November 2026

`smolagents` is a small Python library for building model-agnostic agents. It supports conventional tool calling and code agents, where an agent writes code to compose tool actions.

## Good fit

- Learning agent fundamentals with a compact abstraction.
- Experiments that need provider flexibility through supported integrations.
- Code-agent prototypes where execution can be isolated in a proper sandbox.

## Safety note

Code agents may execute generated code. Never run untrusted generated code directly on a developer machine or production host. Use an isolated, resource-limited sandbox with restricted filesystem, network, and credentials; review the framework's current security guidance.

## Start here

- [smolagents documentation](https://huggingface.co/docs/smolagents/en/index)
- [smolagents source repository](https://github.com/huggingface/smolagents)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["User or event"]
    Topic["Hugging Face smolagents"]
    Model["Model and approved tools"]
    Review["Human review"]
    Trace["Evaluation and traces"]
    User -->|"starts"| Topic
    Topic -->|"coordinates"| Model
    Model -->|"returns for"| Review
    Review -->|"records"| Trace
```
