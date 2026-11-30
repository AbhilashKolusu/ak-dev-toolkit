# Google Agent Development Kit (ADK)

**Category:** Agent development framework  
**Languages:** Python, TypeScript, Go, Java, and Kotlin  
**Reviewed:** November 2026

Google ADK supports building agents and workflows, with integrations for Google's ecosystem and other providers. Its language support and workflow capabilities make it worth evaluating for teams that want a structured, multi-language agent toolkit.

## Good fit

- Teams building with Google models/services and wanting a framework-level agent abstraction.
- Projects that need structured workflows as well as model-driven steps.
- Multi-language teams; verify that required features are available in the chosen language.

## Design notes

- Confirm model-provider, deployment, and observability needs before committing to an ecosystem.
- Compare graph/workflow behavior with simpler SDK-based alternatives.
- Keep permissions and external tools explicit; test tool failures and handoffs.

## Start here

- [Google ADK documentation](https://adk.dev/)
- [ADK source repository](https://github.com/google/adk-python)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["User or event"]
    Topic["Google Agent Development Kit ADK"]
    Model["Model and approved tools"]
    Review["Human review"]
    Trace["Evaluation and traces"]
    User -->|"starts"| Topic
    Topic -->|"coordinates"| Model
    Model -->|"returns for"| Review
    Review -->|"records"| Trace
```
