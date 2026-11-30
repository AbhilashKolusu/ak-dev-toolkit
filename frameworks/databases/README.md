# Databases & ORMs — Setup & Reference

Updated: November 2026

> **Version note:** ORM commands and hosted-service offerings change. Use the current official docs and keep database migrations under version control.

Choose the data store from access patterns, consistency, operations, and recovery requirements. Start with PostgreSQL for general relational workloads and SQLite for embedded/local use; add Redis, a vector index, or an analytical database only when measurements or product requirements justify it.

| Tool | Official guide |
|---|---|
| PostgreSQL | [PostgreSQL docs](https://www.postgresql.org/docs/) |
| Prisma | [Prisma docs](https://www.prisma.io/docs) |
| Drizzle | [Drizzle docs](https://orm.drizzle.team/docs/overview) |
| SQLAlchemy | [SQLAlchemy docs](https://docs.sqlalchemy.org/) |
| DuckDB | [DuckDB docs](https://duckdb.org/docs/) |
| pgvector | [pgvector](https://github.com/pgvector/pgvector) |

---

## Individual guides

| Guide | Contents |
|---|---|
| [Prisma (TypeScript ORM) — Recommended](prisma-typescript-orm-recommended.md) | Schema-driven TypeScript database access, migrations, and generated client. |
| [Drizzle ORM](drizzle-orm.md) | SQL-oriented TypeScript ORM for applications needing explicit query control. |
| [SQLAlchemy (Python)](sqlalchemy-python.md) | Python SQL toolkit and ORM for services and data applications. |
| [Database Options by Use Case](database-options-by-use-case.md) | Compare relational, document, analytical, cache, and vector workloads. |
| [Neon (PostgreSQL serverless)](neon-postgresql-serverless.md) | Managed PostgreSQL with branching and serverless scaling options. |
| [Supabase (PostgreSQL + Auth + Storage)](supabase-postgresql-plus-auth-plus-storage.md) | Managed Postgres services for application auth, storage, and APIs. |
| [Turso (SQLite at the edge)](turso-sqlite-at-the-edge.md) | Distributed SQLite-compatible data for edge and embedded workloads. |
| [Redis / Upstash](redis-upstash.md) | Low-latency cache, counters, queues, and ephemeral application state. |
| [pgvector](pgvector.md) | Vector similarity search inside PostgreSQL and existing relational workflows. |
| [Qdrant](qdrant.md) | Vector retrieval with filtering and hybrid-search options. |
| [Weaviate](weaviate.md) | Vector database with configurable retrieval and schema options. |

In the Stack Overflow 2026 survey, PostgreSQL and SQLite were the most-used databases among respondents. Treat this as a broad learning signal, not a workload recommendation; see [Technology Trends](../../docs/technology-trends-2026.md) and the [package map](../../docs/package-management-and-toolchains.md).

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    App["Application"]
    Client["Driver or ORM"]
    Topic["Databases ORMs - Setup Reference"]
    Data["Persistent data"]
    Ops["Backup and monitoring"]
    App -->|"uses"| Client
    Client -->|"connects to"| Topic
    Topic -->|"stores"| Data
    Data -->|"requires"| Ops
```
