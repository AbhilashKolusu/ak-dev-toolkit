# PowerShell

> A cross-platform shell and scripting language built around structured objects.

## Set up on macOS

Install PowerShell 7 alongside the macOS system tools using Homebrew.

```bash
brew install --cask powershell
```

## Verify the toolchain

```bash
pwsh --version
```

## First program

```powershell
Write-Output "Hello, world!"
```

## Project guidance

Use approved modules and avoid writing secrets to transcripts or logs. Keep versions and dependencies project-local where practical.

## Official documentation

- [PowerShell documentation](https://learn.microsoft.com/powershell/)
- [Language catalog](README.md)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Author["Developer"]
    Source["Source files"]
    Topic["PowerShell"]
    Deps["Project packages and tools"]
    Target["Program library or runtime"]
    Author -->|"writes"| Source
    Source -->|"uses"| Topic
    Topic -->|"combines with"| Deps
    Deps -->|"builds or runs"| Target
```
