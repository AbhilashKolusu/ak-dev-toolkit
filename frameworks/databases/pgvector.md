# pgvector

> PostgreSQL extension for storing vectors and performing similarity search alongside relational data.

**Category:** [Database index](README.md)

## When it fits

- Application data and embeddings benefit from one PostgreSQL security, backup, and transaction boundary.
- Search scale and latency fit the selected PostgreSQL deployment.

## Trade-offs to evaluate

- Select index type and distance metric based on recall, filtering, and latency measurements.
- Plan index build, vacuuming, migration, and capacity costs for production data.
- Compare with a dedicated vector service when workload isolation or scale requires it.

## Start here

- [pgvector project documentation](https://github.com/pgvector/pgvector)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    App["Application"]
    Client["Driver or ORM"]
    Topic["pgvector"]
    Data["Persistent data"]
    Ops["Backup and monitoring"]
    App -->|"uses"| Client
    Client -->|"connects to"| Topic
    Topic -->|"stores"| Data
    Data -->|"requires"| Ops
```
