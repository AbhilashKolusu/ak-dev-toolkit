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
