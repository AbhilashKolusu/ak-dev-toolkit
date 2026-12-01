# Setup Guides — Index

Environment setup for all platforms and toolchains.
Updated: November 2026.

Start with the [language catalog](../languages/README.md) for per-language macOS setup and runtime choices, then use the corresponding setup page. For lightweight environment-checking guidance, see [languages/environment](../languages/environment/README.md). Version numbers move quickly; use a version manager and follow each runtime's official support schedule instead of copying a fixed version from an old snippet.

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

## Official installation instructions

Installers and package commands change over time. Use the vendor's current instructions, review what an installer changes before running it, and prefer your OS package manager or a project-local version manager when supported.

| Product | Official installation guide |
|---|---|
| Homebrew | [brew.sh](https://brew.sh/) |
| Node.js | [Node.js downloads](https://nodejs.org/en/download) |
| Python and uv | [Python setup](python/README.md) · [uv documentation](https://docs.astral.sh/uv/) |
| Rust | [Rust installation](https://www.rust-lang.org/tools/install) |
| Go | [Go downloads](https://go.dev/dl/) |
| Claude Code | [Claude Code setup](https://docs.anthropic.com/en/docs/claude-code/setup) |
| Ollama | [Ollama download](https://ollama.com/download) |
