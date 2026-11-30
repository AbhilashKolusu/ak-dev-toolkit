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
