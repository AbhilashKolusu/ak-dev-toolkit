# Jetpack Compose

> Kotlin toolkit for declarative native Android UI development.

**Category:** [Mobile index](README.md)

## When it fits

- The product targets Android and benefits from native platform APIs and UI behavior.
- The team wants declarative UI implemented in Kotlin.

## Trade-offs to evaluate

- Confirm Android, Kotlin, and Compose compatibility for the selected project template.
- Plan navigation, state ownership, accessibility, and UI testing consistently.
- A cross-platform framework may better fit a small team supporting multiple mobile platforms.

## Start here

- [Jetpack Compose documentation](https://developer.android.com/develop/ui/compose)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["Mobile user"]
    App["Mobile application"]
    Topic["Jetpack Compose"]
    Native["Native platform services"]
    Api["Backend API"]
    User -->|"uses"| App
    App -->|"runs with"| Topic
    Topic -->|"bridges to"| Native
    App -->|"communicates with"| Api
```
