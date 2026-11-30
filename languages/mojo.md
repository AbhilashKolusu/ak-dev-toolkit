# Mojo

> An evolving language for systems and AI compute that combines Python-like syntax with lower-level capabilities.

## Set up on macOS

Mojo availability and platform requirements can change; use Modular's current official macOS installation guide.

```bash
# Install the Modular CLI and Mojo using the official guide
```

## Verify the toolchain

```bash
mojo --version
```

## First program

```mojo
def main():
    print("Hello, world!")
```

## Project guidance

Treat Mojo as an exploratory choice until the required compiler, libraries, and deployment targets are supported. Keep versions and dependencies project-local where practical.

## Official documentation

- [Mojo documentation](https://docs.modular.com/mojo/manual/)
- [Language catalog](README.md)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Author["Developer"]
    Source["Source files"]
    Topic["Mojo"]
    Deps["Project packages and tools"]
    Target["Program library or runtime"]
    Author -->|"writes"| Source
    Source -->|"uses"| Topic
    Topic -->|"combines with"| Deps
    Deps -->|"builds or runs"| Target
```
