# C#

> A modern .NET language for web services, desktop apps, cloud tooling, and games.

## Set up on macOS

Install the .NET SDK using Microsoft's macOS instructions or the Homebrew cask.

```bash
brew install --cask dotnet-sdk
```

## Verify the toolchain

```bash
dotnet --info
```

## First program

```csharp
Console.WriteLine("Hello, world!");
```

## Project guidance

Use project-local SDK settings where supported and commit the project dependency files. Keep versions and dependencies project-local where practical.

## Official documentation

- [C# documentation](https://learn.microsoft.com/dotnet/csharp/)
- [Language catalog](README.md)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Author["Developer"]
    Source["Source files"]
    Topic["C Sharp"]
    Deps["Project packages and tools"]
    Target["Program library or runtime"]
    Author -->|"writes"| Source
    Source -->|"uses"| Topic
    Topic -->|"combines with"| Deps
    Deps -->|"builds or runs"| Target
```
