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
