# DevSecOps Maturity Model

**Category:** [DevSecOps index](README.md)

```
Level 1: Reactive        → Fix vulns when discovered in production
Level 2: Preventive      → Scan in CI, block on critical issues
Level 3: Proactive       → Threat modeling, SAST/DAST, SCA
Level 4: Continuous      → Real-time monitoring, automated remediation
Level 5: Predictive      → AI-driven threat detection, zero-trust
```

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Source["Source and dependencies"]
    Topic["DevSecOps Maturity Model"]
    Policy["Security controls"]
    Review["Findings and review"]
    Release["Approved release"]
    Source -->|"is checked by"| Topic
    Topic -->|"enforces"| Policy
    Policy -->|"produces"| Review
    Review -->|"gates"| Release
```
