# Kotlin Multiplatform

> Kotlin technology for sharing selected application logic across supported platforms.

**Category:** [Mobile index](README.md)

## When it fits

- A Kotlin team wants to share domain, networking, or data code while retaining platform-specific UI.
- Code sharing can reduce duplication without obscuring platform behavior.

## Trade-offs to evaluate

- Confirm target platform support and library compatibility for the project.
- Decide explicitly which layers are shared and which remain native.
- Validate build, debugging, and release workflows on each target platform.

## Start here

- [Kotlin Multiplatform documentation](https://kotlinlang.org/multiplatform/)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["Mobile user"]
    App["Mobile application"]
    Topic["Kotlin Multiplatform"]
    Native["Native platform services"]
    Api["Backend API"]
    User -->|"uses"| App
    App -->|"runs with"| Topic
    Topic -->|"bridges to"| Native
    App -->|"communicates with"| Api
```
