# Local Environment Files: Keep Secrets Out of Git

Environment files are convenient for local development, but they can contain credentials. Treat them as local secret stores only when the project and organization's policy permits it; use an approved secret manager for shared or production workloads.

## Safe pattern

1. Add private environment files to `.gitignore`.
2. Commit an `.env.example` containing variable names and harmless placeholders only.
3. Document how developers obtain values from the approved secret store.
4. Load values at runtime; do not print them, commit them, or bake them into a container image.
5. If a credential was exposed, revoke/rotate it and investigate usage. Removing a line from the latest commit is not sufficient.

Example ignore rules:

```gitignore
.env
.env.*
!.env.example
```

Inspect existing ignore rules before adding patterns. Some frameworks use specific non-secret `.env` files; the example file should never contain a working credential.

## Platform notes

Use the platform or team's approved local secret storage on macOS, Windows, and Linux. Shell environment variables are inherited by child processes and may be exposed through logs, crash reports, or process inspection; do not export long-lived credentials globally.

For CI/CD, use protected repository/environment secrets or a cloud secret manager. See [GitHub Secrets](github-secrets-ci-cd.md), [Vault](hashicorp-vault-production-secrets.md), and the [setup index](../setup/README.md).

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Dev["Developer and source"]
    Topic["Local Environment Files: Keep Secrets Out "]
    Controls["Security controls"]
    Ci["CI review"]
    Release["Approved release"]
    Dev -->|"adopts"| Topic
    Topic -->|"configures"| Controls
    Controls -->|"runs in"| Ci
    Ci -->|"gates"| Release
```
