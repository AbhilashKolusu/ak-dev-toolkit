# Julia

> A high-level language designed for numerical and scientific computing.

## Set up on macOS

Install Julia with Homebrew or use the official Juliaup version manager.

```bash
brew install julia
```

## Verify the toolchain

```bash
julia --version
```

## First program

```julia
println("Hello, world!")
```

## Project guidance

Use project environments and manifest files to make scientific results reproducible. Keep versions and dependencies project-local where practical.

## Official documentation

- [Julia documentation](https://docs.julialang.org/)
- [Language catalog](README.md)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Author["Developer"]
    Source["Source files"]
    Topic["Julia"]
    Deps["Project packages and tools"]
    Target["Program library or runtime"]
    Author -->|"writes"| Source
    Source -->|"uses"| Topic
    Topic -->|"combines with"| Deps
    Deps -->|"builds or runs"| Target
```
