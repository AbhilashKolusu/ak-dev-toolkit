# Weaviate

> Vector database for similarity search and retrieval with configurable schema and modules.

**Category:** [Database index](README.md)

## When it fits

- The application needs a dedicated vector search service and its ecosystem fits the retrieval design.
- Schema, filtering, and hybrid retrieval capabilities meet the use case.

## Trade-offs to evaluate

- Check module and embedding-provider requirements, deployment, and licensing.
- Benchmark data import, filtering, recall, and operational recovery using realistic workloads.
- Keep application authorization checks separate from search filters.

## Start here

- [Weaviate documentation](https://weaviate.io/developers/weaviate)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    App["Application"]
    Client["Driver or ORM"]
    Topic["Weaviate"]
    Data["Persistent data"]
    Ops["Backup and monitoring"]
    App -->|"uses"| Client
    Client -->|"connects to"| Topic
    Topic -->|"stores"| Data
    Data -->|"requires"| Ops
```
