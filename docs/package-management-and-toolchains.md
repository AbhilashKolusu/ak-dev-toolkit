# Package Management and Toolchains

Packages are managed at several layers. Knowing which layer owns a dependency makes installations easier to reproduce and prevents global tools, project libraries, and operating-system packages from being mixed together.

## The layers

```mermaid
flowchart LR
    OS[Operating-system package manager] --> Runtime[Language and tool version manager]
    Runtime --> Project[Project package manager]
    Project --> Lock[Lockfile and dependency graph]
    Lock --> Build[Build · test · package]
    Build --> Artifact[Application artifact or container image]
    Artifact --> Deploy[Target platform]
```

| Layer | Manages | Examples |
|---|---|---|
| Operating system | Shared command-line tools, libraries, and desktop applications | Homebrew, WinGet, APT, DNF, Pacman |
| Runtime/tool versions | Multiple versions of a language runtime or CLI | mise, rustup, `uv` Python management, `nvm` |
| Project dependencies | Libraries used by one repository or application | npm, uv/pip, Cargo, Go modules, Maven, NuGet |
| Build and task tools | Compilation, bundling, code generation, linting, tests | Vite, Gradle, MSBuild, Make, CMake |
| Container/image tools | Isolated runtime environments and distributable images | Docker/BuildKit, Podman, OCI registries |
| Editor extensions | Editor-specific integrations; not application dependencies | VS Code Marketplace, JetBrains Marketplace |

Use the project's package manager for application libraries. An OS package manager is appropriate for installing a compiler or CLI, but it does not replace the project's manifest and lockfile.

## Host package managers by platform

| Platform | Common starting point | Notes |
|---|---|---|
| macOS | [Homebrew](https://brew.sh/) | Formulae install command-line tools; casks install supported desktop apps. Apple development also uses Xcode and its command-line tools. |
| Windows | [WinGet](https://learn.microsoft.com/windows/package-manager/winget/) | For Unix-first toolchains, use [WSL](https://learn.microsoft.com/windows/wsl/) and the Linux distribution's package manager. |
| Debian / Ubuntu | [APT](https://wiki.debian.org/Apt) | Update package metadata before installing; distribution versions may lag upstream releases. |
| Fedora / RHEL family | [DNF](https://docs.fedoraproject.org/en-US/quick-docs/dnf/) | Package names and versions depend on the distribution and enabled repositories. |
| Arch Linux | [Pacman](https://wiki.archlinux.org/title/Pacman) | A rolling release; review upgrade notes before system updates. |
| Multiple operating systems | [mise](https://mise.jdx.dev/) | Pins many language runtimes and developer tools per project; it is not a replacement for every OS package manager. |

The [setup index](../setup/README.md) links to the repository's macOS, Windows/WSL2, and Linux setup guides.

## Language package ecosystems

Use the manifest and lockfile in the project as the source of truth. The tools below are common choices, not a requirement to use every option.

| Language or technology | Common project dependency/tool manager | Typical project metadata | Common use |
|---|---|---|---|
| JavaScript, TypeScript, HTML/CSS | npm, pnpm, Yarn, or Deno's built-in package tooling; Bun for projects that choose its runtime/tooling | `package.json` and the matching lockfile, or Deno configuration/lockfile | Browser apps, server runtimes, build tools, CSS pipelines |
| Python | `uv` or pip; Poetry and Conda are also established | `pyproject.toml`; manager-specific lock or environment file | APIs, automation, data science, AI/ML |
| Java | Maven or Gradle | `pom.xml` or Gradle build files; use the checked-in wrapper | Enterprise services, Android libraries, JVM applications |
| Kotlin / Groovy | Gradle or Maven | Gradle or Maven build files; wrapper recommended | Android, JVM services, build automation |
| Scala | sbt, Maven, or Gradle | `build.sbt` or the selected build file | Data systems and JVM applications |
| C# / F# / Visual Basic .NET | .NET CLI and NuGet | `.csproj` / `.fsproj` / `.vbproj`; optional central package props and lock settings | Services, desktop tools, enterprise applications |
| Go | Go modules | `go.mod` and `go.sum` | Cloud services, networking, command-line tools |
| Rust | Cargo | `Cargo.toml` and `Cargo.lock` | Systems software, CLIs, services, WebAssembly targets |
| Ruby | RubyGems with Bundler | `Gemfile` and `Gemfile.lock` | Rails applications, automation, libraries |
| PHP | Composer | `composer.json` and `composer.lock` | Web applications and APIs |
| Dart | Pub; Flutter projects use Pub as well | `pubspec.yaml` and `pubspec.lock` | Flutter applications and Dart packages |
| Swift / Objective-C | Swift Package Manager; some older Apple projects use CocoaPods | `Package.swift` and `Package.resolved`, or the existing Xcode project | Apple-platform applications and libraries |
| Elixir | Mix | `mix.exs` and `mix.lock` | Concurrent services and real-time applications |
| Erlang | Rebar3 | `rebar.config` and its lock data | Distributed and fault-tolerant systems |
| Clojure | Clojure CLI tools.deps or Leiningen | `deps.edn` or `project.clj` | JVM services, data tools, functional applications |
| Haskell | Cabal or Stack | Cabal project files or `stack.yaml` | Typed functional services and research |
| OCaml | opam, often with Dune | opam switch/project files and Dune configuration | Compilers, developer tools, typed services |
| Gleam | Gleam's package tooling | `gleam.toml` and generated manifest | Typed applications on Erlang or JavaScript targets |
| R | `renv` for project environments | `renv.lock` | Statistics, research, reporting |
| Julia | Julia's built-in `Pkg` | `Project.toml` and `Manifest.toml` | Numerical computing and scientific work |
| Lua | LuaRocks | Rockspec and project configuration | Embedded scripting and game/application extensions |
| Perl | CPAN clients; Carton for repeatable project installs | `cpanfile`, optionally `cpanfile.snapshot` | System automation and text processing |
| C / C++ | CMake plus vcpkg or Conan where dependencies require it | `CMakeLists.txt` and the selected package manager manifest | Native applications, libraries, games, systems software |
| Fortran | Compiler toolchain, CMake or fpm | Build configuration for the chosen tool | Scientific and numerical computing |
| PowerShell | PowerShell modules from trusted repositories | Module manifest and repository-specific requirements | Windows administration and cross-platform automation |
| Bash / POSIX shell / Zsh | No universal project package manager; install external commands through the host manager | Script plus documented command prerequisites | Build scripts, developer automation, CI tasks |
| Assembly | Compiler, assembler, linker, and target SDK | Build-system configuration; no universal language package manager | Embedded, systems, and compiler work |
| COBOL | Compiler/vendor distribution and its supported build tooling | Compiler-specific project configuration | Existing business systems and mainframe-related work |
| SQL | Database engine, client, and migration tool are separate choices | Migration files and database-specific configuration | Data storage, queries, reporting, migrations |
| Solidity | Solidity toolchain such as Foundry or Hardhat; JavaScript package manager may manage project plugins | Toolchain-specific configuration and lockfile | Smart-contract development and testing |
| WebAssembly | Toolchain follows the source language; runtime and target are separate | Source-language manifest plus WebAssembly target configuration | Portable modules, browser and server runtimes |
| Zig | Zig compiler and its built-in package/build workflow | `build.zig` and `build.zig.zon` | Systems programming and native toolchains |
| Mojo | Use the current official toolchain and package workflow | Follow current Mojo project documentation | Emerging Python-adjacent systems and AI compute work |

For focused runtime setup and first programs, use the [language catalog](../languages/README.md). For application frameworks, see [framework selection](../frameworks/README.md).

## Make installs reproducible

1. Choose a supported runtime version and record it in a project-level tool-version file or manager configuration.
2. Declare direct dependencies in the project's manifest, not in an undocumented global install.
3. Commit the lockfile when the package manager supports one. Use the same package manager consistently; do not generate one lockfile and install from a different one.
4. Use the package manager's reproducible/CI install mode, then run tests and builds.
5. Update dependencies in reviewed changes; check release notes, license, platform support, and known vulnerabilities.
6. For containers, treat the image base, OS packages, and application packages as separate dependency layers. Keep secrets out of images and build context.

Package registries are supply-chain inputs. Prefer trusted registries, review dependency names and maintainer activity, pin or constrain versions deliberately, and use dependency-scanning guidance from [Security](../security/README.md).

## Official starting points

- [npm](https://docs.npmjs.com/), [pnpm](https://pnpm.io/), [Yarn](https://yarnpkg.com/)
- [Python packaging](https://packaging.python.org/), [uv](https://docs.astral.sh/uv/)
- [Cargo](https://doc.rust-lang.org/cargo/), [Go modules](https://go.dev/ref/mod)
- [Maven](https://maven.apache.org/guides/), [Gradle](https://docs.gradle.org/)
- [NuGet](https://learn.microsoft.com/nuget/), [Composer](https://getcomposer.org/doc/)
- [Swift Package Manager](https://swift.org/documentation/package-manager/), [Dart Pub](https://dart.dev/tools/pub)
- [CMake](https://cmake.org/cmake/help/latest/), [vcpkg](https://learn.microsoft.com/vcpkg/)
- [Julia Pkg](https://pkgdocs.julialang.org/), [R renv](https://rstudio.github.io/renv/)
