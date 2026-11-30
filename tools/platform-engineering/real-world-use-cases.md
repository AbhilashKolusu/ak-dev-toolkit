# Real-World Use Cases

**Category:** [Platform engineering index](README.md)

1. **Self-service database provisioning** — Dev fills a form, gets a Postgres DB in 5 minutes
2. **One-click staging environments** — Spin up a full copy of prod for each PR
3. **Automated cost tagging** — All cloud resources auto-tagged with team/service/env
4. **Compliance guardrails** — Security policies enforced at platform level, not per-service
5. **Developer onboarding** — New hire can ship their first PR in <2 hours

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Dev["Developer request"]
    Portal["Portal or template"]
    Topic["Real-World Use Cases"]
    Pipeline["Automated delivery"]
    Platform["Supported platform path"]
    Dev -->|"starts"| Portal
    Portal -->|"selects"| Topic
    Topic -->|"generates"| Pipeline
    Pipeline -->|"delivers to"| Platform
```
