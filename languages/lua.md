# Lua

> A small embeddable scripting language used in games, tooling, and configurable applications.

## Set up on macOS

Homebrew provides Lua; use the version expected by the host application when embedding Lua.

```bash
brew install lua
```

## Verify the toolchain

```bash
lua -v
```

## First program

```lua
print("Hello, world!")
```

## Project guidance

Check the host application's supported Lua version and available standard libraries. Keep versions and dependencies project-local where practical.

## Official documentation

- [Lua documentation](https://www.lua.org/manual/)
- [Language catalog](README.md)
