# SLO/SLA Management

**Category:** [Observability index](README.md)

```python
## Define SLOs as code
slos = {
    "payment-service": {
        "availability": {
            "target": 0.999,     # 99.9% = 43.8 min downtime/month
            "window": "30d",
            "metric": "http_requests_total",
            "good_filter": 'status!~"5.."',
        },
        "latency": {
            "target": 0.95,      # 95% of requests under threshold
            "threshold_ms": 500,
            "window": "30d",
        },
    }
}
```

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    App["Application"]
    Instrument["Instrumentation"]
    Topic["SLO/SLA Management"]
    Backend["Telemetry backend"]
    Alert["Dashboards and alerts"]
    App -->|"emits"| Instrument
    Instrument -->|"is configured by"| Topic
    Topic -->|"sends to"| Backend
    Backend -->|"drives"| Alert
```
