# Prefect

> Python workflow orchestration for scheduling and observing data and automation tasks.

**Category:** [Data engineering index](README.md)

## When it fits

- Existing Python tasks need orchestration, retries, scheduling, and execution visibility.
- The team wants to adopt orchestration incrementally around existing code.

## Trade-offs to evaluate

- Verify current deployment choices, worker requirements, and hosted-service features.
- Define idempotency, retry behavior, secrets, and failure notifications for each flow.
- Compare with asset-oriented tools when data lineage is central.

## Start here

- [Prefect documentation](https://docs.prefect.io/)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Source["Source data"]
    Transform["Transformation"]
    Topic["Prefect"]
    Store["Warehouse or lake"]
    Quality["Quality and lineage"]
    Source -->|"feeds"| Transform
    Transform -->|"is managed by"| Topic
    Topic -->|"writes"| Store
    Store -->|"is checked by"| Quality
```
