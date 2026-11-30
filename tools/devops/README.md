# DevOps Tools Central Index

This folder contains curated DevOps tooling guidance, installation instructions, and best practices for a modern infrastructure and automation stack.

**Reviewed:** November 2026. Prefer supported stable releases and pin versions in the repository that uses each tool.

## Goal
- Centralize setup and configuration across every tool.
- Include official installation and release references, security and usability patterns.
- Provide a high-level map for teams to choose the right tool for each workflow.

## Contents
- [Ansible](ansible/README.md) - Provisioning and configuration management.
- [Argo CD](argocd/README.md) - GitOps reconciliation for Kubernetes applications.
- [AWS](aws/README.md) - AWS CLI and cloud provisioning reference.
- [Docker](docker/README.md) - Container images, Compose, BuildKit, and local workflows.
- [ELK Stack](elk-stack/README.md) - Elasticsearch, Logstash, and Kibana log pipelines.
- [Jenkins](jenkins/README.md) - CI/CD server administration and pipeline patterns.
- [Kafka](../../frameworks/event-streaming/kafka.md) - Event streaming concepts and operations.
- [Kubernetes](kubernetes/README.md) - Cluster operations, workload delivery, and security.
- [Prometheus + Grafana](prometheus-grafana/README.md) - Metrics, dashboards, and alerting.
- [Terraform](terraform/README.md) - Infrastructure as code and state management.
- [Vault](vault/README.md) - Centralized secrets and dynamic credentials.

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

# Open the cross-tool guide
less complete-setup/README.md
```

Use the [package-management guide](../../docs/package-management-and-toolchains.md) to distinguish host-installed CLIs from project dependencies. Use this toolset where it matches your deployment model; Kubernetes, GitOps, and multi-tool platforms add operational cost.

## Next actions
1. Visit specific tool subfolder and follow README instructions.
2. Add a tool only when it has a clear use case and a maintained guide.
3. Keep this README in sync with tool versions and link back to architecture decisions. 