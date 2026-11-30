# Structured Logging

**Category:** [Observability index](README.md)

```python
## Always use structured (JSON) logs in production
import structlog
import logging

structlog.configure(
    processors=[
        structlog.stdlib.filter_by_level,
        structlog.stdlib.add_logger_name,
        structlog.stdlib.add_log_level,
        structlog.stdlib.PositionalArgumentsFormatter(),
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.StackInfoRenderer(),
        structlog.processors.format_exc_info,
        structlog.processors.JSONRenderer(),  # Output as JSON
    ],
    logger_factory=structlog.stdlib.LoggerFactory(),
)

log = structlog.get_logger()

## Add context that propagates through the call stack
log = log.bind(service="payment-service", request_id="req-123", user_id="user-456")

log.info("payment_processed", amount=99.99, currency="USD", payment_method="card")
## Output: {"event": "payment_processed", "amount": 99.99, "currency": "USD", "service": "payment-service", ...}

log.error("payment_failed", error="insufficient_funds", retry_count=3)
```

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    App["Application"]
    Instrument["Instrumentation"]
    Topic["Structured Logging"]
    Backend["Telemetry backend"]
    Alert["Dashboards and alerts"]
    App -->|"emits"| Instrument
    Instrument -->|"is configured by"| Topic
    Topic -->|"sends to"| Backend
    Backend -->|"drives"| Alert
```
