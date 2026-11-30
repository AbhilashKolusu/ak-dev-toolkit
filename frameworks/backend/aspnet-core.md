# ASP.NET Core

> Cross-platform .NET framework for HTTP APIs, web applications, real-time services, and hosted workloads.

**Category:** [Backend index](README.md)

## When it fits

- The team builds on C#/.NET or needs to integrate with the Microsoft ecosystem.
- First-party hosting, dependency injection, configuration, and observability integrations are useful.

## Trade-offs to evaluate

- Confirm the target .NET support lifecycle and hosting environment.
- Decide between Minimal APIs and controllers based on validation, conventions, and project size.
- Keep authentication, authorization, and secret storage aligned with the deployment platform.

## Start here

- [ASP.NET Core documentation](https://learn.microsoft.com/aspnet/core/)
- [.NET support policy](https://dotnet.microsoft.com/platform/support/policy)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Client["Client or event"]
    Topic["ASP.NET Core"]
    Service["Application services"]
    Data["Database or queue"]
    Ops["Logs and metrics"]
    Client -->|"calls"| Topic
    Topic -->|"routes to"| Service
    Service -->|"reads or writes"| Data
    Service -->|"emits"| Ops
```
