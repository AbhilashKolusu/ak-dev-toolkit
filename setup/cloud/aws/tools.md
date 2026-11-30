# AWS Developer Tools and Services

Use this as a map from common development tasks to AWS tools. Service names are examples, not a required stack. Prefer read-only inspection until your account, scope, and change plan are confirmed.

<!-- architecture-diagram-checked: conceptual flow, short labels, unique ids -->
```mermaid
flowchart LR
    Code["Application source"] -->|"uses"| Sdk["AWS SDK in project"]
    Sdk -->|"obtains credentials from"| Identity["Federated identity"]
    Sdk -->|"calls"| Service["AWS service APIs"]
    Cli["AWS CLI"] -->|"supports local operations"| Service
    IaC["CDK CloudFormation or Terraform"] -->|"describes changes"| Service
    Service -->|"sends telemetry"| Ops["CloudWatch CloudTrail and cost tools"]
```

## Access, command line, and software libraries

| Tool | What it does | Typical use | Setup and example |
|---|---|---|---|
| AWS Console | Browser interface to AWS services | Learn service concepts or inspect scoped resources | Sign in through your organization's access portal; confirm account and role. |
| AWS CloudShell | Managed shell with AWS CLI access | Short interactive tasks without installing a local CLI | Open from the Console; review the active account and region. |
| AWS CLI v2 | Terminal interface to AWS APIs | Repeatable inspection and administration | Install from the [official guide](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html); `aws sts get-caller-identity --profile dev` checks identity. |
| IAM Identity Center | Federated human access and temporary sessions | Local developer sign-in without long-lived access keys | Configure an SSO profile with `aws configure sso`; sign in with `aws sso login --profile dev`. |
| AWS SDKs | Libraries for supported programming languages | Call AWS services from application code | Install SDK dependencies in the project; for example, Python `uv add boto3`, JavaScript `npm install @aws-sdk/client-s3`. |
| AWS CDK | Define infrastructure with supported programming languages | Reuse typed constructs and synthesize CloudFormation | Install the CDK using its official docs; review synthesized templates before deployment. |
| CloudFormation | AWS-native declarative infrastructure | Manage AWS resources from templates and change sets | Use a reviewed template and change set; avoid direct unreviewed production changes. |
| Terraform AWS provider | Provider plugin for Terraform | Reuse Terraform workflow across providers | Pin provider constraints in the IaC project; run format, validate, and plan before approval. |

## Compute and containers

| Service | Use case | Safe first look |
|---|---|---|
| EC2 | Virtual machines with OS-level control | Inspect approved instances with `aws ec2 describe-instances --profile dev --region REGION`. |
| ECS | Managed orchestration for containers | Review clusters and services with `aws ecs list-clusters --profile dev`. |
| EKS | Managed Kubernetes control plane | Review clusters with `aws eks list-clusters --profile dev --region REGION`. |
| Lambda | Event-driven functions | List functions with `aws lambda list-functions --profile dev --region REGION`. |
| App Runner | Managed deployment for web applications and APIs | Compare supported source and image deployment paths in the AWS docs. |
| ECR | Container image registry | Use scoped repository permissions and image scanning; do not publish secrets in image layers. |

Choose based on runtime, scaling model, networking, team operations, and expected idle cost. Managed orchestration is not automatically simpler for a small service.

## Storage, databases, and data movement

| Service | Use case | Setup considerations |
|---|---|---|
| S3 | Object storage, backups, static assets, data lakes | Set private access, encryption, lifecycle, versioning, and retention intentionally. |
| EBS / EFS | Block volumes and shared file storage | Match durability and access patterns to the workload. |
| RDS / Aurora | Managed relational databases | Plan backups, network access, maintenance, encryption, and connection limits. |
| DynamoDB | Managed key-value and document workloads | Design partition keys and capacity for the access pattern. |
| Athena / Glue | Query and catalog data in object storage | Govern data access and understand scan-based costs. |

Read-only example for a bucket inventory you are authorized to inspect: `aws s3 ls --profile dev`. Never assume a bucket is public or use object listing to enumerate third-party data.

## Networking, integration, and identity

| Tool or service | Purpose |
|---|---|
| VPC, subnets, route tables, security groups | Isolate workloads and control permitted network paths. |
| Route 53, Elastic Load Balancing, CloudFront | DNS, traffic distribution, and content delivery. |
| SQS, SNS, EventBridge | Queues, notifications, and event routing. |
| IAM roles and policies | Grant scoped permissions to users and workloads. |
| Secrets Manager / Systems Manager Parameter Store | Store and retrieve application configuration and secrets under access policy. |

Prefer private connectivity and workload roles where possible. Do not put secret values in command examples or shell history.

## Build, observe, secure, and control cost

| Tool | Role |
|---|---|
| CodeBuild, CodeDeploy, CodePipeline | AWS-native build and delivery building blocks; GitHub Actions is another common integration point. |
| CloudWatch | Logs, metrics, alarms, and operational dashboards. |
| CloudTrail | Account API activity and audit history. |
| X-Ray | Distributed tracing for supported application paths. |
| AWS Config / Security Hub / GuardDuty | Configuration posture and security findings; configure for your organization's requirements. |
| Cost Explorer / AWS Budgets | Review spend and set cost alerts. |

Use a small prototype, a budget alert, and least-privilege access before adopting a service broadly.

## Related setup

- [AWS setup and account model](README.md)
- [Terraform and infrastructure as code](../terraform.md)
- [Package Management and Toolchains](../../../docs/package-management-and-toolchains.md)
- [Official AWS developer tools](https://aws.amazon.com/developer/tools/)
