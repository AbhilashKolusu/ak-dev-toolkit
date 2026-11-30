# Cybersecurity Learning and Defensive Resources

This area contains experimental scripts and configurations alongside defensive learning references. The code has not been audited as a complete toolkit; do not assume it is safe for production or run it without reviewing its behavior.

> **Scope:** Only use security tools on systems you own or have explicit written authorization to assess. Keep learning exercises isolated and disposable. Do not use real credentials, personal data, or third-party targets.

## Start safely

1. Begin with the [Security and Compliance](../security/README.md) and [DevSecOps](../tools/devsecops/README.md) guides for application and pipeline defense.
2. Use the [networking reference](../networking/README.md) for platform concepts and local diagnostics.
3. Read the [script inventory](scripts/README.md) and [tooling notes](tools/README.md) before inspecting repository utilities.
4. Review the exact source, dependencies, permissions, and network effects before any authorized lab use. Do not bulk-install or run the scripts.

## Repository map

```mermaid
flowchart TD
    Cyber[Cybersecurity learning resources]
    Cyber --> Scripts[Experimental script inventory]
    Cyber --> Tooling[Tooling and configuration notes]
    Cyber --> Def[Defensive security guidance]
    Cyber --> Net[Networking concepts]
    Def --> App[Application and dependency security]
    Def --> Pipeline[CI/CD and secret handling]
```

| Area | Purpose | Boundary |
|---|---|---|
| [Scripts](scripts/README.md) | High-level inventory of script categories | Inventory only; it is not a runbook or safety review of each script. |
| [Tools](tools/README.md) | Notes on installer and configuration files | No general installer workflow; use official vendor documentation for an approved use case. |
| [Security](../security/README.md) | Defensive application, dependency, and secret-management practices | Prefer these guides for routine development work. |
| [Networking](../networking/README.md) | Platform-aware concepts and local troubleshooting references | Keep diagnostics and packet inspection within authorized scope. |

Scripts and third-party configurations may change system settings, inspect sensitive data, or contact external services. This repository does not replace a security assessment, incident-response plan, or vendor documentation.
