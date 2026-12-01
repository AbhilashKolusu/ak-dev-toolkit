# Defensive Security Tools on Ubuntu and Debian

**Status:** Documentation only. The former Ubuntu/Debian bulk installer has been removed; it no longer runs package updates, installs system packages, or changes services.

## Choose tools individually

Review the product's official documentation and distribution support policy. Prefer the distribution's supported package source when it meets the requirement; check package metadata and dependencies before making a system-wide change.

```sh
apt-cache policy <approved-package>
apt show <approved-package>
```

These commands inspect package metadata; they do not install software. Do not run broad installers with root privileges, pipe remote content into a shell, or enable services without reviewing their effects and rollback plan.

## Scope and compatibility

Confirm package availability and support for the exact Ubuntu or Debian release and CPU architecture. This guide does not certify any version or product. Test changes in a disposable system, then use an approved change process for managed hosts.

See [Cybersecurity Tool Setup References](README.md) and the [Linux setup guide](../../setup/linux/README.md).

## Setup lifecycle

```mermaid
flowchart LR
    Need["Defensive need"]
    Support["Confirm distro and architecture"]
    Metadata["Review package metadata"]
    Pilot["Test on disposable system"]
    Approve["Approve and monitor change"]
    Need --> Support --> Metadata --> Pilot --> Approve
```
