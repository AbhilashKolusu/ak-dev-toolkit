# Platform Engineering

> Build Internal Developer Platforms (IDPs) that give developers supported, discoverable routes from source to production.

## Individual guides

| Guide | Contents |
|---|---|
| [What is Platform Engineering?](what-is-platform-engineering.md) | Mission, boundaries, and when an internal platform is worth building. |
| [Key Concepts](key-concepts.md) | Self-service, paved paths, platform products, and developer experience. |
| [Modules](modules.md) | Common platform capabilities and the tools that provide them. |
| [Quick Start: Backstage](backstage.md) | Open-source service catalog and developer portal concepts. |
| [Quick Start: Port (Modern IDP)](port.md) | Managed developer portal and service catalog workflows. |
| [Service Scorecards](service-scorecards.md) | Track service ownership and operational readiness with actionable criteria. |
| [Golden Path: New Microservice](golden-path-new-microservice.md) | Template a service with repeatable build, security, and deployment defaults. |
| [Platform Metrics (DORA Metrics)](platform-metrics-dora-metrics.md) | Measure delivery and reliability outcomes with context. |
| [Real-World Use Cases](real-world-use-cases.md) | Identify platform opportunities in recurring team workflows. |
| [Further Reading](further-reading.md) | External references and additional platform-engineering resources. |
| [Golden Paths](golden-paths/README.md) | Connect templates, package manifests, CI, deployment, and feedback. |

These platforms are most useful in organizations where many teams repeat the same delivery and compliance work. Start with a measured developer pain point; do not build a portal without a maintained platform product behind it.

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Dev["Developer request"]
    Portal["Portal or template"]
    Topic["Platform Engineering"]
    Pipeline["Automated delivery"]
    Platform["Supported platform path"]
    Dev -->|"starts"| Portal
    Portal -->|"selects"| Topic
    Topic -->|"generates"| Pipeline
    Pipeline -->|"delivers to"| Platform
```
