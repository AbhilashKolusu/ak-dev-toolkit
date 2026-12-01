# Cybersecurity Tool Setup References

The former bulk installers have been removed. They installed broad sets of dual-use tools, used changing package sources, and in some cases required administrator privileges or fetched remote install code. This directory now documents safer, product-by-product setup decisions; it does not install anything.

| Guide | Scope |
|---|---|
| [macOS](install_macos.md) | Review package sources and install only approved defensive tools. |
| [Ubuntu and Debian](install_ubuntu.md) | Review system-wide package changes and use vendor-supported instructions. |

## Before installing

1. Identify the defensive need and the owner of the system.
2. Select a maintained product and confirm support for the OS and architecture.
3. Read the official installation, licensing, privacy, and update documentation.
4. Review package-manager changes before approving installation; avoid unpinned remote shell installers.
5. Test in a disposable environment, document rollback, and monitor after deployment.

## Installation decision flow

```mermaid
flowchart LR
    Need["Defensive requirement"]
    Product["Select one supported product"]
    Source["Verify official source and license"]
    Pilot["Test in disposable environment"]
    Approve["Approve and document"]
    Need --> Product --> Source --> Pilot --> Approve
```
