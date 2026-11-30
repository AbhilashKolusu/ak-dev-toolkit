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
