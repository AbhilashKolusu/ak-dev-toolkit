# SwiftUI

> Apple's declarative UI framework for building applications across Apple platforms.

**Category:** [Mobile index](README.md)

## When it fits

- The product targets Apple platforms and needs native platform APIs and interaction patterns.
- The team is building in Swift and can maintain an Apple-native application.

## Trade-offs to evaluate

- Confirm the minimum operating-system versions and Xcode support required by the product.
- Plan accessibility, localization, and UI testing from the start.
- Cross-platform products may need a shared application strategy in addition to native UI.

## Start here

- [SwiftUI documentation](https://developer.apple.com/documentation/swiftui)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["Mobile user"]
    App["Mobile application"]
    Topic["SwiftUI"]
    Native["Native platform services"]
    Api["Backend API"]
    User -->|"uses"| App
    App -->|"runs with"| Topic
    Topic -->|"bridges to"| Native
    App -->|"communicates with"| Api
```
