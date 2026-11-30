# Visual Basic .NET

> A .NET language used in existing business applications and selected desktop workloads.

## Set up on macOS

Install the .NET SDK using Microsoft's macOS instructions. Confirm that the project type is supported on macOS.

```bash
brew install --cask dotnet-sdk
```

## Verify the toolchain

```bash
dotnet --info
```

## First program

```vb
Module Program
    Sub Main()
        Console.WriteLine("Hello, world!")
    End Sub
End Module
```

## Project guidance

Check workload and project-type support; legacy Windows-only applications may need Windows. Keep versions and dependencies project-local where practical.

## Official documentation

- [Visual Basic .NET documentation](https://learn.microsoft.com/dotnet/visual-basic/)
- [Language catalog](README.md)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Author["Developer"]
    Source["Source files"]
    Topic["Visual Basic .NET"]
    Deps["Project packages and tools"]
    Target["Program library or runtime"]
    Author -->|"writes"| Source
    Source -->|"uses"| Topic
    Topic -->|"combines with"| Deps
    Deps -->|"builds or runs"| Target
```
