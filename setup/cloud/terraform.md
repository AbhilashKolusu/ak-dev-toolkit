# Terraform and Infrastructure as Code

Terraform describes infrastructure through configuration, provider plugins, state, and plans. Review plans before changes; state files and provider credentials are sensitive operational assets.

<!-- architecture-diagram-checked: conceptual flow, short labels, unique ids -->
```mermaid
flowchart LR
    Code["Versioned IaC configuration"] -->|"selects"| Provider["Pinned provider plugins"]
    Provider -->|"reads desired state"| Config["Variables and modules"]
    Config -->|"compares with"| State["Protected state"]
    State -->|"produces"| Plan["Reviewable plan"]
    Plan -->|"requires approval before"| Apply["Controlled deployment"]
    Apply -->|"updates"| Cloud["AWS Azure or Google Cloud"]
```

## What Terraform is for

- Describe cloud resources and relationships in version-controlled configuration.
- Reuse modules and provider plugins across teams and environments.
- Preview proposed changes and review them in code review or CI.
- Keep deployed infrastructure aligned with declared configuration.

Terraform is not a cloud provider CLI or a replacement for cloud IAM. Provider credentials authorize API calls; Terraform state records resource mappings and may contain sensitive values.

## Install and initialize

Install Terraform using the [official installation guide](https://developer.hashicorp.com/terraform/install). Keep the selected version aligned with the repository's `required_version` and CI toolchain. Pin provider versions in the configuration and review provider upgrades.

Typical local quality checks:

```bash
terraform version
terraform fmt -check -recursive
terraform init -backend=false
terraform validate
```

For a configured backend, follow the repository's documented initialization process instead of changing backend settings casually. `terraform plan` can contact providers and read account data; run it only with approved credentials and expected workspace/backend.

## Project layout

```text
infra/
├── versions.tf
├── providers.tf
├── main.tf
├── variables.tf
├── outputs.tf
└── modules/
```

Use the structure your team already supports. `terraform.tfvars`, state files, backend configuration, and generated plans can contain sensitive data; do not commit them unless they are specifically designed to be safe and reviewed.

## Provider and state responsibilities

| Component | Purpose | Safe practice |
|---|---|---|
| Provider plugin | Translates configuration into provider API operations | Pin versions and review changelogs. |
| Backend | Stores shared state and may coordinate locking | Use an approved encrypted backend with access control and recovery. |
| Module | Packages reusable infrastructure patterns | Pin external modules and inspect their source and version. |
| Plan | Shows expected changes based on current state | Review identity, scope, cost, replacement, and deletion effects. |
| Apply | Performs infrastructure changes | Require explicit approval and an appropriate deployment identity. |

Use separate state and permissions for distinct environments. Avoid using broad administrator credentials for day-to-day planning.

## Multi-cloud provider links

- [AWS](aws/README.md)
- [Azure](azure/README.md)
- [Google Cloud](gcp/README.md)
- [Terraform language and CLI documentation](https://developer.hashicorp.com/terraform/docs)
- [OpenTofu](https://opentofu.org/docs/) is a separate open-source project; check compatibility before switching.
