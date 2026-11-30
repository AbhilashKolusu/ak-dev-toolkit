# Fortran

> A compiled language with a long history in scientific and high-performance computing.

## Set up on macOS

Homebrew GCC includes `gfortran`; Apple Clang does not provide a Fortran compiler.

```bash
brew install gcc
```

## Verify the toolchain

```bash
gfortran --version
```

## First program

```fortran
program hello
  print *, "Hello, world!"
end program hello
```

## Project guidance

Use the compiler and numerical libraries supported by the target HPC environment. Keep versions and dependencies project-local where practical.

## Official documentation

- [Fortran documentation](https://fortran-lang.org/learn/)
- [Language catalog](README.md)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Author["Developer"]
    Source["Source files"]
    Topic["Fortran"]
    Deps["Project packages and tools"]
    Target["Program library or runtime"]
    Author -->|"writes"| Source
    Source -->|"uses"| Topic
    Topic -->|"combines with"| Deps
    Deps -->|"builds or runs"| Target
```
