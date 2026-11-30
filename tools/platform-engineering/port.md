# Quick Start: Port (Modern IDP)

**Category:** [Platform engineering index](README.md)

```bash
## Port is SaaS-based, no infrastructure needed
## Sign up at app.getport.io

## Install Port CLI
npm install -g @port-labs/port-cli

## Sync your catalog
port entities upsert --blueprint Service --identifier my-service \
  --property name="My Service" \
  --property language="Python" \
  --property tier="Tier 1"

## Create a self-service action
port actions create --config configs/port_deploy_action.yaml
```

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Dev["Developer request"]
    Portal["Portal or template"]
    Topic["Quick Start: Port Modern IDP"]
    Pipeline["Automated delivery"]
    Platform["Supported platform path"]
    Dev -->|"starts"| Portal
    Portal -->|"selects"| Topic
    Topic -->|"generates"| Pipeline
    Pipeline -->|"delivers to"| Platform
```
