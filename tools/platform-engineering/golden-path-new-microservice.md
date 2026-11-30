# Golden Path: New Microservice

**Category:** [Platform engineering index](README.md)

A "golden path" is an opinionated, pre-approved template for common scenarios.

```bash
## Create new service from golden path template
cookiecutter gh:your-org/service-template

## Prompts:
## service_name: payment-processor
## language: python
## database: postgres
## cache: redis
## deploy_target: kubernetes

## Result: A fully configured service with:
## ✓ Dockerfile + docker-compose.yaml
## ✓ GitHub Actions CI/CD
## ✓ Terraform module for infra
## ✓ OpenTelemetry instrumentation
## ✓ Health check endpoints
## ✓ Prometheus metrics
## ✓ Structured logging
## ✓ README + runbook template
## ✓ On-call rotation template
```
