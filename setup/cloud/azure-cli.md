# Azure CLI

The Azure CLI is documented in the provider-specific guide. Use Microsoft's current installation instructions and verify the active tenant and subscription before working.

- [Azure setup and resource model](azure/README.md)
- [Azure tools and service catalog](azure/tools.md)
- [Official installation guide](https://learn.microsoft.com/cli/azure/install-azure-cli)
- [Official authentication guide](https://learn.microsoft.com/cli/azure/authenticate-azure-cli)

This page remains as a compatibility link for older references.

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Dev["Developer workstation"]
    Cli["Provider CLI or SDK"]
    Identity["Approved identity"]
    Api["Cloud service API"]
    Ops["Logs and cost controls"]
    Dev -->|"runs"| Cli
    Cli -->|"authenticates with"| Identity
    Identity -->|"authorizes"| Api
    Api -->|"feeds"| Ops
```
