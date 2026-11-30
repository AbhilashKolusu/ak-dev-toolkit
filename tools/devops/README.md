# DevOps Tools Central Index

This folder contains curated DevOps tooling guidance, installation instructions, and best practices for a modern infrastructure and automation stack.

**Reviewed:** November 2026. Prefer supported stable releases and pin versions in the repository that uses each tool.

## Goal
- Centralize setup and configuration across every tool.
- Include official installation and release references, security and usability patterns.
- Provide a high-level map for teams to choose the right tool for each workflow.

## Contents
- `ansible/` - Infrastructure as code for provisioning and configuration management.
- `argocd/` - GitOps continuous delivery for Kubernetes.
- `aws/` - AWS CLI and cloud service provisioning guidance.
- `docker/` - Containerization, BuildKit, compose, and advanced Dockerfile practices.
- `elk-stack/` - ElasticSearch, Logstash, and Kibana logging pipeline.
- `jenkins/` - CI/CD server setup and pipeline scripting.
- `kubernetes/` - Kubernetes cluster deployment, security, and operations.
- `prometheus-grafana/` - Monitoring, observability, and dashboarding.
- `terraform/` - Immutable infrastructure as code for multi-cloud.
- `vault/` - Secrets management and encryption as a service.

## Delivery workflow

```mermaid
flowchart LR
    Source[Git source] --> CI[CI: build · test · scan]
    CI --> Artifact[Versioned artifact]
    Artifact --> IaC[Infrastructure as code]
    IaC --> Deploy[GitOps or deployment pipeline]
    Deploy --> Runtime[Kubernetes · containers · cloud]
    Runtime --> Obs[Metrics · logs · traces]
    Obs --> Source
```

## Current choices to evaluate

| Need | Common choices | Decision note |
|---|---|---|
| CI/CD | GitHub Actions, GitLab CI, Jenkins | Prefer the platform already supported by the team |
| Infrastructure as code | Terraform, OpenTofu, Pulumi, Bicep / CloudFormation | Consider provider needs, state handling, and team language skills |
| Kubernetes delivery | Argo CD, Flux | Use only when Kubernetes is part of the actual operating model |
| Containers | Docker / BuildKit, Podman | Pin base images and scan artifacts before release |
| Observability | OpenTelemetry, Prometheus, Grafana | Standardize instrumentation before adding vendor-specific agents |

Tool capabilities and licenses change; use each project's official documentation and support policy.

## Quick-start commands
```bash
# Clone repo
git clone https://github.com/<your-org>/ak-dev-toolkit.git
cd ak-dev-toolkit/tools/devops

# Read the master guide
less README.md

# Open the recommended deep dive
less complete-setup/devops-tool-analysis.md
```

## Next actions
1. Visit specific tool subfolder and follow README instructions.
2. Add a tool only when it has a clear use case and a maintained guide.
3. Keep this README in sync with tool versions and link back to architecture decisions. 