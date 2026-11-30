# Zsh

> An interactive and programmable shell used as the default login shell on modern macOS.

## Set up on macOS

zsh is included with macOS. Homebrew can install an additional version; avoid changing the login shell without understanding the migration.

```bash
brew install zsh shellcheck shfmt
```

## Verify the toolchain

```bash
zsh --version
```

## First program

```zsh
#!/usr/bin/env zsh
print "Hello, world!"
```

## Project guidance

Keep interactive configuration separate from non-interactive scripts. Keep versions and dependencies project-local where practical.

## Official documentation

- [Zsh documentation](https://zsh.sourceforge.io/Doc/)
- [Language catalog](README.md)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Author["Developer"]
    Source["Source files"]
    Topic["Zsh"]
    Deps["Project packages and tools"]
    Target["Program library or runtime"]
    Author -->|"writes"| Source
    Source -->|"uses"| Topic
    Topic -->|"combines with"| Deps
    Deps -->|"builds or runs"| Target
```
