# Further Reading

**Category:** [Platform engineering index](README.md)

- [Team Topologies](https://teamtopologies.com/) — Platform teams as enabling teams
- [Humanitec Platform Maturity Model](https://humanitec.com/platform-maturity-model)
- [CNCF Platform Engineering Whitepaper](https://tag-app-delivery.cncf.io/whitepapers/platforms/)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Dev["Developer request"]
    Portal["Portal or template"]
    Topic["Further Reading"]
    Pipeline["Automated delivery"]
    Platform["Supported platform path"]
    Dev -->|"starts"| Portal
    Portal -->|"selects"| Topic
    Topic -->|"generates"| Pipeline
    Pipeline -->|"delivers to"| Platform
```
