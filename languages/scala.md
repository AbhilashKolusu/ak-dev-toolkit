# Scala

> A JVM language combining object-oriented and functional programming.

## Set up on macOS

Install a supported JDK, then install the Scala toolchain through the current Coursier instructions.

```bash
brew install --cask temurin
# Install Coursier using its official macOS instructions
```

## Verify the toolchain

```bash
scala -version
```

## First program

```scala
@main def hello(): Unit =
  println("Hello, world!")
```

## Project guidance

Use the build tool and Scala version already supported by the project. Keep versions and dependencies project-local where practical.

## Official documentation

- [Scala documentation](https://docs.scala-lang.org/)
- [Language catalog](README.md)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Author["Developer"]
    Source["Source files"]
    Topic["Scala"]
    Deps["Project packages and tools"]
    Target["Program library or runtime"]
    Author -->|"writes"| Source
    Source -->|"uses"| Topic
    Topic -->|"combines with"| Deps
    Deps -->|"builds or runs"| Target
```
