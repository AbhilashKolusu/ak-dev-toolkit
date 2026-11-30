# Grafana Observability Stack (LGTM)

**Category:** [Observability index](README.md)

The modern open-source observability stack:

```
LGTM = Loki (logs) + Grafana (UI) + Tempo (traces) + Mimir (metrics)
```

```bash
## Deploy full stack with Docker Compose
git clone https://github.com/grafana/docker-otel-lgtm
cd docker-otel-lgtm
docker compose up

## OTEL endpoint: http://localhost:4317 (gRPC) / http://localhost:4318 (HTTP)
## Grafana UI: http://localhost:3000 (admin/admin)
```

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    App["Application"]
    Instrument["Instrumentation"]
    Topic["Grafana Observability Stack LGTM"]
    Backend["Telemetry backend"]
    Alert["Dashboards and alerts"]
    App -->|"emits"| Instrument
    Instrument -->|"is configured by"| Topic
    Topic -->|"sends to"| Backend
    Backend -->|"drives"| Alert
```
