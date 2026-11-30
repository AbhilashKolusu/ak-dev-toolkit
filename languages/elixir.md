# Elixir

> A functional language on the Erlang VM for concurrent, fault-tolerant applications.

## Set up on macOS

Homebrew installs Elixir and its Erlang runtime dependency.

```bash
brew install elixir
```

## Verify the toolchain

```bash
elixir --version
mix --version
```

## First program

```elixir
IO.puts("Hello, world!")
```

## Project guidance

Use Mix and Hex; keep OTP and Elixir versions compatible. Keep versions and dependencies project-local where practical.

## Official documentation

- [Elixir documentation](https://elixir-lang.org/getting-started/introduction.html)
- [Language catalog](README.md)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Author["Developer"]
    Source["Source files"]
    Topic["Elixir"]
    Deps["Project packages and tools"]
    Target["Program library or runtime"]
    Author -->|"writes"| Source
    Source -->|"uses"| Topic
    Topic -->|"combines with"| Deps
    Deps -->|"builds or runs"| Target
```
