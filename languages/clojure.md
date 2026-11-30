# Clojure

> A functional Lisp on the JVM with strong support for immutable data and interactive development.

## Set up on macOS

Install a JDK and the Clojure CLI using the official macOS installation instructions.

```bash
brew install --cask temurin
# Install the Clojure CLI from its official instructions
```

## Verify the toolchain

```bash
clojure --version
```

## First program

```clojure
(println "Hello, world!")
```

## Project guidance

Use `deps.edn` and the Clojure CLI or the build tool selected by the project. Keep versions and dependencies project-local where practical.

## Official documentation

- [Clojure documentation](https://clojure.org/guides/getting_started)
- [Language catalog](README.md)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Author["Developer"]
    Source["Source files"]
    Topic["Clojure"]
    Deps["Project packages and tools"]
    Target["Program library or runtime"]
    Author -->|"writes"| Source
    Source -->|"uses"| Topic
    Topic -->|"combines with"| Deps
    Deps -->|"builds or runs"| Target
```
