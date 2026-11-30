# Swift

> A compiled language for Apple platforms, server-side development, and systems programming.

## Set up on macOS

Install Xcode or Apple's Command Line Tools. Xcode is required for many Apple platform SDKs.

```bash
xcode-select --install
```

## Verify the toolchain

```bash
swift --version
```

## First program

```swift
print("Hello, world!")
```

## Project guidance

Use Swift Package Manager for packages and keep Xcode/toolchain versions aligned. Keep versions and dependencies project-local where practical.

## Official documentation

- [Swift documentation](https://docs.swift.org/swift-book/documentation/the-swift-programming-language/)
- [Language catalog](README.md)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Author["Developer"]
    Source["Source files"]
    Topic["Swift"]
    Deps["Project packages and tools"]
    Target["Program library or runtime"]
    Author -->|"writes"| Source
    Source -->|"uses"| Topic
    Topic -->|"combines with"| Deps
    Deps -->|"builds or runs"| Target
```
