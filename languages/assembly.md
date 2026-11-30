# Assembly

> Architecture-specific low-level language for instruction-level programming and systems work.

## Set up on macOS

Install Apple Command Line Tools for the native Clang toolchain. NASM is optional for x86 targets; Apple Silicon uses ARM64 natively.

```bash
xcode-select --install
brew install nasm
```

## Verify the toolchain

```bash
clang --version
nasm -v
```

## First program

```asm
; Assembly syntax and instructions depend on CPU architecture.
```

## Project guidance

Choose a target architecture and ABI first; examples for x86-64 do not run natively on ARM64. Keep versions and dependencies project-local where practical.

## Official documentation

- [Assembly documentation](https://developer.apple.com/documentation/xcode)
- [Language catalog](README.md)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Author["Developer"]
    Source["Source files"]
    Topic["Assembly"]
    Deps["Project packages and tools"]
    Target["Program library or runtime"]
    Author -->|"writes"| Source
    Source -->|"uses"| Topic
    Topic -->|"combines with"| Deps
    Deps -->|"builds or runs"| Target
```
