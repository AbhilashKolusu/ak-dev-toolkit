# Dagster

> Data orchestrator centered on assets, dependencies, and operational visibility.

**Category:** [Data engineering index](README.md)

## When it fits

- Teams want to model data products and their dependencies explicitly.
- Data lineage, asset checks, and operational visibility are important requirements.

## Trade-offs to evaluate

- Compare deployment and maintenance needs with simpler schedulers or managed services.
- Model ownership, retries, backfills, and alerting before moving production workloads.
- Validate integrations and support for the selected storage and compute systems.

## Start here

- [Dagster documentation](https://docs.dagster.io/)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Source["Source data"]
    Transform["Transformation"]
    Topic["Dagster"]
    Store["Warehouse or lake"]
    Quality["Quality and lineage"]
    Source -->|"feeds"| Transform
    Transform -->|"is managed by"| Topic
    Topic -->|"writes"| Store
    Store -->|"is checked by"| Quality
```
