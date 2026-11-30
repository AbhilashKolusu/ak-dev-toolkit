# What is Platform Engineering?

**Category:** [Platform engineering index](README.md)

Platform Engineering is the practice of building self-service infrastructure and tooling that enables developers to ship faster without needing to become DevOps experts. The platform team acts as a product team whose customers are internal developers.

**Core principle:** Reduce cognitive load on developers. They shouldn't need to know Kubernetes internals, Terraform syntax, or CI/CD pipelines — just `git push`.

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Dev["Developer request"]
    Portal["Portal or template"]
    Topic["What is Platform Engineering"]
    Pipeline["Automated delivery"]
    Platform["Supported platform path"]
    Dev -->|"starts"| Portal
    Portal -->|"selects"| Topic
    Topic -->|"generates"| Pipeline
    Pipeline -->|"delivers to"| Platform
```
