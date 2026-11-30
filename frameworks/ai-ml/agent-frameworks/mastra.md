# Mastra

**Category:** TypeScript AI framework  
**Language:** TypeScript  
**Reviewed:** November 2026

Mastra is a TypeScript framework for AI applications, agents, and workflows. It is useful for teams that want to keep application and agent code in a TypeScript-first stack.

## Good fit

- TypeScript services and applications that need model, tool, and workflow abstractions.
- Teams consolidating AI features into an existing JavaScript/TypeScript codebase.
- Workflow-oriented applications where TypeScript types can clarify boundaries.

## Design notes

- Confirm compatibility with the chosen runtime, hosting platform, and framework.
- Evaluate provider support, persistence, tracing, and deployment requirements before adopting.
- Pin dependencies and test upgrades against representative agent workflows.

## Start here

- [Mastra documentation](https://mastra.ai/docs)
- [Mastra source repository](https://github.com/mastra-ai/mastra)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["User or event"]
    Topic["Mastra"]
    Model["Model and approved tools"]
    Review["Human review"]
    Trace["Evaluation and traces"]
    User -->|"starts"| Topic
    Topic -->|"coordinates"| Model
    Model -->|"returns for"| Review
    Review -->|"records"| Trace
```
