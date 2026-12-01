# Observability — Logs, Metrics, Traces

> You can't fix what you can't see. Observability is the foundation of reliable systems.

## The Three Pillars

```mermaid
flowchart LR
    App[Application] --> OTel[OpenTelemetry instrumentation]
    OTel --> Collector[Collector: receive · process · export]
    Collector --> Logs[Logs]
    Collector --> Metrics[Metrics]
    Collector --> Traces[Traces]
    Logs --> Backend[Chosen observability backend]
    Metrics --> Backend
    Traces --> Backend
    Backend --> Action[Dashboards · alerts · investigation]
```

Instrument with stable semantic conventions where possible, then choose a backend based on retention, query needs, access controls, and operating cost.

## Individual guides

| Guide | Contents |
|---|---|
| [OpenTelemetry — The Standard](opentelemetry-the-standard.md) | Instrument services once and export telemetry to compatible backends. |
| [Grafana Observability Stack (LGTM)](grafana-observability-stack-lgtm.md) | Assemble Loki, Grafana, Tempo, and Mimir for a self-managed stack. |
| [Prometheus + Grafana](prometheus-plus-grafana.md) | Collect metrics and build dashboards for services and infrastructure. |
| [Alertmanager Rules](alertmanager-rules.md) | Route actionable alerts with ownership, severity, and inhibition rules. |
| [Structured Logging](structured-logging.md) | Make application logs queryable and consistent across services. |
| [Distributed Tracing with Jaeger](distributed-tracing-with-jaeger.md) | Follow requests across service boundaries to investigate latency and errors. |
| [SLO/SLA Management](slo-sla-management.md) | Define reliability targets and use error budgets to guide operations. |
| [Automation references](automation.md) | Accurate inventory of repository automation and related product guides. |

Use instrumentation standards and project-local SDK dependencies first; add hosted or self-managed backends according to retention, access, and operating-cost needs.
