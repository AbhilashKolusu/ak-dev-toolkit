# HashiCorp Vault (production secrets)

**Category:** [Security index](README.md)

```bash
## Install
brew tap hashicorp/tap && brew install hashicorp/tap/vault

## Start dev server
vault server -dev

## Set env
export VAULT_ADDR='http://127.0.0.1:8200'
export VAULT_TOKEN='root'

## Store a secret
vault kv put secret/myapp API_KEY=xxx DB_PASSWORD=yyy

## Retrieve
vault kv get secret/myapp
vault kv get -field=API_KEY secret/myapp
```

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Dev["Developer and source"]
    Topic["HashiCorp Vault production secrets"]
    Controls["Security controls"]
    Ci["CI review"]
    Release["Approved release"]
    Dev -->|"adopts"| Topic
    Topic -->|"configures"| Controls
    Controls -->|"runs in"| Ci
    Ci -->|"gates"| Release
```
