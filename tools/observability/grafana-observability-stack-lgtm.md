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
