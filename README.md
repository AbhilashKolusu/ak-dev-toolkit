# AK Developer Toolkit

A practical, curated reference for setting up development environments and choosing languages, frameworks, and tools. The repository is organized by the job you want to do, with deeper guides linked from each index.

**Index and selection guide refreshed:** November 2026
**Version policy:** Prefer current stable releases; check the linked official release pages before installing. Examples are not a promise that a particular version is still current.

## Start here

| I want to… | Go to |
|---|---|
| Choose a programming or scripting language | [Languages + scripting](languages/README.md) |
| Choose a framework or stack | [Frameworks](frameworks/README.md) |
| Set up a new machine | [Setup guides](setup/README.md) |
| Find a development or operations tool | [Tools](tools/README.md) |
| Understand the repository and workflows visually | [Diagrams and architecture](docs/README.md) |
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

There is no single new language that developers must adopt. The clearest recent signal is **more TypeScript in web projects**: GitHub's 2025 Octoverse reported TypeScript becoming its most-used language in August 2025. Stack Overflow's 2025 survey reported a notable rise in Python use and highlighted `uv` among admired tools. These are adoption signals, not instructions to rewrite working systems.

| Area | Worth learning or evaluating | Why it matters |
|---|---|---|
| Typed application development | TypeScript, Kotlin, Swift | Safer refactors and clearer contracts for larger teams |
| AI, data, and automation | Python; `uv`, Polars, DuckDB | Strong libraries, faster environment management, and capable local analytics |
| Performance and systems | Rust, Go; evaluate Zig for specific low-level needs | Reliable services, command-line tools, infrastructure, and systems programming |
| JavaScript/TypeScript runtime | Node.js LTS, Bun, Deno | Mature compatibility versus integrated tooling and alternative runtimes |
| Web UI | React, Vue, Svelte, Angular, Astro | Choose by team familiarity, rendering needs, and product shape—not trend alone |
| AI applications | MCP, agent frameworks, model gateways, tracing/evaluation | Tool integration and observable workflows matter more than a framework label |

See [Languages](languages/README.md) for what is established versus emerging, and [Frameworks](frameworks/README.md) for practical selection notes.

## How to use this toolkit

1. Start with the category index, then open its focused guide.
2. Select a supported stable runtime and pin it for the project.
3. Use official release notes and support schedules before choosing a version.
4. Prefer boring, maintained dependencies; adopt newer tools in a small prototype first.
5. Add a diagram when it clarifies boundaries, data flow, or setup order.

## Repository taxonomy

| Directory | Purpose |
|---|---|
| [`languages/`](languages/README.md) | Per-language guides, macOS setup, and scripting utilities |
| [`frameworks/`](frameworks/README.md) | Frontend, backend, mobile, AI/ML, data, UI, and testing references |
| [`setup/`](setup/README.md) | OS, shell, language runtime, Docker, and cloud CLI setup |
| [`tools/`](tools/README.md) | Developer tools, DevOps, AI, platform engineering, and observability |
| [`containers/`](containers/docker/README.md) | Dockerfiles and container guidance |
| [`networking/`](networking/README.md) | Networking references |
| [`security/`](security/README.md) | Security and compliance practices |
| [`cybersecurity/`](cybersecurity/README.md) | Defensive security and learning resources |
| [`projects/`](projects/sandbox-demo/README.md) | Demonstrations and sandbox projects |
| [`docs/`](docs/README.md) | Visual maps and architecture diagrams |

## Primary sources

- [GitHub Octoverse 2025](https://github.blog/news-insights/octoverse/octoverse-a-new-developer-joins-github-every-second-as-ai-leads-typescript-to-1/)
- [Stack Overflow Developer Survey 2025](https://survey.stackoverflow.co/2025/technology/)
- [Python supported versions](https://www.python.org/downloads/)
- [Node.js release schedule](https://nodejs.org/en/about/previous-releases)
- [TypeScript documentation](https://www.typescriptlang.org/docs/)
- [Bun documentation](https://bun.sh/docs)
- [Deno documentation](https://docs.deno.com/runtime/)
