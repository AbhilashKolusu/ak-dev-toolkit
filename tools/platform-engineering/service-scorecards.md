# Service Scorecards

**Category:** [Platform engineering index](README.md)

Scorecards enforce standards across all services automatically:

```yaml
## scorecard.yaml — Define what "production-ready" means
name: Production Readiness
rules:
  - name: Has README
    rule: hasReadme
    weight: 1

  - name: Has CI/CD
    rule: hasCICD
    weight: 2

  - name: Has Monitoring
    rule: hasMonitoring
    weight: 3

  - name: Has On-Call
    rule: hasOnCallRotation
    weight: 3

  - name: Has SLO Defined
    rule: hasSLO
    weight: 2

  - name: No Critical Vulnerabilities
    rule: noHighVulns
    weight: 5

levels:
  - name: Bronze
    minimum_score: 3
  - name: Silver
    minimum_score: 7
  - name: Gold
    minimum_score: 14
```

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Dev["Developer request"]
    Portal["Portal or template"]
    Topic["Service Scorecards"]
    Pipeline["Automated delivery"]
    Platform["Supported platform path"]
    Dev -->|"starts"| Portal
    Portal -->|"selects"| Topic
    Topic -->|"generates"| Pipeline
    Pipeline -->|"delivers to"| Platform
```
