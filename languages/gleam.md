# Gleam

> A typed functional language that compiles to Erlang or JavaScript.

## Set up on macOS

Install using the current Gleam macOS instructions; Erlang/OTP is needed for the Erlang target.

```bash
brew install gleam
```

## Verify the toolchain

```bash
gleam --version
```

## First program

```gleam
import gleam/io

pub fn main() {
  io.println("Hello, world!")
}
```

## Project guidance

Choose the target runtime deliberately and verify its deployment ecosystem. Keep versions and dependencies project-local where practical.

## Official documentation

- [Gleam documentation](https://gleam.run/documentation/)
- [Language catalog](README.md)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Author["Developer"]
    Source["Source files"]
    Topic["Gleam"]
    Deps["Project packages and tools"]
    Target["Program library or runtime"]
    Author -->|"writes"| Source
    Source -->|"uses"| Topic
    Topic -->|"combines with"| Deps
    Deps -->|"builds or runs"| Target
```
