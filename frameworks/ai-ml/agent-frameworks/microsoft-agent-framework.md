# Microsoft Agent Framework

**Category:** Agent and workflow framework  
**Languages:** .NET and Python; Go is documented as preview  
**Reviewed:** November 2026

Microsoft Agent Framework provides agent abstractions, model integrations, tools, MCP integration, and workflow composition for Microsoft-oriented and cross-provider applications. Microsoft identifies it as the successor path for new AutoGen projects.

## Good fit

- New Microsoft agent applications in .NET or Python.
- Applications that need explicit workflows, tool calls, or integrations with Microsoft services.
- Existing AutoGen projects planning a migration.

## Design notes

- Check feature parity by language; preview support may differ from stable .NET/Python capabilities.
- Review authentication, tool permissions, and model-provider data handling before deployment.
- Keep orchestration and business rules testable outside model calls.

## Start here

- [Microsoft Agent Framework overview](https://learn.microsoft.com/en-us/agent-framework/overview/)
- [Microsoft Agent Framework source](https://github.com/microsoft/agent-framework)
- [AutoGen migration guide](https://learn.microsoft.com/en-us/agent-framework/migration-guide/from-autogen/)
- [Microsoft Agent Framework documentation](https://learn.microsoft.com/en-us/agent-framework/)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["User or event"]
    Topic["Microsoft Agent Framework"]
    Model["Model and approved tools"]
    Review["Human review"]
    Trace["Evaluation and traces"]
    User -->|"starts"| Topic
    Topic -->|"coordinates"| Model
    Model -->|"returns for"| Review
    Review -->|"records"| Trace
```
