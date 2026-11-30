# Cloud Setup: AWS, Azure, and Google Cloud

Provider-specific learning paths for common developer tools and cloud service categories. This is a practical core catalog, not an exhaustive listing of every product or SKU.

> Cloud commands can expose data, change infrastructure, and incur charges. Start with read-only examples, use least-privilege identities, and verify tenant/account, project/subscription, region, and environment before making changes.

<!-- architecture-diagram-checked: conceptual flow, short labels, unique ids -->
```mermaid
flowchart LR
    Dev["Developer workstation"] -->|"uses"| Cli["Provider CLI and SDK"]
    Cli -->|"authenticates through"| Identity["Provider identity and policy"]
    Identity -->|"authorizes"| Api["Cloud control plane"]
    Api -->|"manages"| Services["Compute data network and delivery"]
    Services -->|"emits telemetry"| Observe["Logs metrics and cost data"]
```

## Provider guides

| Provider | Start here | Focus |
|---|---|---|
| AWS | [AWS setup](aws/README.md) and [AWS tools catalog](aws/tools.md) | IAM Identity Center, AWS CLI and SDKs, compute, storage, messaging, monitoring, and delivery. |
| Google Cloud | [Google Cloud setup](gcp/README.md) and [Google Cloud tools catalog](gcp/tools.md) | gcloud, project and IAM model, Cloud Run, GKE, data services, observability, and delivery. |
| Azure | [Azure setup](azure/README.md) and [Azure tools catalog](azure/tools.md) | Azure CLI, Entra ID and RBAC, App Service, Functions, containers, data, monitoring, and delivery. |

## Cross-cloud references

- [Multi-cloud service comparison](multi-cloud-reference.md)
- [Terraform and infrastructure as code](terraform.md)
- [Package Management and Toolchains](../../docs/package-management-and-toolchains.md)
- [Development Platforms](../../docs/platforms-and-workflows.md)

Keep provider CLIs as host tools, language SDKs in the application project's package manager, and IaC providers in the infrastructure project. Do not copy credentials between these layers.
