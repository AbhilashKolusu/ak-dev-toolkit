# IaC Security

**Category:** [DevSecOps index](README.md)

```bash
## Checkov — scan Terraform, CloudFormation, Kubernetes YAML
pip install checkov

## Scan Terraform
checkov -d ./terraform/ --framework terraform

## Scan Kubernetes manifests
checkov -d ./k8s/ --framework kubernetes

## Scan Docker Compose
checkov -f docker-compose.yaml --framework compose

## Output for GitHub Actions
checkov -d . --output-format sarif --output-file-path .

## tfsec — Terraform-specific
brew install tfsec
tfsec . --format sarif > tfsec-results.sarif
```

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Source["Source and dependencies"]
    Topic["IaC Security"]
    Policy["Security controls"]
    Review["Findings and review"]
    Release["Approved release"]
    Source -->|"is checked by"| Topic
    Topic -->|"enforces"| Policy
    Policy -->|"produces"| Review
    Review -->|"gates"| Release
```
