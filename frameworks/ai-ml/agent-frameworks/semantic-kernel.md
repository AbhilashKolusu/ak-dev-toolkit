# Semantic Kernel

**Category:** AI SDK and integration framework  
**Languages:** .NET, Python, and Java  
**Reviewed:** November 2026

Semantic Kernel connects model capabilities with existing application code through plugins, prompts, and orchestration. It can suit teams adding AI to established .NET, Java, or Python services.

## Good fit

- Existing applications that need model and tool integration within their current language stack.
- Teams that want plugins or model abstractions without moving all business logic into an agent.
- .NET/Python/Java projects evaluating Microsoft's AI ecosystem.

## Design notes

- For new Microsoft agent applications, compare the [Microsoft Agent Framework](microsoft-agent-framework.md) and its migration guidance.
- Keep business rules in conventional code and use model calls only where they add value.
- Confirm language-specific feature parity, package status, and provider support in current docs.

## Start here

- [Semantic Kernel overview](https://learn.microsoft.com/en-us/semantic-kernel/overview/)
- [Semantic Kernel source repository](https://github.com/microsoft/semantic-kernel)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["User or event"]
    Topic["Semantic Kernel"]
    Model["Model and approved tools"]
    Review["Human review"]
    Trace["Evaluation and traces"]
    User -->|"starts"| Topic
    Topic -->|"coordinates"| Model
    Model -->|"returns for"| Review
    Review -->|"records"| Trace
```
