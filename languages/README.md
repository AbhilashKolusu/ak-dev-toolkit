# Programming Languages: What to Learn and What Is Emerging

This guide separates **widely adopted languages** from **newer or fast-evolving options**. Most languages described as “new” in technology conversations have existed for years; what changes is adoption, tooling, and where teams use them.

**Reviewed:** November 2026

## What changed recently?

- **JavaScript remains broadly used:** In Stack Overflow's 2026 survey, JavaScript was used by 62% of respondents, Python by 58%, and TypeScript by 43.8%. This is survey usage, not a universal market-share ranking.
- **AI-assisted development is changing workflows:** GitHub's 2026 Octoverse reported a rapid increase in pull requests started with an agent. The language still matters less than reviewing generated changes, testing them, and understanding the runtime and package ecosystem.
- **Tooling is changing faster than language fundamentals:** Python's `uv`, JS/TS runtimes such as Bun and Deno, and AI-assisted development workflows are changing project setup and iteration.
- **Systems languages are attracting attention:** Rust and Go are established options; Zig is an actively evolving alternative for low-level work. Evaluate support, ecosystem maturity, and hiring before adopting.

These are community and platform signals, not a universal ranking or a reason to migrate a working codebase. See [Technology Trends](../docs/technology-trends-2026.md) for source and methodology notes.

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

## Individual language guides

These are curated guides for widely used, important specialist, and emerging languages—not a literal list of every language ever created. Each guide includes macOS setup notes, a verification command, a minimal first program, and official documentation. For Windows and Linux host setup, follow the linked official instructions and the [platform guide](../docs/platforms-and-workflows.md); package managers and lockfiles are mapped in the [toolchain guide](../docs/package-management-and-toolchains.md).

### General-purpose and application development

| Language | Guide |
|---|---|
| C | [c.md](c.md) |
| C++ | [cpp.md](cpp.md) |
| C# | [csharp.md](csharp.md) |
| F# | [fsharp.md](fsharp.md) |
| Visual Basic .NET | [visual-basic-dotnet.md](visual-basic-dotnet.md) |
| Go | [go.md](go.md) |
| Java | [java.md](java.md) |
| JavaScript | [javascript.md](javascript.md) |
| TypeScript | [typescript.md](typescript.md) |
| Python | [python.md](python.md) |
| Ruby | [ruby.md](ruby.md) |
| PHP | [php.md](php.md) |
| Rust | [rust.md](rust.md) |
| Scala | [scala.md](scala.md) |
| Groovy | [groovy.md](groovy.md) |

### Mobile and Apple development

| Language | Guide |
|---|---|
| Swift | [swift.md](swift.md) |
| Objective-C | [objective-c.md](objective-c.md) |
| Kotlin | [kotlin.md](kotlin.md) |
| Dart | [dart.md](dart.md) |

### Shell and scripting

| Language | Guide |
|---|---|
| Shell scripting | [shell-script.md](shell-script.md) |
| Bash | [bash-script.md](bash-script.md) |
| Zsh | [zsh-script.md](zsh-script.md) |
| PowerShell | [powershell.md](powershell.md) |
| Perl | [perl.md](perl.md) |
| Lua | [lua.md](lua.md) |

### Data, scientific, and query languages

| Language | Guide |
|---|---|
| SQL | [sql.md](sql.md) |
| R | [r.md](r.md) |
| Julia | [julia.md](julia.md) |

### Functional and virtual-machine languages

| Language | Guide |
|---|---|
| Clojure | [clojure.md](clojure.md) |
| Elixir | [elixir.md](elixir.md) |
| Erlang | [erlang.md](erlang.md) |
| Haskell | [haskell.md](haskell.md) |
| OCaml | [ocaml.md](ocaml.md) |
| Gleam | [gleam.md](gleam.md) |

### Systems, domain-specific, and emerging

| Language or technology | Guide |
|---|---|
| Zig | [zig.md](zig.md) |
| Mojo | [mojo.md](mojo.md) |
| Fortran | [fortran.md](fortran.md) |
| COBOL | [cobol.md](cobol.md) |
| Solidity | [solidity.md](solidity.md) |
| Assembly | [assembly.md](assembly.md) |
| WebAssembly | [webassembly.md](webassembly.md) |
| HTML and CSS (web standards, not programming languages) | [html-css.md](html-css.md) |

## macOS setup workflow

1. Install Apple's command-line developer tools when required: `xcode-select --install`.
2. Install [Homebrew](https://brew.sh/) for packages that provide a macOS formula or cask.
3. Open the language guide and use its current macOS setup instructions; prefer a version manager when you need multiple runtimes.
4. Verify the installed compiler/runtime, then pin the version in the project and use its lockfile or dependency manifest.

Do not install every language globally. Add only the toolchains needed for a project. For lightweight environment-checking guidance, see [Environment Checks](environment/README.md). For how operating-system packages, runtime managers, and per-project package managers fit together, see [Package Management and Toolchains](../docs/package-management-and-toolchains.md).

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

- [GitHub Octoverse 2026](https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/)
- [Stack Overflow Developer Survey 2026: Technology](https://survey.stackoverflow.co/2026/technology/)
- [Python release lifecycle](https://www.python.org/downloads/)
- [Node.js release schedule](https://nodejs.org/en/about/previous-releases)
