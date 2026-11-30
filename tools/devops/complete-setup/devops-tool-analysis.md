# DevOps Tool Comparison

Use this page to understand how common tools fit together. Tool selection depends on team skills, compliance, scale, and the platform already in use; the list is not a required stack.

| Tool | Common use and where it fits | How packages are managed |
|---|---|---|
| Ansible | Host configuration and repeatable operational tasks; common in hybrid and VM environments. | Install the CLI using a supported Python environment or official package; manage reusable collections separately. |
| Argo CD | GitOps reconciliation for Kubernetes clusters. | Install the controller using its supported Kubernetes installation method; the CLI is a separate host tool. |
| AWS CLI | Administrative and automation access to AWS services. | Install from AWS's official installer for the host OS; application SDKs are separate project dependencies. |
| Docker | Local development, CI, and application image packaging. | Docker Engine/Desktop is a host tool; application libraries are installed inside image builds from project manifests. |
| Kubernetes | Scheduling and operating container workloads. | `kubectl` is a client tool; clusters are managed or provisioned separately. Cluster add-ons use the cluster's supported packaging method. |
| Terraform | Declarative infrastructure changes across providers. | Install the CLI through an approved tool manager; providers and modules are separately versioned and recorded in project configuration/lock data. |
| Vault | Central secret lifecycle and dynamic credentials. | The CLI and server are separate components; choose the deployment and client SDKs according to the host/application. |
| Jenkins | Self-managed CI/CD for teams that need its plugin and execution model. | Install the server as an OS/container package; plugins have their own compatibility and update lifecycle. |
| Kafka | Durable event streaming and asynchronous integration. | Brokers are a service/runtime deployment; language clients are project dependencies. |
| Prometheus + Grafana | Infrastructure and application metrics, dashboards, and alerting. | Server components are deployed as services or containers; instrumentation libraries belong in each application. |
| ELK Stack | Log ingestion, indexing, search, and visualization. | Each server component and integration has its own version/support policy; avoid assuming a single package command installs a supported stack. |

Use official vendor installation and support pages for macOS, Windows, and Linux. For host package managers, runtime managers, and project dependency manifests, see [Package Management and Toolchains](../../../docs/package-management-and-toolchains.md).

## Match the toolchain to the workload

- A small service may need a project package manager, CI, and a managed runtime—not Kubernetes, Jenkins, and a self-operated observability cluster.
- A Kubernetes platform may benefit from GitOps, image scanning, policy checks, and metrics when operators can maintain them.
- Infrastructure changes should be reviewed and planned before application deployment; keep state and credentials protected.
- Centralized secrets, monitoring, and event streaming solve different problems and should not be combined into one "DevOps stack" by default.

## Build a sequence, not a bundle

```mermaid
flowchart LR
    Source[Source + lockfiles] --> CI[Build · test · security review]
    CI --> Artifact[Versioned application artifact]
    IaC[Reviewed infrastructure code] --> Platform[Target infrastructure]
    Artifact --> Deploy[Approved deployment]
    Platform --> Deploy
    Deploy --> Observe[Operations and feedback]
```

For folder-level setup and operations notes, return to the [DevOps index](../README.md).
