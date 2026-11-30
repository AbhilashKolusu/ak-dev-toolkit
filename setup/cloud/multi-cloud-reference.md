# Multi-Cloud Reference

Most teams should choose a primary cloud based on workload, skills, existing contracts, data location, and operating model. Using multiple providers adds identity, networking, billing, and reliability complexity.

<!-- architecture-diagram-checked: conceptual flow, short labels, unique ids -->
```mermaid
flowchart LR
    App["Application"] -->|"uses project dependencies"| Sdk["Provider SDK"]
    Sdk -->|"authenticates with"| Identity["Workload identity"]
    Identity -->|"authorizes"| Cloud["Selected cloud provider"]
    Cloud -->|"runs"| Compute["Compute and containers"]
    Compute -->|"uses"| Data["Storage databases and messaging"]
    Compute -->|"emits telemetry"| Ops["Logs metrics traces and cost"]
```

## Common service equivalents

Names in one row are broadly comparable, not feature-identical. Check limits, security models, regions, compliance, SLAs, pricing, and migration requirements in the official documentation.

| Capability | AWS | Google Cloud | Azure |
|---|---|---|---|
| Command line | AWS CLI | Google Cloud CLI (`gcloud`) | Azure CLI (`az`) and Azure PowerShell |
| Browser shell | AWS CloudShell | Cloud Shell | Azure Cloud Shell |
| Object storage | Amazon S3 | Cloud Storage | Azure Blob Storage |
| Virtual machines | Amazon EC2 | Compute Engine | Azure Virtual Machines |
| Managed containers | ECS, EKS, App Runner | Cloud Run, GKE | Container Apps, AKS, App Service |
| Functions | AWS Lambda | Cloud Functions | Azure Functions |
| Relational database | RDS / Aurora | Cloud SQL / Spanner | Azure SQL / Azure Database for PostgreSQL |
| NoSQL data | DynamoDB | Firestore | Cosmos DB |
| Messaging | SQS, SNS, EventBridge | Pub/Sub | Service Bus, Event Grid, Event Hubs |
| Container registry | ECR | Artifact Registry | Azure Container Registry |
| Secrets | Secrets Manager, Parameter Store | Secret Manager | Key Vault |
| Observability | CloudWatch, CloudTrail, X-Ray | Cloud Logging, Monitoring, Trace | Azure Monitor, Activity Log, Application Insights |
| Infrastructure as code | CloudFormation, CDK, Terraform | Terraform, Config Connector | Bicep, ARM, Terraform |
| Cost controls | Cost Explorer, Budgets | Cloud Billing reports, budgets | Cost Management + Billing |

## Cross-cloud tool boundaries

- A provider CLI is a host tool; install and update it using the provider's current instructions.
- An SDK is a project dependency; install it with the application's package manager and commit the lockfile.
- An IaC provider/plugin belongs to the infrastructure project and should be pinned and reviewed.
- Provider identity is not interchangeable. Use each cloud's federation and workload identity mechanisms.
- Container images may be portable; identity, managed services, network policy, and observability are provider-specific.

## Provider setup

- [AWS](aws/README.md) · [AWS tools](aws/tools.md)
- [Google Cloud](gcp/README.md) · [Google Cloud tools](gcp/tools.md)
- [Azure](azure/README.md) · [Azure tools](azure/tools.md)
- [Terraform and infrastructure as code](terraform.md)
