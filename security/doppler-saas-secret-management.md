# Doppler: Managed Application Configuration

Doppler is a hosted configuration and secrets platform for distributing environment-specific values to developers, CI, and applications.

## Where it fits

- Share team configuration without committing secret files.
- Separate development, staging, and production values.
- Provide secret access to local tools or CI with scoped identities.
- Rotate values centrally and reduce long-lived copies in developer environments.

Do not adopt a hosted secret manager without reviewing data residency, access controls, pricing, audit retention, and organizational policy. A cloud-provider secret manager or Vault may fit better when those systems are already standard.

## Installation and project workflow

Use [Doppler's current installation guide](https://docs.doppler.com/docs/install-cli) for macOS, Windows, or Linux; package sources and commands vary by platform.

After an administrator grants access, configure the project/environment and use Doppler's `run` subcommand to launch the project's normal development command. This injects values into the child process environment. Avoid printing the environment, passing values on command lines, or putting credentials in shell history. Keep application dependencies in the project's package manager; the Doppler CLI is a separate host tool.

## Official documentation

- [Doppler CLI](https://docs.doppler.com/docs/cli)
- [Doppler security](https://docs.doppler.com/docs/security)
- [Package Management and Toolchains](../docs/package-management-and-toolchains.md)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Dev["Developer and source"]
    Topic["Doppler: Managed Application Configuration"]
    Controls["Security controls"]
    Ci["CI review"]
    Release["Approved release"]
    Dev -->|"adopts"| Topic
    Topic -->|"configures"| Controls
    Controls -->|"runs in"| Ci
    Ci -->|"gates"| Release
```
