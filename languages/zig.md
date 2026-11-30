# Zig

> An evolving systems language focused on explicit control, native compilation, and C interoperability.

## Set up on macOS

Homebrew provides Zig. Pin a specific toolchain for projects because language and standard-library APIs are evolving.

```bash
brew install zig
```

## Verify the toolchain

```bash
zig version
```

## First program

```zig
const std = @import("std");

pub fn main() void {
    std.debug.print("Hello, world!\n", .{});
}
```

## Project guidance

Check the exact compiler version before copying examples or building dependencies. Keep versions and dependencies project-local where practical.

## Official documentation

- [Zig documentation](https://ziglang.org/documentation/)
- [Language catalog](README.md)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Author["Developer"]
    Source["Source files"]
    Topic["Zig"]
    Deps["Project packages and tools"]
    Target["Program library or runtime"]
    Author -->|"writes"| Source
    Source -->|"uses"| Topic
    Topic -->|"combines with"| Deps
    Deps -->|"builds or runs"| Target
```
