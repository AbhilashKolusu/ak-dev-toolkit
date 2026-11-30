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
| [OpenTelemetry — The Standard](opentelemetry-the-standard.md) | Configuration and implementation reference. |
| [Grafana Observability Stack (LGTM)](grafana-observability-stack-lgtm.md) | Configuration and implementation reference. |
| [Prometheus + Grafana](prometheus-plus-grafana.md) | Configuration and implementation reference. |
| [Alertmanager Rules](alertmanager-rules.md) | Configuration and implementation reference. |
| [Structured Logging](structured-logging.md) | Configuration and implementation reference. |
| [Distributed Tracing with Jaeger](distributed-tracing-with-jaeger.md) | Configuration and implementation reference. |
| [SLO/SLA Management](slo-sla-management.md) | Configuration and implementation reference. |
| [Scripts](scripts.md) | Configuration and implementation reference. |
