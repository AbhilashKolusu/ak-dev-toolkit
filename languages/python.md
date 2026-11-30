# Python

> General-purpose language widely used for automation, web services, AI, and data.

## Set up on macOS

Use a project-aware Python toolchain rather than modifying the macOS system Python. `uv` can manage interpreters and project environments.

```bash
brew install uv
uv python install
```

## Verify the toolchain

```bash
uv --version
```

## First program

```python
print("Hello, world!")
```

## Project guidance

Use `uv` or another project manager, a virtual environment, and a committed lockfile. Keep versions and dependencies project-local where practical.

## Official documentation

- [Python documentation](https://docs.python.org/3/)
- [Language catalog](README.md)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Author["Developer"]
    Source["Source files"]
    Topic["Python"]
    Deps["Project packages and tools"]
    Target["Program library or runtime"]
    Author -->|"writes"| Source
    Source -->|"uses"| Topic
    Topic -->|"combines with"| Deps
    Deps -->|"builds or runs"| Target
```
