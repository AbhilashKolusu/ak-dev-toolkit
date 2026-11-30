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
