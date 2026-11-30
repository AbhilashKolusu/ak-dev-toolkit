# Quick Start: Backstage

**Category:** [Platform engineering index](README.md)

```bash
## Install Backstage
npx @backstage/create-app@latest --name my-platform

cd my-platform
yarn dev  # Opens at http://localhost:3000

## Add GitHub integration
## Edit app-config.yaml:
integrations:
  github:
    - host: github.com
      token: ${GITHUB_TOKEN}

## Register a service component
## Create catalog-info.yaml in any repo (see backstage/catalog-info.yaml)
```

## Backstage Key Features

```bash
## Software Catalog — Discover all services/APIs/libraries
## TechDocs — Auto-generate docs from markdown
## Templates — Scaffold new services with one click
## Search — Find anything across the org

## Install TechDocs
yarn add --cwd packages/backend @backstage/plugin-techdocs-backend

## Add Kubernetes plugin for live service status
yarn add @backstage/plugin-kubernetes
yarn add --cwd packages/backend @backstage/plugin-kubernetes-backend
```
