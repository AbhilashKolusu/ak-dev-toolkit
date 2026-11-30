# C

> A foundational compiled language used in operating systems, embedded software, and native libraries.

## Set up on macOS

Install Apple Command Line Tools for Clang. Add other toolchains only when project requirements call for them.

```bash
xcode-select --install
```

## Verify the toolchain

```bash
clang --version
```

## First program

```c
#include <stdio.h>

int main(void) {
    puts("Hello, world!");
    return 0;
}
```

## Project guidance

Use a project build system and compiler warnings; manage memory and bounds carefully. Keep versions and dependencies project-local where practical.

## Official documentation

- [C documentation](https://en.cppreference.com/w/c)
- [Language catalog](README.md)
