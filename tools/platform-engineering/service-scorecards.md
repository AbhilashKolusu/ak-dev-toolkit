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
