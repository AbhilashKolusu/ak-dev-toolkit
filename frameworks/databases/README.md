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
| [Prisma (TypeScript ORM) — Recommended](prisma-typescript-orm-recommended.md) | Setup notes and examples. |
| [Drizzle ORM](drizzle-orm.md) | Setup notes and examples. |
| [SQLAlchemy (Python)](sqlalchemy-python.md) | Setup notes and examples. |
| [Database Options by Use Case](database-options-by-use-case.md) | Setup notes and examples. |
| [Neon (PostgreSQL serverless)](neon-postgresql-serverless.md) | Setup notes and examples. |
| [Supabase (PostgreSQL + Auth + Storage)](supabase-postgresql-plus-auth-plus-storage.md) | Setup notes and examples. |
| [Turso (SQLite at the edge)](turso-sqlite-at-the-edge.md) | Setup notes and examples. |
| [Redis / Upstash](redis-upstash.md) | Setup notes and examples. |
| [pgvector](pgvector.md) | Vector similarity search inside PostgreSQL. |
| [Qdrant](qdrant.md) | Vector search with filtering and hybrid retrieval options. |
| [Weaviate](weaviate.md) | Vector database with configurable retrieval and schema options. |
