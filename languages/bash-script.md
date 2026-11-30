# Bash

> A portable Unix shell commonly used for command-line automation.

## Set up on macOS

macOS includes an older Bash release. Keep the system shell intact; install a newer version only when a project requires it.

```bash
brew install bash shellcheck shfmt
```

## Verify the toolchain

```bash
"$(brew --prefix bash)/bin/bash" --version
```

## First program

```bash
#!/usr/bin/env bash
set -euo pipefail
echo "Hello, world!"
```

## Project guidance

Use ShellCheck and shfmt; test scripts on every supported shell and OS. Keep versions and dependencies project-local where practical.

## Official documentation

- [Bash documentation](https://www.gnu.org/software/bash/manual/)
- [Language catalog](README.md)
