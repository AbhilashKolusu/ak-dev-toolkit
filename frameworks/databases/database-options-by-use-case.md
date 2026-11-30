# Database Options by Use Case

> Setup notes, examples, and practical guidance for Database Options by Use Case. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Databases index](README.md)

| Database | Type | Best For | Hosted Options |
|---|---|---|---|
| PostgreSQL | Relational | General purpose, JSON, vectors | Neon, Supabase, RDS |
| MySQL | Relational | Web apps, WordPress | PlanetScale, RDS |
| SQLite | Embedded | Local dev, edge, small apps | Turso, Cloudflare D1 |
| MongoDB | Document | Flexible schema, JSON docs | Atlas |
| Redis | Key-Value/Cache | Sessions, caching, queues | Upstash, Redis Cloud |
| Qdrant | Vector | AI embeddings, RAG | Qdrant Cloud |
| Chroma | Vector | Local RAG | Self-hosted |
| ClickHouse | Columnar | Analytics, time-series | ClickHouse Cloud |
| DynamoDB | NoSQL | AWS-native, serverless | AWS |
| Cassandra | Wide-column | High write throughput | Astra DB |

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    App["Application"]
    Client["Driver or ORM"]
    Topic["Database Options by Use Case"]
    Data["Persistent data"]
    Ops["Backup and monitoring"]
    App -->|"uses"| Client
    Client -->|"connects to"| Topic
    Topic -->|"stores"| Data
    Data -->|"requires"| Ops
```
