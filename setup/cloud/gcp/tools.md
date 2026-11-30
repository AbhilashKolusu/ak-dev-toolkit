# Google Cloud Developer Tools and Services

This catalog covers common developer-facing tools and services, not every Google Cloud product. Use the active project and identity deliberately; examples below inspect state and do not create resources.

<!-- architecture-diagram-checked: conceptual flow, short labels, unique ids -->
```mermaid
flowchart LR
    Source["Application source"] -->|"uses"| Library["Google Cloud client library"]
    Library -->|"uses credentials from"| Identity["ADC or workload identity"]
    Identity -->|"authorizes in"| Project["Project IAM"]
    Library -->|"calls"| Services["Google Cloud services"]
    Cli["gcloud CLI"] -->|"administers"| Services
    Services -->|"sends telemetry"| Ops["Logging Monitoring and Billing"]
```

## Access, command line, and libraries

| Tool | What it does | Typical use | Setup and example |
|---|---|---|---|
| Google Cloud Console | Browser UI for projects, services, and billing | Guided setup and service inspection | Sign in with an approved account; verify the selected project. |
| Cloud Shell | Browser-based shell with Google Cloud CLI | Short interactive tasks without local installation | Launch from the Console; inspect `gcloud config list` before use. |
| Google Cloud CLI | `gcloud` command line for services and IAM | Repeatable inspection and administration | Install from the [official guide](https://cloud.google.com/sdk/docs/install); use `gcloud auth list` and `gcloud projects list` to inspect context. |
| ADC | Standard credential discovery for Google client libraries | Local application development and supported workloads | Use documented local login for development; use attached identity or federation for workloads. |
| Client libraries | Language-specific APIs for Google Cloud services | Call services from application code | Install dependencies per project; for example, Python `uv add google-cloud-storage`, Node.js `npm install @google-cloud/storage`. |
| Terraform Google provider | Infrastructure provider for Terraform | Manage supported cloud resources declaratively | Pin provider versions and review `terraform plan`; do not store state in a public repository. |
| Config Connector | Kubernetes-style resource management for supported Google Cloud resources | Manage cloud resources through Kubernetes workflows | Use only where the platform team operates the required GKE and identity setup. |

## Compute and containers

| Service | Use case | Safe first look |
|---|---|---|
| Compute Engine | Virtual machines and custom OS workloads | Inspect approved VMs with `gcloud compute instances list --project=PROJECT_ID`. |
| Cloud Run | Managed container and function-like workloads | Inspect services with `gcloud run services list --project=PROJECT_ID --region=REGION`. |
| Google Kubernetes Engine | Managed Kubernetes | Review cluster inventory with `gcloud container clusters list --project=PROJECT_ID`. |
| Cloud Functions | Event-triggered functions | Check current product/runtime guidance and supported deployment options. |
| Artifact Registry | Container and language package repositories | Use repository-level IAM and scan artifacts before deployment. |

Use Cloud Run for many stateless container workloads; select GKE when Kubernetes APIs or orchestration features justify its operational cost.

## Storage, databases, and analytics

| Service | Use case | Setup considerations |
|---|---|---|
| Cloud Storage | Object storage and data lake objects | Set IAM, retention, versioning, and lifecycle intentionally. |
| Persistent Disk / Filestore | Block and file storage for compute workloads | Match durability, performance, and shared access needs. |
| Cloud SQL | Managed relational databases | Review connectivity, backups, maintenance, and private IP options. |
| Firestore | Managed document database | Model queries and security rules around application access patterns. |
| Spanner | Horizontally scalable relational workloads | Validate consistency, schema, and cost needs before adoption. |
| BigQuery | Analytics warehouse and SQL analysis | Govern datasets; query scans can incur cost. |

Read-only example for a project you administer: `gcloud storage buckets list --project=PROJECT_ID`.

## Networking, integration, and identity

| Tool or service | Purpose |
|---|---|
| VPC networks, subnets, firewall rules | Isolate workloads and control network paths. |
| Cloud Load Balancing, Cloud DNS, Cloud CDN | Traffic distribution, naming, and content delivery. |
| Pub/Sub | Asynchronous event delivery and messaging. |
| Cloud IAM | Grant roles to users, groups, and workload identities. |
| Secret Manager | Store secrets with access policies and rotation workflows. |

Prefer workload identity mechanisms over downloaded key files. Use private networking and least-privilege service accounts.

## Build, observe, secure, and control cost

| Tool | Role |
|---|---|
| Cloud Build | Managed build and CI tasks. |
| Cloud Deploy | Delivery workflows for supported targets. |
| Cloud Logging | Centralized log collection and query. |
| Cloud Monitoring / Trace / Error Reporting | Metrics, alerting, distributed tracing, and error analysis. |
| Security Command Center | Security posture and findings according to enabled tier and configuration. |
| Cloud Billing reports and budgets | Spend visibility and budget alerts. |

Review logging retention, data residency, API enablement, and billing before broad rollout.

## Related setup

- [Google Cloud setup and project model](README.md)
- [Terraform and infrastructure as code](../terraform.md)
- [Package Management and Toolchains](../../../docs/package-management-and-toolchains.md)
- [Google Cloud architecture framework](https://cloud.google.com/architecture/framework)
