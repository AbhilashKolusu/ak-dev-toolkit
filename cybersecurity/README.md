# Cybersecurity Learning and Defensive Resources

This area contains documentation and configuration examples for cybersecurity learning and defensive work. Repository-provided shell utilities and bulk installers have been removed; the Markdown pages are references, not executable replacements.

> **Scope:** Only use security tools on systems you own or have explicit written authorization to assess. Keep learning exercises isolated and disposable. Do not use real credentials, personal data, or third-party targets.

## Start safely

1. Begin with the [Security and Compliance](../security/README.md) and [DevSecOps](../tools/devsecops/README.md) guides for application and pipeline defense.
2. Use the [networking reference](../networking/README.md) for platform concepts and local diagnostics.
3. Browse the [documentation-only security guides](guides/README.md) and [tooling notes](tools/README.md).
4. For an approved product, review its current vendor documentation, supported platforms, data handling, and license before setup.

## Repository map

```mermaid
flowchart TD
    Cyber[Cybersecurity learning resources]
    Cyber --> Guides[Documentation-only security guides]
    Cyber --> Tooling[Tooling and configuration notes]
    Cyber --> Setup[Product-by-product setup references]
    Cyber --> Def[Defensive security guidance]
    Cyber --> Net[Networking concepts]
    Def --> App[Application and dependency security]
    Def --> Pipeline[CI/CD and secret handling]
```

| Area | Purpose | Boundary |
|---|---|---|
| [Guides](guides/README.md) | Documentation for former utility categories | No executables or operational scanning instructions. |
| [Setup](setup/README.md) | Product-by-product defensive setup considerations | No bulk installer; follow official vendor instructions. |
| [Tools](tools/README.md) | Notes on configuration examples and tool selection | Review scope, source, permissions, and data handling. |
| [Security](../security/README.md) | Defensive application, dependency, and secret-management practices | Prefer these guides for routine development work. |
| [Networking](../networking/README.md) | Platform-aware concepts and local troubleshooting references | Keep diagnostics and packet inspection within authorized scope. |

Third-party tools and configurations may change system settings, inspect sensitive data, or contact external services. This repository does not replace a security assessment, incident-response plan, or vendor documentation.
