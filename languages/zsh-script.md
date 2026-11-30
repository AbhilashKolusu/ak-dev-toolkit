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
