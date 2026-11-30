# SQL

> A family of declarative languages for querying and managing relational data.

## Set up on macOS

Choose a database first. For local PostgreSQL, use the database setup guide; SQLite is suitable for embedded experiments.

```bash
brew install postgresql
```

## Verify the toolchain

```bash
psql --version
```

## First program

```sql
SELECT 'Hello, world!' AS greeting;
```

## Project guidance

SQL dialects differ; document the database engine and test migrations against it. Keep versions and dependencies project-local where practical.

## Official documentation

- [SQL documentation](https://www.postgresql.org/docs/current/)
- [Language catalog](README.md)
