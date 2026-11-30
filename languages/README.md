# Programming Languages: What to Learn and What Is Emerging

This guide separates **widely adopted languages** from **newer or fast-evolving options**. Most languages described as “new” in technology conversations have existed for years; what changes is adoption, tooling, and where teams use them.

**Reviewed:** November 2026

## What changed recently?

- **TypeScript adoption accelerated:** GitHub's 2025 Octoverse reported TypeScript overtaking Python and JavaScript on GitHub in August 2025. Typed JavaScript is increasingly the default in web project scaffolds.
- **Python remains a major growth area:** Stack Overflow's 2025 survey reported a seven percentage-point increase in Python usage year over year, connected to AI, data science, and backend development.
- **Tooling is changing faster than language fundamentals:** Python's `uv`, JS/TS runtimes such as Bun and Deno, and AI-assisted development workflows are changing project setup and iteration.
- **Systems languages are attracting attention:** Rust and Go are established options; Zig is an actively evolving alternative for low-level work. Evaluate support, ecosystem maturity, and hiring before adopting.

These are community and platform signals, not a universal ranking or a reason to migrate a working codebase.

## Language map

| Language | Maturity | Strong fit | Be aware |
|---|---|---|---|
| TypeScript | Mainstream | Web applications, Node services, shared types | Types are erased at runtime; validate untrusted input separately |
| Python | Mainstream | AI/ML, data, automation, APIs | Pin dependencies and runtime; performance-sensitive workloads may need native/vectorized tools |
| JavaScript | Mainstream | Browser code, scripts, Node ecosystem | TypeScript may help as project size and team count grow |
| Go | Mainstream | Cloud services, networking, CLIs, infrastructure | Less expressive type system than some alternatives; choose libraries deliberately |
| Rust | Mainstream in systems niches; growing elsewhere | Memory-safe systems, CLIs, performance-sensitive services | Steeper learning curve and compile times; validate library/platform support |
| Java / Kotlin | Mainstream | Enterprise backends; Kotlin for Android and JVM services | Framework and runtime compatibility matter during upgrades |
| C# | Mainstream | .NET services, enterprise apps, Unity | Track .NET release support and deployment targets |
| Swift | Mainstream for Apple platforms | iOS, macOS, visionOS applications | Apple ecosystem focus |
| Dart | Established niche | Flutter cross-platform UI | Evaluate plugin ecosystem and native integration needs |
| Zig | Emerging / evolving | Low-level systems, C interop, toolchain experiments | Language and ecosystem are evolving; avoid assuming stable APIs |
| Gleam | Emerging niche | Typed functional services on the Erlang VM | Smaller ecosystem and talent pool than mainstream backend languages |
| Mojo | Early-stage / evolving | Python-adjacent systems and AI compute experiments | Confirm production readiness, target hardware, and toolchain maturity first |
| Julia | Established scientific niche | Numerical computing and scientific research | General web ecosystem is smaller than Python/TypeScript |

## Choose by goal

```mermaid
flowchart TD
    Goal{What do you want to build?}
    Goal -->|Web UI / full-stack JS| TS[TypeScript]
    Goal -->|AI, data, automation| PY[Python]
    Goal -->|Cloud service / CLI| GO[Go]
    Goal -->|Memory-safe systems| RS[Rust]
    Goal -->|Apple-native app| SW[Swift]
    Goal -->|Android-native app| KT[Kotlin]
    Goal -->|Cross-platform UI| Choices[TypeScript + React Native / Dart + Flutter]
    Goal -->|Low-level experimentation| Zig[Evaluate Zig; prototype first]
    TS --> Check[Check ecosystem, deployment, support, and team skills]
    PY --> Check
    GO --> Check
    RS --> Check
    SW --> Check
    KT --> Check
    Choices --> Check
    Zig --> Check
```

## Suggested learning order

1. Learn one general-purpose language deeply, including testing, package management, debugging, and deployment.
2. Add **TypeScript** for web work or **Python** for data/AI work, depending on your goals.
3. Learn SQL, Git, HTTP, shell basics, and secure handling of secrets; these transfer across languages.
4. Explore **Go** or **Rust** when you can identify a systems, infrastructure, or performance requirement.
5. Treat Zig, Gleam, and Mojo as focused explorations: build a small prototype and review project activity before production use.

## Tooling pointers

- Python: [setup guide](../setup/python/README.md); see [Python's supported releases](https://www.python.org/downloads/).
- Node.js and TypeScript: [setup guide](../setup/node/README.md); see [Node.js support status](https://nodejs.org/en/about/previous-releases) and [TypeScript docs](https://www.typescriptlang.org/docs/).
- Rust: install via [rustup](https://www.rust-lang.org/tools/install) and use Cargo.
- Go: see the [official Go downloads and release notes](https://go.dev/dl/).
- Bun: see [official docs](https://bun.sh/docs).
- Deno: see [official docs](https://docs.deno.com/runtime/).

## Sources

- [GitHub Octoverse 2025](https://github.blog/news-insights/octoverse/octoverse-a-new-developer-joins-github-every-second-as-ai-leads-typescript-to-1/)
- [Stack Overflow Developer Survey 2025: Technology](https://survey.stackoverflow.co/2025/technology/)
- [Python release lifecycle](https://www.python.org/downloads/)
- [Node.js release schedule](https://nodejs.org/en/about/previous-releases)
