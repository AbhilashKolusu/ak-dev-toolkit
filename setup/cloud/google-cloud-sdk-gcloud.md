# Google Cloud CLI

The `gcloud` CLI is documented in the provider-specific guide. Use the official installer for your operating system and follow the current authentication guidance.

- [Google Cloud setup and project model](gcp/README.md)
- [Google Cloud tools and service catalog](gcp/tools.md)
- [Official installation guide](https://cloud.google.com/sdk/docs/install)
- [Official authentication guide](https://cloud.google.com/sdk/docs/authenticate)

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
