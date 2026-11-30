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
