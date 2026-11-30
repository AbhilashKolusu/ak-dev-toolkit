# TanStack Start

> Full-stack React framework built on TanStack Router with server-side capabilities.

**Category:** [Full-stack index](README.md)

## When it fits

- A React application already uses or prefers TanStack Router and its type-safe route model.
- The team wants server-side rendering and server functions within that ecosystem.

## Trade-offs to evaluate

- Verify current release status, deployment adapters, and production guidance before adoption.
- Compare routing, data loading, caching, and server-function behavior with Next.js and React Router.
- Test the framework against the target runtime rather than assuming adapter portability.

## Start here

- [TanStack Start documentation](https://tanstack.com/start/latest/docs/framework/react/overview)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Browser["Browser client"]
    Topic["TanStack Start"]
    Server["Server and API"]
    Data["Database or cache"]
    Ops["Telemetry"]
    Browser -->|"uses"| Topic
    Topic -->|"routes to"| Server
    Server -->|"reads or writes"| Data
    Server -->|"emits"| Ops
```
