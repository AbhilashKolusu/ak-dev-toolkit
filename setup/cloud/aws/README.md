# AWS Setup

AWS organizes access around accounts, regions, IAM policies, and services. This guide covers common developer workflows; it is not a full AWS service catalog.

<!-- architecture-diagram-checked: conceptual flow, short labels, unique ids -->
```mermaid
flowchart LR
    Dev["Developer workstation"] -->|"runs"| Cli["AWS CLI or SDK"]
    Cli -->|"signs in with"| Sso["IAM Identity Center"]
    Sso -->|"issues scoped session"| Role["Permission set and role"]
    Role -->|"calls"| Api["AWS APIs"]
    Api -->|"manages"| Workloads["Compute storage data and messaging"]
    Workloads -->|"records activity"| Audit["CloudTrail and CloudWatch"]
```

## What AWS is useful for

- Run services on EC2, ECS, EKS, Lambda, or App Runner.
- Store objects in S3, relational data in RDS/Aurora, or key-value data in DynamoDB.
- Connect services with SQS, SNS, and EventBridge.
- Build private networks with VPC, route traffic with load balancers, and serve content through CloudFront.
- Monitor workloads with CloudWatch, audit account activity with CloudTrail, and manage secrets with Secrets Manager or Systems Manager Parameter Store.

Choose a service by workload, team operations, security, availability, and cost. Managed services reduce some operational work but do not remove backup, access-control, or cost responsibilities.

## Install the AWS CLI

Use the [official AWS CLI v2 installation guide](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) for the current supported installer for your operating system.

| Platform | Common option |
|---|---|
| macOS | Homebrew: `brew install awscli` |
| Windows | WinGet or the AWS MSI installer, as documented by AWS |
| Linux | AWS-signed installer or supported package option from the AWS guide |
| Any supported host | AWS CloudShell for browser-based command-line work |

Verify installation with `aws --version`. Prefer the official installer and verify its publisher; avoid piping unreviewed download content directly into a shell.

## Authenticate for development

Use your organization's IAM Identity Center access or another approved federation setup. Avoid long-lived access keys for daily development.

```bash
aws configure sso --profile dev
aws sso login --profile dev
aws sts get-caller-identity --profile dev
aws configure list --profile dev
```

The final two commands help confirm the active identity and local profile configuration. Do not paste credentials, tokens, or unredacted account output into source control or shared chat.

## AWS account model

```text
Organization
└── Account
    ├── IAM identity and permission set
    ├── Region
    │   ├── VPC and network boundaries
    │   └── Regional services
    └── Global services
```

Accounts are security and billing boundaries; regions are geographic deployment locations. Confirm both before using a command that changes resources.

## Developer tool layers

1. **AWS Console and CloudShell:** browser UI and managed terminal for guided, account-scoped work.
2. **AWS CLI:** host-installed tool for scripting and repeatable administration.
3. **AWS SDKs:** application libraries installed in the project's package manager.
4. **Infrastructure as code:** CloudFormation, AWS CDK, or Terraform describes desired infrastructure for review and deployment.
5. **Delivery and operations:** ECR, ECS/EKS/Lambda, CloudWatch, CloudTrail, and cost tools support build, runtime, audit, and operations.

See the [AWS tools catalog](tools.md) for common services, package examples, and safe read-only command examples.

## Safety and cost checklist

- Select the intended profile and confirm `aws sts get-caller-identity` before work.
- Use least-privilege roles and short-lived federated credentials.
- Review region, account, resource identifiers, and change plans before deployment.
- Set budgets and alerts; check data transfer, storage, and idle compute costs.
- Keep secrets in an approved secrets service; never put them in CLI history, source files, images, or logs.

## Official references

- [AWS CLI installation](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html)
- [AWS CLI IAM Identity Center configuration](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso.html)
- [AWS SDKs and tools](https://aws.amazon.com/developer/tools/)
- [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html)
