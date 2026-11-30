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
