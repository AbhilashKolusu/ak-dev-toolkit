# Defensive Security Tools on macOS

**Status:** Documentation only. The former macOS bulk installer has been removed; it no longer installs tools or changes a workstation.

## Choose tools individually

Use macOS package management only for a specific, approved defensive need. Check the current vendor documentation for platform and architecture support, license, privacy, and upgrade policy. Avoid installing large collections of dual-use tools by default.

Before approving a package, inspect its current metadata:

```sh
brew info <approved-package>
```

This command displays package information; it does not install the package. Follow the vendor's official installation instructions for any approved deployment, and verify the resulting version through that vendor's documented method.

## Scope and compatibility

The package source is responsible for current macOS compatibility information. This guide does not certify any product or version. Keep command-line tools and their data within approved accounts, and do not store captured data or credentials in source control.

See [Cybersecurity Tool Setup References](README.md) and the [macOS setup guide](../../setup/macos/README.md).

## Setup lifecycle

```mermaid
flowchart LR
    Need["Defensive need"]
    Support["Confirm macOS support"]
    Metadata["Review package metadata"]
    Pilot["Test one tool"]
    Verify["Verify and document"]
    Need --> Support --> Metadata --> Pilot --> Verify
```
