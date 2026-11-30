# Cloud CLI Tools — AWS, GCP, Azure, Terraform

Setup and command reference for major cloud CLIs. Cloud credentials and commands can affect billable resources; use least privilege and verify the selected account, region, and environment before running changes.

---

## Individual guides

| Guide | Contents |
|---|---|
| [AWS CLI v2](aws-cli-v2.md) | Authenticate to AWS and inspect/manage services through approved permissions. |
| [Google Cloud SDK (gcloud)](google-cloud-sdk-gcloud.md) | Use Google Cloud command-line tools and configuration profiles. |
| [Azure CLI](azure-cli.md) | Manage Azure resources and subscriptions with scoped authentication. |
| [Terraform](terraform.md) | Plan and review declarative infrastructure changes. |
| [Multi-Cloud Reference](multi-cloud-reference.md) | Compare provider CLIs and avoid unnecessary duplication. |

Cloud CLIs are host tools; provider SDKs are project dependencies; Terraform providers are infrastructure-plugin dependencies. Keep those layers and their credentials separate. See [Package Management and Toolchains](../../docs/package-management-and-toolchains.md).
