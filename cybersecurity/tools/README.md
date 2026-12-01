# Cybersecurity Tooling References

This folder contains configuration examples and resource files for security tools. It has no repository-provided installer; third-party tools and configuration may have broad system or network effects.

## Safe handling

- Inspect configuration before use; do not apply it with elevated privileges by default.
- Use a disposable, isolated lab and only systems covered by written authorization.
- Check vendor signatures, package sources, licensing, and platform support.
- Do not place credentials, live target data, or sensitive logs in tracked files.
- For defensive development workflows, prefer the [Security](../../security/README.md) and [DevSecOps](../../tools/devsecops/README.md) guides.
- For product-by-product defensive setup decisions, see [Cybersecurity Tool Setup References](../setup/README.md).

No general installation procedure is provided here because the included tools are dual-use and environment-sensitive. Use the vendor's official documentation for an approved defensive or lab use case.

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Scope["Authorized isolated scope"]
    Topic["Cybersecurity Tooling Files"]
    Data["Synthetic or approved data"]
    Review["Defensive review"]
    Cleanup["Evidence handling and cleanup"]
    Scope -->|"limits"| Topic
    Topic -->|"uses"| Data
    Data -->|"supports"| Review
    Review -->|"ends with"| Cleanup
```
