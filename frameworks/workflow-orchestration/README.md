# Workflow Orchestration

Use workflow orchestration when a business process must survive retries, restarts, or long waits without losing its state.

| Guide | Primary fit |
|---|---|
| [Temporal](temporal.md) | Durable, long-running application workflows |

```mermaid
flowchart LR
    Request[Request] --> Workflow[Durable workflow]
    Workflow --> Activity[Activity]
    Activity -->|Retry / resume| Workflow
    Workflow --> Result[Completed result]
```

Distinguish workflow orchestration from a message queue: workflows coordinate stateful business processes, while brokers primarily transport messages.
