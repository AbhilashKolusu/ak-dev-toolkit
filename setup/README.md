# Setup Guides — Index

Environment setup for all platforms and toolchains.
Updated: November 2026.

Start with the [language catalog](../languages/README.md) for per-language macOS setup and runtime choices, then use the corresponding setup page. Shared language utilities are indexed in [languages/scripts](../languages/scripts/README.md). Version numbers move quickly; use a version manager and follow each runtime's official support schedule instead of copying a fixed version from an old snippet.

For the difference between host packages, runtime managers, project dependencies, and container images, see [Package Management and Toolchains](../docs/package-management-and-toolchains.md). Compare host and target environments in [Development Platforms and Workflows](../docs/platforms-and-workflows.md).

---

## Sections

| Guide | Description |
|---|---|
| [macOS](macos/README.md) | Full macOS developer workstation setup |
| [Linux](linux/README.md) | Linux commands, services, networking, scripting |
| [Windows / WSL2](windows/README.md) | Windows Subsystem for Linux dev environment |
| [Shell](shell/README.md) | Zsh, aliases, Starship prompt, dotfiles |
| [Node.js](node/README.md) | nvm, pnpm, global packages, version management |
| [Python](python/README.md) | pyenv, uv, virtualenv, pip toolchain |
| [Docker](docker/README.md) | Docker Desktop, Compose, common images |
| [Cloud CLI](cloud/README.md) | AWS CLI, GCP CLI, Azure CLI, Terraform |

## Reproducible runtime setup

```mermaid
flowchart LR
    OS[Operating system] --> Manager[Version manager]
    Manager --> Runtime[Supported language runtime]
    Runtime --> Project[Project-local dependency manifest + lockfile]
    Project --> Verify[Tests + lint + build]
```

Consider a project-aware manager such as [mise](https://mise.jdx.dev/) for coordinating multiple language tools. Use the project's own package manager and lockfile, and do not install global packages when a project-local dependency is available.

---

## Quick One-Line Installs

```bash
# macOS — Homebrew
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Node.js — use the current Active or Maintenance LTS release
# Install instructions: https://nodejs.org/en/download

# Python (uv — Python package and project manager)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Rust
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh

# Go
brew install go        # macOS
sudo apt install golang-go   # Ubuntu

# Claude Code (AI coding agent)
npm install -g @anthropic-ai/claude-code

# Ollama (local LLMs)
brew install ollama    # macOS
curl -fsSL https://ollama.com/install.sh | sh   # Linux
```
