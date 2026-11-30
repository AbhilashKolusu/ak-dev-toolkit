# tRPC

> End-to-end typed procedure calls for TypeScript applications that share client and server types.

**Category:** [Backend index](README.md)

## When it fits

- Client and server are both TypeScript and can share validated procedure definitions.
- The application benefits from inferred types without maintaining a separate API schema.

## Trade-offs to evaluate

- It is less suitable as a language-neutral public contract for independent clients.
- Keep input validation at the server boundary and enforce authorization in procedures.
- Confirm adapter and framework support for the chosen runtime.

## Start here

- [tRPC documentation](https://trpc.io/docs)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Client["Client or event"]
    Topic["tRPC"]
    Service["Application services"]
    Data["Database or queue"]
    Ops["Logs and metrics"]
    Client -->|"calls"| Topic
    Topic -->|"routes to"| Service
    Service -->|"reads or writes"| Data
    Service -->|"emits"| Ops
```
