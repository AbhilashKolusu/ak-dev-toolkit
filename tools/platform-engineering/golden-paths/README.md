# Golden Paths

A golden path is a supported, opinionated route from a developer's first commit to a maintainable service. It should reduce repeated decisions while keeping the underlying choices visible and overridable when requirements differ.

## Where it helps

- Bootstrapping services with approved defaults for build, tests, security, telemetry, and deployment.
- Providing self-service templates through an internal developer portal.
- Keeping package, runtime, and infrastructure configuration consistent across teams.
- Measuring developer friction and platform adoption without turning metrics into quotas.

## Typical building blocks

| Concern | Common building blocks |
|---|---|
| Template and service catalog | Backstage, Port, repository templates |
| Project dependencies | Language package manager plus committed manifest/lockfile |
| Build and delivery | CI workflows, immutable artifacts, GitOps where appropriate |
| Runtime and infrastructure | Containers, Kubernetes or managed platforms, infrastructure as code |
| Quality and safety | Tests, dependency scanning, secrets handling, policy checks |
| Feedback | Service ownership, scorecards, developer feedback, reliability measures |

```mermaid
flowchart LR
    Portal[Service catalog / template] --> Repo[Project repository]
    Repo --> Packages[Runtime + package lockfiles]
    Repo --> CI[Build · test · security checks]
    CI --> Artifact[Versioned artifact]
    Artifact --> Deploy[Approved deployment path]
    Deploy --> Observe[Telemetry + service ownership]
    Observe --> Feedback[Developer and reliability feedback]
    Feedback --> Portal
```

This folder also contains a [service template](service-template/). The broader platform concepts and Backstage/Port guides are in the [Platform Engineering index](../README.md).
