# AK Developer Toolkit

A curated, Markdown-first reference for choosing software and setting up development environments. Guides are organized by the job you want to do, with deeper product and technology pages linked from each index.

**Index and selection guide refreshed:** November 2026
**Version policy:** Prefer current stable releases; check the linked official release pages before installing. Examples are not a promise that a particular version is still current.

## What this repository is

This is a documentation and learning toolkit, not a single deployable software product or an installer bundle. It helps readers compare technologies, understand trade-offs, and follow setup and verification steps. Individual guides may include code or utilities, but do not assume every example has been tested on every operating system or is suitable for production unchanged.

For each software product guide, look for its purpose, use cases, compatibility notes, setup, verification, limitations, and official sources. Compatibility must distinguish vendor-supported platforms from configurations actually tested by a guide author; a date marked “Reviewed” is not a guarantee of current support.

## Start here

| I want to… | Go to |
|---|---|
| Choose a programming or scripting language | [Languages + scripting](languages/README.md) |
| Choose a framework or stack | [Frameworks](frameworks/README.md) |
| Set up a new machine | [Setup guides](setup/README.md) |
| Find a development or operations tool | [Tools](tools/README.md) |
| Understand the repository and workflows visually | [Diagrams and architecture](docs/README.md) |
| Learn how to read or contribute product guides | [Guide authoring and organization](docs/guide-authoring.md) |
| Understand platforms, packages, and current signals | [Platform workflows](docs/platforms-and-workflows.md) · [Package management](docs/package-management-and-toolchains.md) · [2026 trends](docs/technology-trends-2026.md) |
| Review security and networking references | [Security](security/README.md) · [Networking](networking/README.md) · [Cybersecurity](cybersecurity/README.md) |

## Repository map

```mermaid
flowchart TD
    A[AK Developer Toolkit]
    A --> L[Languages + scripting]
    A --> F[Frameworks]
    A --> S[Setup]
    A --> T[Tools]
    A --> C[Containers]
    A --> N[Networking]
    A --> Q[Security]
    A --> P[Projects]
    A --> D[Docs and diagrams]
    F --> FW[Frontend · Backend · Mobile]
    F --> FA[AI/ML · Databases · Testing · CSS/UI]
    T --> TD[Developer · DevOps · Platform]
    T --> TA[AI · LLM-Ops · Observability · DevSecOps]
```

## Technology landscape: what is changing?

There is no single new language that developers must adopt. In the 2026 Stack Overflow survey, JavaScript remained the most-used language among respondents (62%), with Python (58%), SQL (58.4%), and TypeScript (43.8%) also widely used. GitHub's 2026 Octoverse reported rapid growth in agent-assisted workflows. These are signals from different populations and methods, not instructions to rewrite working systems.

| Area | Worth learning or evaluating | Why it matters |
|---|---|---|
| Typed application development | TypeScript, Kotlin, Swift | Clearer contracts and useful checks for larger teams |
| AI, data, and automation | Python; `uv`, Polars, DuckDB | Strong libraries, faster environment management, and capable local analytics |
| Performance and systems | Rust, Go; evaluate Zig for specific low-level needs | Reliable services, command-line tools, infrastructure, and systems programming |
| JavaScript/TypeScript runtime | Node.js LTS, Bun, Deno | Mature compatibility versus integrated tooling and alternative runtimes |
| Web UI | React, Vue, Svelte, Angular, Astro | Choose by team familiarity, rendering needs, and product shape—not trend alone |
| AI applications | MCP, agent frameworks, model gateways, tracing/evaluation | Permissions, evaluation, privacy, and review matter more than a framework label |

See [Languages](languages/README.md) for what is established versus emerging, and [Frameworks](frameworks/README.md) for practical selection notes.
For current evidence and caveats, see [Technology Trends and How to Read Them](docs/technology-trends-2026.md).

## How to use this toolkit

1. Start with the category index, then open its focused guide.
2. Check the guide's compatibility notes and official support links for your host OS, runtime, and target.
3. Use official release notes and support schedules before choosing a version; pin versions in the project itself.
4. Review commands before running them, especially commands that install software, change system state, or send data to a service.
5. Prefer maintained dependencies; evaluate emerging tools in a small, isolated prototype first.

## Validate documentation changes

From the repository root, run the dependency-free local checks:

```sh
make lint-docs
```

This checks local Markdown links, fenced code blocks, and the repository's diagram requirement. See [Guide authoring and organization](docs/guide-authoring.md) for the documentation contract and [the reusable software guide template](docs/software-guide-template.md).

## Repository taxonomy

| Directory | Purpose |
|---|---|
| [`languages/`](languages/README.md) | Per-language guides, macOS setup, and scripting utilities |
| [`frameworks/`](frameworks/README.md) | Frontend, backend, mobile, AI/ML, data, UI, and testing references |
| [`setup/`](setup/README.md) | OS, shell, language runtime, Docker, and cloud CLI setup |
| [`tools/`](tools/README.md) | Developer tools, DevOps, AI, platform engineering, and observability |
| [`containers/`](containers/README.md) | Container workflows, Docker, and OCI images |
| [`networking/`](networking/README.md) | Networking references |
| [`security/`](security/README.md) | Security and compliance practices |
| [`cybersecurity/`](cybersecurity/README.md) | Defensive security and learning resources |
| [`projects/`](projects/README.md) | Demonstrations and sandbox projects |
| [`docs/`](docs/README.md) | Visual maps and architecture diagrams |

## Primary sources

- [GitHub Octoverse 2026](https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/)
- [Stack Overflow Developer Survey 2026](https://survey.stackoverflow.co/2026/technology/)
- [Python supported versions](https://www.python.org/downloads/)
- [Node.js release schedule](https://nodejs.org/en/about/previous-releases)
- [TypeScript documentation](https://www.typescriptlang.org/docs/)
- [Bun documentation](https://bun.sh/docs)
- [Deno documentation](https://docs.deno.com/runtime/)
