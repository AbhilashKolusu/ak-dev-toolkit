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
