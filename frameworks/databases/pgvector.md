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
