# DevOps Toolchain Guide

This index connects the repository's focused DevOps guides. Tool versions, licenses, and support windows change; use each official release/support page rather than carrying a fixed version number in a generic checklist.

For a comparison of the tools and how their package lifecycles differ, see [DevOps Tool Comparison](devops-tool-analysis.md).

## Tool guides

| Area | Guide | Common use |
|---|---|---|
| Configuration management | [Ansible](../ansible/README.md) | Configure hosts and automate repeatable operations. |
| Kubernetes delivery | [Argo CD](../argocd/README.md) | Reconcile application configuration from Git. |
| Cloud CLI | [AWS](../aws/README.md) | Work with AWS accounts and services using approved credentials. |
| Containers | [Docker](../docker/README.md) | Build and run OCI-compatible application environments. |
| Event streaming | [Kafka](../../../frameworks/event-streaming/kafka.md) | Handle durable event streams and asynchronous integration. |
| Logging | [ELK Stack](../elk-stack/README.md) | Collect, search, and visualize application and infrastructure logs. |
| CI/CD | [Jenkins](../jenkins/README.md) | Run self-managed build and delivery pipelines. |
| Cluster orchestration | [Kubernetes](../kubernetes/README.md) | Schedule and manage containerized workloads at scale. |
| Metrics and dashboards | [Prometheus + Grafana](../prometheus-grafana/README.md) | Collect service metrics, dashboards, and alerts. |
| Infrastructure as code | [Terraform](../terraform/README.md) | Review and manage cloud infrastructure changes as code. |
| Secrets | [Vault](../vault/README.md) | Centralize secret access and lifecycle controls. |

## How the tools fit together

```mermaid
flowchart LR
    Git[Version-controlled source] --> CI[Build · test · scan]
    CI --> Artifact[Versioned artifact]
    IaC[Infrastructure as code] --> Platform[Cloud · VM · cluster]
    Artifact --> Delivery[Approved deployment]
    Platform --> Delivery
    Delivery --> Runtime[Application runtime]
    Runtime --> Telemetry[Metrics · logs · traces]
```

Start with the smallest set that matches the actual operating model. Kubernetes, a separate GitOps controller, multiple CI systems, and self-hosted observability each add operational responsibility.

## Reproducible installation

- Install host CLIs using the official instructions for macOS, Windows, or the Linux distribution.
- Pin application dependencies in the project's package manifest and lockfile.
- Keep infrastructure and application dependencies separate.
- Use least-privilege cloud credentials, protected deployment environments, and reviewed changes.
- Confirm resource costs, quotas, regions, and cleanup steps before creating cloud infrastructure.

See [Setup](../../../setup/README.md), [Package Management and Toolchains](../../../docs/package-management-and-toolchains.md), and [Development Platforms](../../../docs/platforms-and-workflows.md).
