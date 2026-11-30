# Azure CLI

**Category:** [Cloud setup index](README.md)

## Install & Configure

```bash
## macOS
brew install azure-cli

## Linux
curl -sL https://aka.ms/InstallAzureCLIDeb | sudo bash

az --version

## Login
az login
az login --use-device-code          # for headless envs

## Set subscription
az account list --output table
az account set --subscription "My Subscription"
az account show
```

## Core commands

```bash
## Resource groups
az group list --output table
az group create --name mygroup --location eastus
az group delete --name mygroup

## Virtual Machines
az vm list --output table
az vm start --resource-group mygroup --name myvm
az vm stop --resource-group mygroup --name myvm
az vm ssh --resource-group mygroup --name myvm

## Azure Container Registry (ACR)
az acr list --output table
az acr login --name myregistry
docker tag myapp myregistry.azurecr.io/myapp:latest
docker push myregistry.azurecr.io/myapp:latest

## Azure Kubernetes Service (AKS)
az aks list --output table
az aks get-credentials --resource-group mygroup --name myaks
kubectl get nodes

## App Service
az webapp list --output table
az webapp deploy --resource-group mygroup --name myapp --src-path ./dist.zip

## Azure Functions
az functionapp list --output table

## Storage
az storage account list --output table
az storage blob upload --account-name mystorage --container mycontainer --file ./file.txt --name file.txt

## Key Vault (secrets)
az keyvault list --output table
az keyvault secret set --vault-name mykeyvault --name MySecret --value "myvalue"
az keyvault secret show --vault-name mykeyvault --name MySecret --query value -o tsv

## Logs
az monitor activity-log list --output table
```

---
