# C++

> A compiled language used for systems, game engines, native applications, and performance-critical software.

## Set up on macOS

Install Apple Command Line Tools for Clang; use a project toolchain file when compiler versions matter.

```bash
xcode-select --install
```

## Verify the toolchain

```bash
clang++ --version
```

## First program

```cpp
#include <iostream>

int main() {
    std::cout << "Hello, world!\n";
}
```

## Project guidance

Prefer modern C++ project conventions, a build system, and dependency management. Keep versions and dependencies project-local where practical.

## Official documentation

- [C++ documentation](https://en.cppreference.com/w/)
- [Language catalog](README.md)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Author["Developer"]
    Source["Source files"]
    Topic["C++"]
    Deps["Project packages and tools"]
    Target["Program library or runtime"]
    Author -->|"writes"| Source
    Source -->|"uses"| Topic
    Topic -->|"combines with"| Deps
    Deps -->|"builds or runs"| Target
```
