# Groovy

> A dynamic JVM language often used for scripting, build logic, and JVM applications.

## Set up on macOS

Install a JDK and use the Groovy installation method in the official documentation; SDKMAN is useful for switching versions.

```bash
brew install --cask temurin
# Install Groovy using the official macOS instructions
```

## Verify the toolchain

```bash
groovy --version
```

## First program

```groovy
println "Hello, world!"
```

## Project guidance

Keep build logic compatible with the Gradle version used by the project. Keep versions and dependencies project-local where practical.

## Official documentation

- [Groovy documentation](https://groovy-lang.org/documentation.html)
- [Language catalog](README.md)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Author["Developer"]
    Source["Source files"]
    Topic["Groovy"]
    Deps["Project packages and tools"]
    Target["Program library or runtime"]
    Author -->|"writes"| Source
    Source -->|"uses"| Topic
    Topic -->|"combines with"| Deps
    Deps -->|"builds or runs"| Target
```
