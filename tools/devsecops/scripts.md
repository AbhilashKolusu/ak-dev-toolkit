# Scripts

**Category:** [DevSecOps index](README.md)

| Script | Purpose |
|--------|---------|
| `scripts/security_pipeline.sh` | Full security scan pipeline |
| `scripts/sbom_generate.sh` | Generate and sign SBOM |
| `scripts/vuln_report.py` | Aggregate vulnerability report |
| `scripts/secrets_audit.sh` | Scan for secrets across repos |
| `policies/` | Kyverno/OPA policy library |

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Source["Source and dependencies"]
    Topic["Scripts"]
    Policy["Security controls"]
    Review["Findings and review"]
    Release["Approved release"]
    Source -->|"is checked by"| Topic
    Topic -->|"enforces"| Policy
    Policy -->|"produces"| Review
    Review -->|"gates"| Release
```
