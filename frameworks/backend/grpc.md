# gRPC

> Contract-first remote procedure calls using Protocol Buffers and generated client/server code.

**Category:** [Backend index](README.md)

## When it fits

- Services communicate over controlled environments and benefit from typed contracts and streaming.
- The team can manage schema evolution and generated clients across its language ecosystem.

## Trade-offs to evaluate

- Browser clients may need a gateway or gRPC-Web-compatible path.
- Define backward-compatible schema evolution, deadlines, retries, and authentication.
- Measure operational complexity against REST or messaging alternatives.

## Start here

- [gRPC documentation](https://grpc.io/docs/)
- [Protocol Buffers documentation](https://protobuf.dev/)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Client["Client or event"]
    Topic["gRPC"]
    Service["Application services"]
    Data["Database or queue"]
    Ops["Logs and metrics"]
    Client -->|"calls"| Topic
    Topic -->|"routes to"| Service
    Service -->|"reads or writes"| Data
    Service -->|"emits"| Ops
```
