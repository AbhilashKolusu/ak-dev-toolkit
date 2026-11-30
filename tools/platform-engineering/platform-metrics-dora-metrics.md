# Platform Metrics (DORA Metrics)

**Category:** [Platform engineering index](README.md)

Track platform success with DORA metrics:

```python
## scripts/dora_metrics.py collects:
## - Deployment Frequency: How often you deploy to prod
## - Lead Time for Changes: Commit → production
## - Change Failure Rate: % of deployments that cause incidents
## - Mean Time to Restore: How long to recover from failures

## Industry benchmarks:
## Elite:  Deploy multiple times/day, <1hr lead time, <5% failure, <1hr restore
## High:   Deploy daily-weekly, <1wk lead time, <15% failure, <24hr restore
## Medium: Deploy weekly-monthly, 1wk-1mo lead time
## Low:    Deploy monthly or less
```

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Dev["Developer request"]
    Portal["Portal or template"]
    Topic["Platform Metrics DORA Metrics"]
    Pipeline["Automated delivery"]
    Platform["Supported platform path"]
    Dev -->|"starts"| Portal
    Portal -->|"selects"| Topic
    Topic -->|"generates"| Pipeline
    Pipeline -->|"delivers to"| Platform
```
