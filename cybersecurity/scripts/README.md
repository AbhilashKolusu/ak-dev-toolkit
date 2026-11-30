# Security Script Categories

This is an inventory of code folders, not an instruction to run their contents. Scripts are experimental and may inspect systems, change configuration, or contact external services. Review source, dependencies, permissions, and scope before any use.

| Folder | High-level topic | Documentation boundary |
|---|---|---|
| `defensive/` | Local hardening and monitoring | Prefer authorized host administration and documented change/rollback plans. |
| `forensics/` | Evidence and log analysis | Work from authorized copies and preserve evidence integrity. |
| `ctf/` | Challenge-oriented learning | Use only challenge-provided data in an isolated lab. |
| `network/` | Network-related scripts | No third-party scanning or traffic collection; use approved lab data only. |
| `recon/`, `web/` | Discovery and web testing | Dual-use categories; this index does not provide operational instructions. |
| `password/` | Password-related utilities | Do not use real or leaked credentials; use synthetic test data only. |
| `post-exploit/` | High-risk assessment scripts | Not intended for general use; do not run outside an explicitly authorized, isolated lab. |

For safe defensive learning, start with [Security and Compliance](../../security/README.md), [DevSecOps](../../tools/devsecops/README.md), and the [networking reference](../../networking/README.md). Do not bulk-install or run all scripts.

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Scope["Authorized isolated scope"]
    Topic["Security Script Categories"]
    Data["Synthetic or approved data"]
    Review["Defensive review"]
    Cleanup["Evidence handling and cleanup"]
    Scope -->|"limits"| Topic
    Topic -->|"uses"| Data
    Data -->|"supports"| Review
    Review -->|"ends with"| Cleanup
```
