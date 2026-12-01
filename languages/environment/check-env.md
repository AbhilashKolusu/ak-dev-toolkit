# Development Environment Check

**Status:** Documentation only. The former `check-env.sh` helper has been removed; this page does not install or inspect software automatically.

## What it covered

The former helper checked a broad set of command-line tools, language runtimes, package managers, containers, cloud CLIs, and infrastructure tools. That list was not a project requirement or compatibility guarantee.

It also printed the first eight characters of several API-key environment variables. Do not share old output containing those previews. If a key preview was exposed publicly, follow the provider's rotation procedure.

## Safer manual checks

Check only tools the current project needs. For example:

```sh
command -v git
git --version
command -v python3
python3 --version
```

Use the project's manifest and lockfile as the source of truth for required runtimes and packages. See [Package Management and Toolchains](../../docs/package-management-and-toolchains.md) and the [Setup index](../../setup/README.md).

## Compatibility and privacy

These checks report what the current shell can find; they do not prove that a version is supported or that the project works. Never print secret values or prefixes as a diagnostic. When debugging credentials, report only whether a required variable is present.

## Check flow

```mermaid
flowchart LR
    Project["Project manifest"]
    Required["Required tool list"]
    Local["Local version checks"]
    Test["Project tests"]
    Project --> Required --> Local --> Test
```
