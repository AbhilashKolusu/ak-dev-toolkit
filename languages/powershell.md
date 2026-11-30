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
