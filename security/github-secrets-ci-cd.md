# GitHub Secrets for CI/CD

GitHub Actions secrets provide credentials to workflows without storing values in source control. Use short-lived, narrowly scoped credentials where supported and protect production environments with required reviews.

## Setup

1. In repository or organization settings, add a secret under **Secrets and variables → Actions**. Use an environment secret for environment-specific deployment credentials.
2. Restrict which branches and reviewers can access protected environments.
3. Give workflows only the GitHub token permissions they need.
4. Reference the secret at runtime; never echo it, place it in a committed file, or expose it as an artifact.
5. Rotate credentials if they may have been exposed.

Minimal workflow fragment:

```yaml
permissions:
  contents: read

jobs:
  build:
    runs-on: ubuntu-latest
    env:
      SERVICE_TOKEN: ${{ secrets.SERVICE_TOKEN }}
    # Add only reviewed steps that need this value.
```

Pin third-party actions to reviewed immutable references when practical, and inspect what they can read or transmit. Avoid making a secret available to pull requests from forks or untrusted workflows.

## When to use another approach

For cloud deployments, prefer workload identity/OIDC over a long-lived cloud key when the provider and workflow support it. Use a dedicated secret manager for shared runtime secrets rather than copying production values into repository settings.

See [GitHub's Actions security guidance](https://docs.github.com/actions/security-guides), [local environment files](env-files-never-commit.md), and the [package/toolchain guide](../docs/package-management-and-toolchains.md).

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Dev["Developer and source"]
    Topic["GitHub Secrets for CI/CD"]
    Controls["Security controls"]
    Ci["CI review"]
    Release["Approved release"]
    Dev -->|"adopts"| Topic
    Topic -->|"configures"| Controls
    Controls -->|"runs in"| Ci
    Ci -->|"gates"| Release
```
