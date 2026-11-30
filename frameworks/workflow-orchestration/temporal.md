# Temporal

> Durable execution platform for workflows that need to continue through process and infrastructure failures.

**Category:** [Workflow orchestration index](README.md)

## When it fits

- Business processes run for a long time, involve retries or timers, or must resume after failures.
- Workflow state and execution history need to be observable and reproducible.

## Trade-offs to evaluate

- Workflows and activities need deterministic, version-aware design.
- Plan worker deployment, task queues, observability, and operational ownership.
- A conventional queue or scheduled job may be simpler for short, stateless tasks.

## Start here

- [Temporal documentation](https://docs.temporal.io/)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Trigger["Trigger or schedule"]
    Topic["Temporal"]
    Activity["Workflow activities"]
    State["Durable state"]
    Ops["Monitoring and recovery"]
    Trigger -->|"starts"| Topic
    Topic -->|"coordinates"| Activity
    Activity -->|"records"| State
    State -->|"supports"| Ops
```
