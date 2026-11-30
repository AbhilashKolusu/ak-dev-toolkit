# Container Security

**Category:** [DevSecOps index](README.md)

```bash
## Trivy — comprehensive vulnerability scanner
brew install trivy

## Scan image
trivy image --severity HIGH,CRITICAL your-image:latest

## Scan local filesystem
trivy fs --severity HIGH,CRITICAL .

## Scan IaC (Terraform, Kubernetes YAML)
trivy config ./terraform/
trivy config ./k8s/

## Scan in CI (fail on critical)
trivy image --exit-code 1 --severity CRITICAL your-image:latest

## Generate SARIF for GitHub Security tab
trivy image --format sarif --output trivy-results.sarif your-image:latest
```

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Source["Source and dependencies"]
    Topic["Container Security"]
    Policy["Security controls"]
    Review["Findings and review"]
    Release["Approved release"]
    Source -->|"is checked by"| Topic
    Topic -->|"enforces"| Policy
    Policy -->|"produces"| Review
    Review -->|"gates"| Release
```
