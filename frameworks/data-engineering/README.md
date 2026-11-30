# Data Engineering Tools

Separate data transformation from orchestration and monitoring where that makes ownership clearer.

| Guide | Primary fit |
|---|---|
| [dbt](dbt.md) | Version-controlled transformations inside an analytics warehouse |
| [Dagster](dagster.md) | Asset-oriented data orchestration and observability |
| [Prefect](prefect.md) | Python workflow orchestration with flexible execution |

```mermaid
flowchart LR
    Sources[Source systems] --> Transform[Transform: dbt]
    Transform --> Warehouse[Warehouse / lakehouse]
    Orchestrator[Dagster or Prefect] --> Transform
    Warehouse --> Checks[Tests and data quality checks]
    Checks --> Observe[Monitoring and ownership]
```

Choose based on data volume, deployment model, lineage needs, team skills, and the operational cost of the orchestration platform.
