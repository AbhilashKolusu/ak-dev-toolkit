# GitOps and Delivery Workflows

GitOps uses version-controlled desired state and a reconciler to keep a deployment aligned with reviewed changes. It is most useful when an organization needs repeatable, auditable delivery across multiple services or environments.

## What is in this folder

| Path | Purpose |
|---|---|
| [github-actions/ci-cd.yml](github-actions/ci-cd.yml) | Example CI workflow structure. Review triggers, permissions, and deployment scope before reuse. |
| [github-actions/ai-pr-review.yml](github-actions/ai-pr-review.yml) | Example AI-assisted pull request workflow. Keep its permissions narrow and require human review. |

This folder does not contain `argocd/`, `flux/`, or a promotion script. For GitOps controller guidance, see the [Argo CD guide](../devops/argocd/README.md), the [Kubernetes guide](../devops/kubernetes/README.md), and the [official Flux documentation](https://fluxcd.io/flux/).

## Delivery flow

```mermaid
flowchart LR
    Change[Reviewed source change] --> CI[Build · test · scan]
    CI --> Artifact[Versioned artifact]
    Artifact --> Config[Reviewed deployment configuration]
    Config --> Controller[GitOps reconciler]
    Controller --> Runtime[Target cluster or service]
    Runtime --> Observe[Health and deployment status]
```

CI builds and verifies an artifact; a deployment controller reconciles approved configuration. Keep those responsibilities distinct and use a manual or policy gate for production changes where required.

## Select tools by operating model

| Need | Common choices | When to consider |
|---|---|---|
| Source control and CI | GitHub Actions, GitLab CI, Jenkins | Choose the platform supported by the team and its identity model. |
| Kubernetes reconciliation | Argo CD, Flux | Use when Kubernetes is already part of the platform and declarative reconciliation is valuable. |
| Non-Kubernetes deployments | Cloud-native deployment service or a controlled CI release | Avoid operating a Kubernetes controller only to deploy a small service. |
| Artifact storage | GHCR, ECR, GCR/Artifact Registry, or another approved OCI registry | Select based on access controls, region, retention, and existing cloud policy. |

Install CLIs and controllers using their official OS-specific documentation. Keep application libraries in their project package manager; see [Package Management and Toolchains](../../docs/package-management-and-toolchains.md).

## Safety and operations

- Grant workflow and controller identities only the permissions they need.
- Pin reusable workflow actions and review third-party actions before use.
- Protect production environments with required reviews and tested rollback procedures.
- Treat prune, force-sync, and automatic self-healing as potentially destructive; review which resources they can change.
- Never store plaintext credentials in Git, workflow files, container images, or example commands.
- Monitor reconciliation status and define ownership for failed deployments.

## Sources

- [GitHub Actions documentation](https://docs.github.com/actions)
- [Argo CD documentation](https://argo-cd.readthedocs.io/)
- [Flux documentation](https://fluxcd.io/flux/)
- [Kubernetes documentation](https://kubernetes.io/docs/)
