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

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Dev["Developer and source"]
    Topic["Container Security"]
    Controls["Security controls"]
    Ci["CI review"]
    Release["Approved release"]
    Dev -->|"adopts"| Topic
    Topic -->|"configures"| Controls
    Controls -->|"runs in"| Ci
    Ci -->|"gates"| Release
```
