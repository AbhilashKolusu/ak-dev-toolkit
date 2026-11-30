# Azure Developer Tools and Services

This catalog maps common development tasks to Azure tools and services. It focuses on widely used categories rather than every product. Examples are read-only unless explicitly noted.

<!-- architecture-diagram-checked: conceptual flow, short labels, unique ids -->
```mermaid
flowchart LR
    Source["Application source"] -->|"uses"| Sdk["Azure SDK in project"]
    Sdk -->|"gets identity from"| Entra["Entra ID or workload identity"]
    Entra -->|"is authorized by"| Rbac["Azure RBAC"]
    Sdk -->|"calls"| Services["Azure services"]
    Cli["Azure CLI or PowerShell"] -->|"administers"| Services
    Services -->|"sends telemetry"| Ops["Azure Monitor and Cost Management"]
```

## Access, command line, and libraries

| Tool | What it does | Typical use | Setup and example |
|---|---|---|---|
| Azure Portal | Browser interface for Azure resources | Guided setup and resource inspection | Sign in through Microsoft Entra ID and verify tenant/subscription. |
| Azure Cloud Shell | Managed shell with Azure CLI and PowerShell | Short interactive tasks without local installation | Launch from the Portal; inspect `az account show` before use. |
| Azure CLI | Cross-platform terminal tool named `az` | Repeatable resource inspection and administration | Install from [Microsoft Learn](https://learn.microsoft.com/cli/azure/install-azure-cli); use `az account list --output table` to inspect access. |
| Azure PowerShell | PowerShell modules for Azure management | PowerShell-oriented automation and administration | Install the supported Az modules following Microsoft's current guide; use managed or federated identity for automation. |
| Azure SDKs | Language libraries for Azure services | Access services from application code | Use project package managers; examples: Python `uv add azure-storage-blob`, Node.js `npm install @azure/storage-blob`, .NET `dotnet add package Azure.Storage.Blobs`. |
| Bicep | Azure-native declarative infrastructure language | Author and validate Azure resource templates | Use the Azure CLI or supported VS Code tooling; review deployment what-if output before changes. |
| ARM templates | JSON resource deployment format | Consume or maintain existing Azure template workflows | Prefer Bicep for new Azure-native authoring when appropriate; keep templates and parameters reviewed. |
| Terraform Azure provider | Provider plugin for Terraform | Shared IaC workflow across providers | Pin versions and run `terraform plan`; protect remote state and credentials. |

## Compute and containers

| Service | Use case | Safe first look |
|---|---|---|
| Virtual Machines | OS-level control and legacy-compatible workloads | Inventory approved VMs with `az vm list --output table`. |
| App Service | Managed web apps and APIs | Inspect apps with `az webapp list --output table`. |
| Azure Functions | Event-driven functions | Review the function app inventory with `az functionapp list --output table`. |
| Azure Container Apps | Managed container apps and jobs | Choose for many serverless/container workloads without managing Kubernetes directly. |
| AKS | Managed Kubernetes | Use when Kubernetes APIs and ecosystem needs justify cluster operations. |
| Azure Container Registry | Container image storage | Use scoped registry access, scanning, and immutable tags in release workflows. |

Do not expose management ports or public endpoints by default. Choose compute based on scaling behavior, runtime support, networking, and operations.

## Storage, databases, and analytics

| Service | Use case | Setup considerations |
|---|---|---|
| Azure Blob Storage | Object storage, backups, and static assets | Configure identity, encryption, lifecycle, retention, and private access. |
| Azure Files / Managed Disks | Shared files and VM storage | Match access protocol and performance to workload needs. |
| Azure SQL Database | Managed relational applications | Plan network access, backups, maintenance, and identity-based authentication. |
| Azure Database for PostgreSQL | Managed PostgreSQL workloads | Review supported versions, private networking, backup, and extension support. |
| Cosmos DB | Globally distributed NoSQL workloads | Choose API and consistency model based on access patterns and cost. |
| Microsoft Fabric / Synapse services | Analytics and data integration | Validate product fit, governance, and consumption billing. |

Read-only example for a subscription you administer: `az storage account list --output table`.

## Networking, messaging, and identity

| Tool or service | Purpose |
|---|---|
| Virtual Network, subnet, NSG, Private Link | Network isolation and controlled service connectivity. |
| Azure DNS, Load Balancer, Application Gateway, Front Door | Name resolution, traffic routing, application delivery, and edge protection. |
| Service Bus | Durable queues and enterprise messaging. |
| Event Grid | Event routing and reactive integrations. |
| Event Hubs | High-throughput event ingestion and streaming. |
| Microsoft Entra ID and Azure RBAC | Human/workload identity and scoped resource authorization. |
| Managed identities | Let supported workloads access services without embedded credentials. |
| Key Vault | Store certificates, keys, and secrets under access policy. |

## Build, observe, secure, and control cost

| Tool | Role |
|---|---|
| GitHub Actions / Azure Pipelines | Build, test, and deliver applications using approved federated credentials. |
| Azure Container Registry | Store container images near Azure deployment targets. |
| Azure Monitor / Application Insights | Metrics, logs, alerts, and application performance data. |
| Log Analytics | Query and retain operational logs. |
| Defender for Cloud | Cloud posture and workload security capabilities according to configuration and plan. |
| Azure Policy | Enforce or audit resource configuration at assigned scopes. |
| Cost Management + Billing | Review spend, forecasts, and budgets. |

Plan diagnostic settings and retention deliberately because telemetry ingestion and retention can incur charges.

## Related setup

- [Azure setup and resource model](README.md)
- [Terraform and infrastructure as code](../terraform.md)
- [Package Management and Toolchains](../../../docs/package-management-and-toolchains.md)
- [Azure Well-Architected Framework](https://learn.microsoft.com/azure/well-architected/)
