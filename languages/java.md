# Java

> A general-purpose JVM language with a broad enterprise and application ecosystem.

## Set up on macOS

Install a supported JDK distribution. Use a Java version manager when projects require different JDK releases.

```bash
brew install --cask temurin
```

## Verify the toolchain

```bash
java --version
javac --version
```

## First program

```java
class Hello {
    public static void main(String[] args) {
        System.out.println("Hello, world!");
    }
}
```

## Project guidance

Use Maven or Gradle with a wrapper committed to the repository. Keep versions and dependencies project-local where practical.

## Official documentation

- [Java documentation](https://dev.java/learn/)
- [Language catalog](README.md)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Author["Developer"]
    Source["Source files"]
    Topic["Java"]
    Deps["Project packages and tools"]
    Target["Program library or runtime"]
    Author -->|"writes"| Source
    Source -->|"uses"| Topic
    Topic -->|"combines with"| Deps
    Deps -->|"builds or runs"| Target
```
