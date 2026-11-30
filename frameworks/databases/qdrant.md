# Qdrant

> Vector search engine with payload filtering and deployment options for retrieval workloads.

**Category:** [Database index](README.md)

## When it fits

- Vector retrieval needs metadata filters, tunable indexing, or a dedicated service boundary.
- The team can manage the selected Qdrant deployment and backup model.

## Trade-offs to evaluate

- Benchmark recall and latency with representative embeddings, filters, and query volume.
- Plan collection schema, payload indexes, backups, and access control.
- Compare hybrid search and operational needs with PostgreSQL extensions or other vector services.

## Start here

- [Qdrant documentation](https://qdrant.tech/documentation/)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    App["Application"]
    Client["Driver or ORM"]
    Topic["Qdrant"]
    Data["Persistent data"]
    Ops["Backup and monitoring"]
    App -->|"uses"| Client
    Client -->|"connects to"| Topic
    Topic -->|"stores"| Data
    Data -->|"requires"| Ops
```
