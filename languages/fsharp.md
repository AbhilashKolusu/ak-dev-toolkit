# F#

> A functional-first .NET language for services, data processing, and domain modeling.

## Set up on macOS

Install the .NET SDK; F# tooling is included with the SDK.

```bash
brew install --cask dotnet-sdk
```

## Verify the toolchain

```bash
dotnet --info
```

## First program

```fsharp
printfn "Hello, world!"
```

## Project guidance

Use the .NET SDK and project files to pin dependencies and target frameworks. Keep versions and dependencies project-local where practical.

## Official documentation

- [F# documentation](https://learn.microsoft.com/dotnet/fsharp/)
- [Language catalog](README.md)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Author["Developer"]
    Source["Source files"]
    Topic["F Sharp"]
    Deps["Project packages and tools"]
    Target["Program library or runtime"]
    Author -->|"writes"| Source
    Source -->|"uses"| Topic
    Topic -->|"combines with"| Deps
    Deps -->|"builds or runs"| Target
```
