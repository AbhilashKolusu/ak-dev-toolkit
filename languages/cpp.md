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
