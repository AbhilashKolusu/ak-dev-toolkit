# Distributed Tracing with Jaeger

**Category:** [Observability index](README.md)

```bash
## Run Jaeger all-in-one (development)
docker run -d --name jaeger \
  -e COLLECTOR_OTLP_ENABLED=true \
  -p 16686:16686 \  # UI
  -p 4317:4317 \    # OTLP gRPC
  -p 4318:4318 \    # OTLP HTTP
  jaegertracing/all-in-one:latest

## View traces at http://localhost:16686
```

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    App["Application"]
    Instrument["Instrumentation"]
    Topic["Distributed Tracing with Jaeger"]
    Backend["Telemetry backend"]
    Alert["Dashboards and alerts"]
    App -->|"emits"| Instrument
    Instrument -->|"is configured by"| Topic
    Topic -->|"sends to"| Backend
    Backend -->|"drives"| Alert
```
