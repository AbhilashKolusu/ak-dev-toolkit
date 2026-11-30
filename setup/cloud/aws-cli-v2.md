# AWS CLI v2

The AWS CLI is documented in the provider-specific guide. Use the current AWS CLI v2 installation and IAM Identity Center authentication instructions there.

- [AWS setup and account model](aws/README.md)
- [AWS tools and service catalog](aws/tools.md)
- [Official installation guide](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html)
- [Official IAM Identity Center guide](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso.html)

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
