# Shell scripting

> A family of command languages for composing operating-system tasks.

## Set up on macOS

macOS ships with zsh and Bash. Choose an explicit interpreter in the shebang; POSIX sh, Bash, and zsh are not interchangeable.

```bash
xcode-select --install
brew install shellcheck shfmt
```

## Verify the toolchain

```bash
sh -c 'printf "%s\n" "POSIX sh available"'
```

## First program

```sh
#!/bin/sh
set -eu
echo "Hello, world!"
```

## Project guidance

Prefer POSIX sh only when portability is a requirement; otherwise document the required shell. Keep versions and dependencies project-local where practical.

## Official documentation

- [Shell scripting documentation](https://pubs.opengroup.org/onlinepubs/9799919799/)
- [Language catalog](README.md)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Author["Developer"]
    Source["Source files"]
    Topic["Shell scripting"]
    Deps["Project packages and tools"]
    Target["Program library or runtime"]
    Author -->|"writes"| Source
    Source -->|"uses"| Topic
    Topic -->|"combines with"| Deps
    Deps -->|"builds or runs"| Target
```
