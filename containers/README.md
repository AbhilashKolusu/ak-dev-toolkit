# Containers

Container guides explain how to package and run an application with a repeatable filesystem and runtime environment. They complement, but do not replace, project package managers, virtual machines, or deployment platforms.

## Guides

| Guide | Purpose |
|---|---|
| [Docker](docker/README.md) | Images, containers, Compose, registries, platform setup, and safe local workflows. |

## Common uses

- Reproduce a development or CI environment across supported hosts.
- Run local dependencies such as a database or queue without installing each service globally.
- Build an application artifact that can be promoted between environments.
- Isolate application dependencies while keeping secrets and persistent data outside the image.

Start with the [platform guide](../docs/platforms-and-workflows.md) and [package-management guide](../docs/package-management-and-toolchains.md) to distinguish host tools, language dependencies, and image contents.

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Source["Application source"]
    Build["Container build"]
    Topic["Containers"]
    Registry["Image registry"]
    Runtime["Runtime and telemetry"]
    Source -->|"feeds"| Build
    Build -->|"uses"| Topic
    Topic -->|"produces image for"| Registry
    Registry -->|"delivers to"| Runtime
```
