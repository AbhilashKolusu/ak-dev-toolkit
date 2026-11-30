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

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Dev["Developer request"]
    Portal["Portal or template"]
    Topic["Golden Path: New Microservice"]
    Pipeline["Automated delivery"]
    Platform["Supported platform path"]
    Dev -->|"starts"| Portal
    Portal -->|"selects"| Topic
    Topic -->|"generates"| Pipeline
    Pipeline -->|"delivers to"| Platform
```
