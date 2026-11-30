# Kotlin

> A statically typed language for the JVM, Android, and multiplatform development.

## Set up on macOS

Install a JDK first; use the official Kotlin compiler or a supported version manager for Kotlin.

```bash
brew install --cask temurin
# Follow the official Kotlin compiler installation guide
```

## Verify the toolchain

```bash
kotlinc -version
```

## First program

```kotlin
fun main() {
    println("Hello, world!")
}
```

## Project guidance

Use Gradle or Maven wrappers and verify plugin compatibility with the chosen JDK. Keep versions and dependencies project-local where practical.

## Official documentation

- [Kotlin documentation](https://kotlinlang.org/docs/home.html)
- [Language catalog](README.md)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Author["Developer"]
    Source["Source files"]
    Topic["Kotlin"]
    Deps["Project packages and tools"]
    Target["Program library or runtime"]
    Author -->|"writes"| Source
    Source -->|"uses"| Topic
    Topic -->|"combines with"| Deps
    Deps -->|"builds or runs"| Target
```
