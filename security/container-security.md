# Container Security

**Category:** [Security index](README.md)

```bash
## Trivy — comprehensive vulnerability scanner
brew install trivy
trivy image python:3.12-slim
trivy fs .
trivy config .   # IaC scanning (Dockerfile, k8s, Terraform)

## Hadolint — Dockerfile linter
brew install hadolint
hadolint Dockerfile
```

---
