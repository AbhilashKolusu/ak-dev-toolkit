# dbt

> Workflow and project conventions for transforming data in a warehouse using SQL and software-engineering practices.

**Category:** [Data engineering index](README.md)

## When it fits

- Analytics transformations primarily run in a supported data warehouse.
- The team needs version-controlled models, tests, documentation, and dependency graphs.

## Trade-offs to evaluate

- dbt is not a general-purpose ingestion or streaming system.
- Choose the appropriate dbt product and adapter for the warehouse and deployment model.
- Keep credentials in the supported secret mechanism, not in project files.

## Start here

- [dbt documentation](https://docs.getdbt.com/)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Source["Source data"]
    Transform["Transformation"]
    Topic["dbt"]
    Store["Warehouse or lake"]
    Quality["Quality and lineage"]
    Source -->|"feeds"| Transform
    Transform -->|"is managed by"| Topic
    Topic -->|"writes"| Store
    Store -->|"is checked by"| Quality
```
