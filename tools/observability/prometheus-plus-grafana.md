# Prometheus + Grafana

**Category:** [Observability index](README.md)

```bash
## Quick start with Helm
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm repo update

## Install kube-prometheus-stack (Prometheus + Grafana + Alertmanager + node-exporter)
helm install kube-prom prometheus-community/kube-prometheus-stack \
  --namespace monitoring --create-namespace \
  --set grafana.adminPassword=your-password

## Port forward Grafana
kubectl port-forward -n monitoring svc/kube-prom-grafana 3000:80

## Port forward Prometheus
kubectl port-forward -n monitoring svc/kube-prom-kube-prometheus-prometheus 9090:9090

## Port forward Alertmanager
kubectl port-forward -n monitoring svc/kube-prom-kube-prometheus-alertmanager 9093:9093
```

## Key PromQL Queries

```promql
## Request rate (per service, per 5 min)
rate(http_requests_total{service="payment"}[5m])

## Error rate (% of requests that are 5xx)
sum(rate(http_requests_total{status=~"5.."}[5m]))
/ sum(rate(http_requests_total[5m])) * 100

## P99 latency
histogram_quantile(0.99, sum(rate(http_request_duration_seconds_bucket[5m])) by (le, service))

## Pod CPU usage
sum(rate(container_cpu_usage_seconds_total{namespace="production"}[5m])) by (pod)

## SLO: % of requests under 500ms
sum(rate(http_request_duration_seconds_bucket{le="0.5"}[1h]))
/ sum(rate(http_request_duration_seconds_count[1h])) * 100
```

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    App["Application"]
    Instrument["Instrumentation"]
    Topic["Prometheus + Grafana"]
    Backend["Telemetry backend"]
    Alert["Dashboards and alerts"]
    App -->|"emits"| Instrument
    Instrument -->|"is configured by"| Topic
    Topic -->|"sends to"| Backend
    Backend -->|"drives"| Alert
```
