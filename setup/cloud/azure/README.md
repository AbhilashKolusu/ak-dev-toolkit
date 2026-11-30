# Azure Setup

Azure organizes resources through Microsoft Entra tenants, management groups, subscriptions, resource groups, and resources. Azure role-based access control (RBAC) controls access at defined scopes.

<!-- architecture-diagram-checked: conceptual flow, short labels, unique ids -->
```mermaid
flowchart LR
    Dev["Developer workstation"] -->|"runs"| Cli["Azure CLI or SDK"]
    Cli -->|"authenticates with"| Entra["Microsoft Entra ID"]
    Entra -->|"is scoped by"| Rbac["Azure RBAC"]
    Rbac -->|"authorizes"| Arm["Azure Resource Manager"]
    Arm -->|"manages"| Services["Compute data and networking"]
    Services -->|"sends telemetry"| Observe["Azure Monitor and Activity Log"]
```

## What Azure is useful for

- Host web applications with App Service, containers with Container Apps or AKS, and event-driven code with Azure Functions.
- Store blobs and files in Storage; use Azure SQL, PostgreSQL, or Cosmos DB for application data.
- Connect systems with Service Bus, Event Grid, or Event Hubs.
- Manage secrets with Key Vault and identities with managed identities.
- Operate workloads with Azure Monitor, Application Insights, and Log Analytics.

Select services based on workload, availability, data location, team skills, compliance, and total cost. Provider-managed services still require access, backup, and lifecycle design.

## Install Azure CLI

Use the current [official Azure CLI installation guide](https://learn.microsoft.com/cli/azure/install-azure-cli) for macOS, Windows, Linux/WSL, containers, or Azure Cloud Shell.

| Platform | Common option |
|---|---|
| macOS | Homebrew: `brew install azure-cli` |
| Windows | WinGet or the official Microsoft installer |
| Linux / WSL | Distribution-specific package steps in Microsoft Learn |
| Any supported host | Azure Cloud Shell for browser-based command-line work |

Verify the installation with `az version`.

## Authenticate and select a subscription

For an interactive developer session, use browser-based sign-in. Automation should use an approved workload identity such as managed identity or federated credentials, not a human password.

```bash
az login
az account list --output table
az account show --output table
az account set --subscription SUBSCRIPTION_ID
```

The last command changes the CLI's active subscription context. Verify the result before continuing. Never put tokens, passwords, or client secrets in scripts or source control.

## Azure resource model

```text
Microsoft Entra tenant
└── Management group
    └── Subscription
        └── Resource group
            └── Azure resource
```

Subscriptions are billing and access boundaries; resource groups collect resources for lifecycle and policy management. Regions are selected per resource and service.

## Developer tool layers

1. **Azure Portal and Cloud Shell:** browser management and a pre-authenticated shell.
2. **Azure CLI / Azure PowerShell:** host tools for scripting and administration.
3. **Azure SDKs:** application libraries installed in NuGet, npm, PyPI, Maven, or another project package manager.
4. **Infrastructure as code:** Bicep, ARM templates, or Terraform express desired resource configuration.
5. **Build and operations:** Azure Container Registry, App Service/Functions/Container Apps/AKS, Azure Monitor, and Cost Management support delivery and operations.

See the [Azure tools catalog](tools.md) for service choices, package examples, and read-only examples.

## Safety and cost checklist

- Confirm tenant and subscription before any operation.
- Apply least-privilege RBAC at the narrowest practical scope.
- Prefer managed identity or federated workload identity over stored secrets.
- Review region, public network exposure, backup, and retention.
- Configure budgets and alerts; review compute, storage, logs, and data egress costs.

## Official references

- [Install Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli)
- [Azure CLI authentication](https://learn.microsoft.com/cli/azure/authenticate-azure-cli)
- [Azure SDKs and tools](https://azure.microsoft.com/developer/tools/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/azure/well-architected/)
