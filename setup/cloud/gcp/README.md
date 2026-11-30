# Google Cloud Setup

Google Cloud uses organizations, folders, projects, IAM policies, and regions/zones to organize access and resources. A project is the common boundary for API enablement, resource grouping, and billing association.

<!-- architecture-diagram-checked: conceptual flow, short labels, unique ids -->
```mermaid
flowchart LR
    Dev["Developer workstation"] -->|"runs"| Cli["gcloud or client library"]
    Cli -->|"authenticates as"| Principal["Google identity"]
    Principal -->|"is granted roles in"| Project["Cloud project"]
    Project -->|"enables access to"| Api["Google Cloud APIs"]
    Api -->|"manages"| Workloads["Compute data and messaging"]
    Workloads -->|"emits telemetry"| Observe["Cloud Logging and Monitoring"]
```

## What Google Cloud is useful for

- Run containers on Cloud Run, Kubernetes workloads on GKE, or virtual machines on Compute Engine.
- Store objects in Cloud Storage and structured data in Cloud SQL, Spanner, Firestore, or BigQuery.
- Connect systems with Pub/Sub and route traffic through VPC networking and load balancing.
- Build and deploy with Cloud Build, Cloud Deploy, and Artifact Registry.
- Observe workloads with Cloud Logging, Cloud Monitoring, Trace, and Error Reporting.

Select products by data, latency, operational, compliance, and cost requirements. Enable only the APIs and identities required for the project.

## Install Google Cloud CLI

Follow the [official Google Cloud CLI installation guide](https://cloud.google.com/sdk/docs/install) for your operating system. The vendor documents macOS, Windows, Linux packages, and archive-based options. Prefer the vendor's current macOS installer; verify any third-party package source before using it.

Check installation with `gcloud --version`. The CLI includes `gcloud`; some workflows also use `bq`, `gsutil`, or `kubectl`. Install optional components only when a project needs them.

## Initialize and authenticate

For an interactive local developer session, the CLI initialization flow can sign in and choose a configuration. Confirm the active account and project before using a service.

```bash
gcloud init
gcloud auth list
gcloud config list
gcloud projects list
```

Application Default Credentials (ADC) are used by many client libraries. Use the vendor's [ADC guidance](https://cloud.google.com/docs/authentication/application-default-credentials) for local development. For workloads, prefer attached service accounts or Workload Identity Federation; avoid distributing service-account key files.

## Google Cloud resource model

```text
Organization
└── Folder
    └── Project
        ├── IAM and enabled APIs
        ├── Region
        │   └── Regional services
        └── Global services
```

Billing accounts can be associated with projects. A project may span regions, so set the intended project and region explicitly for each task.

## Developer tool layers

1. **Google Cloud Console and Cloud Shell:** browser UI and managed terminal for guided work.
2. **Google Cloud CLI:** `gcloud` manages configuration, identity, and service APIs.
3. **Client libraries:** project dependencies installed with the language package manager.
4. **Infrastructure as code:** Terraform, Google Cloud deployment tooling, or Config Connector for supported workflows.
5. **Build and operations:** Cloud Build, Artifact Registry, Cloud Deploy, Logging, Monitoring, and Billing tools.

See the [Google Cloud tools catalog](tools.md) for common services, SDK package examples, and safe read-only examples.

## Safety and cost checklist

- Confirm `gcloud auth list`, active configuration, and project before operations.
- Grant roles at the narrowest useful scope; separate human and workload identities.
- Review enabled APIs, data location, network exposure, and resource lifecycle.
- Set budgets and alerts; monitor BigQuery scans, egress, storage, and idle compute.
- Do not commit credentials, service-account keys, or sensitive command output.

## Official references

- [Install Google Cloud CLI](https://cloud.google.com/sdk/docs/install)
- [Authenticate to Google Cloud CLI](https://cloud.google.com/sdk/docs/authenticate)
- [Application Default Credentials](https://cloud.google.com/docs/authentication/application-default-credentials)
- [Google Cloud architecture framework](https://cloud.google.com/architecture/framework)
