# Scripts

**Category:** [Observability index](README.md)

| Script | Purpose |
|--------|---------|
| `scripts/setup_otel_collector.sh` | Deploy OpenTelemetry Collector |
| `scripts/trace_analyzer.py` | Analyze traces for latency hotspots |
| `scripts/alert_manager_setup.sh` | Configure Alertmanager routing |
| `configs/otel-collector.yaml` | OTEL Collector config |
| `configs/grafana-dashboards/` | Pre-built Grafana dashboards |

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    App["Application"]
    Instrument["Instrumentation"]
    Topic["Scripts"]
    Backend["Telemetry backend"]
    Alert["Dashboards and alerts"]
    App -->|"emits"| Instrument
    Instrument -->|"is configured by"| Topic
    Topic -->|"sends to"| Backend
    Backend -->|"drives"| Alert
```
