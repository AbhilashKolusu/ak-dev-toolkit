# GraphQL APIs

> A typed query language and runtime for APIs where clients need flexible, related data selection.

**Category:** [Backend index](README.md)

## When it fits

- Multiple clients need different views of related data.
- A typed schema and introspection improve collaboration across client and server teams.

## Trade-offs to evaluate

- Establish query depth, complexity, and rate limits to prevent expensive requests.
- Plan authorization at the field or domain boundary; schema visibility is not access control.
- Choose a maintained server and schema approach, such as GraphQL Yoga, Apollo Server, or code-first tooling.

## Start here

- [GraphQL learning materials](https://graphql.org/learn/)
- [GraphQL specification](https://spec.graphql.org/)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Client["Client or event"]
    Topic["GraphQL APIs"]
    Service["Application services"]
    Data["Database or queue"]
    Ops["Logs and metrics"]
    Client -->|"calls"| Topic
    Topic -->|"routes to"| Service
    Service -->|"reads or writes"| Data
    Service -->|"emits"| Ops
```
