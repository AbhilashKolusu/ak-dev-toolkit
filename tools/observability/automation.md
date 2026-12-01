# Observability Automation References

There are no checked-in shell scripts for deploying an OpenTelemetry Collector or configuring Alertmanager in this directory. Use the existing product guides and official configuration references instead of relying on the stale script list formerly shown here.

| Resource | Purpose |
|---|---|
| [OpenTelemetry](opentelemetry-the-standard.md) | Instrumentation and telemetry conventions. |
| [Prometheus and Grafana](prometheus-plus-grafana.md) | Metrics collection and visualization. |
| [Distributed tracing](distributed-tracing-with-jaeger.md) | Trace concepts and tooling. |
| [Alerting](alertmanager-rules.md) | Alert design and routing considerations. |

For deployment, follow the selected product's current official documentation and your environment's reviewed infrastructure workflow. This repository does not provide an installer or deployment automation here.

## Observability flow

```mermaid
flowchart LR
    App["Application"]
    Telemetry["Metrics, logs, traces"]
    Backend["Supported telemetry backend"]
    Review["Dashboards and alerts"]
    Action["Owned operational response"]
    App --> Telemetry --> Backend --> Review --> Action
```
