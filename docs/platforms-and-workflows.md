# Development Platforms and Workflows

The platform you develop on, the platform you build for, and the platform that runs your application can be different. Choose toolchains based on the target and team workflow, not only the laptop operating system.

## Platform map

| Platform | Common development use | Package/tool starting point | Important constraint |
|---|---|---|---|
| macOS | Web, backend, mobile, and cloud development | Homebrew, Xcode, a project runtime manager | Apple signing and simulator workflows require supported Apple hardware and Xcode. |
| Windows | .NET, Windows desktop, PowerShell, web development | WinGet, Visual Studio, PowerShell | Use WSL2 when a project depends on a Linux-first toolchain; avoid splitting one checkout across Windows and WSL filesystems without understanding performance and path differences. |
| Linux | Servers, containers, cloud, native development | Distribution package manager and language tool managers | Package names, release cadence, service managers, and system libraries vary by distribution. |
| WSL2 | Linux development on a Windows workstation | Linux package managers inside the chosen distribution | Treat it as a Linux environment; install project dependencies inside WSL rather than mixing Windows and Linux paths. |
| Containers | Repeatable local services, CI jobs, and application packaging | Docker/Podman and OCI images | Containers share the host kernel model; they are not full virtual machines. Persistent data needs explicit volumes or external storage. |
| iOS / iPadOS / macOS targets | Native Apple applications | Xcode, Swift toolchain, Swift Package Manager | Signing, simulator, and release workflows are governed by Apple's platform requirements. |
| Android targets | Native and cross-platform mobile applications | Android Studio/SDK plus Kotlin, Java, Dart, or JavaScript tooling | Emulator and device SDK versions must match the framework's support matrix. |
| Browser / edge runtimes | Web UI and selected server workloads | Browser build tools and the target provider's runtime SDK | Node APIs, filesystem access, native modules, and execution limits differ across runtimes. |
| Cloud / managed services | Hosting, managed databases, queues, and AI services | Provider CLI/SDK plus infrastructure-as-code tools | Local credentials and cloud resources have cost, permission, and data-boundary implications. |

## A portable delivery path

```mermaid
flowchart LR
    Dev[Developer host] --> Versions[Project-pinned runtimes]
    Versions --> Deps[Manifest + lockfile]
    Deps --> Checks[Lint · test · build]
    Checks --> Artifact[Portable artifact or OCI image]
    Artifact --> Target[Browser · mobile · server · cloud]
    Target --> Observe[Logs · metrics · traces]
```

The [setup index](../setup/README.md) has operating-system guides. Use the [package and toolchain guide](package-management-and-toolchains.md) to understand which manager owns each dependency, and the [container guide](../containers/docker/README.md) for image-based workflows.

## Practical cross-platform rules

- Keep project files, manifests, lockfiles, scripts, and documentation in version control; do not depend on one person's global package state.
- Use the framework's documented target matrix before choosing a runtime or native plugin.
- Prefer project-local dependencies. If a global CLI is required, document how it is installed and which version is supported.
- Use consistent path and filename conventions. Avoid platform-reserved characters, case-only filename differences, and assumptions about shell syntax.
- Test the actual target: browser, mobile simulator/device, container image, or cloud runtime. A successful build on one laptop is not proof of portability.
- For secrets, use local secret storage or the platform's secret manager; do not put credentials in manifests, images, or example commands.
- Separate local development conveniences from production configuration. A container running on a laptop is not automatically production-ready.

## Choosing the right environment

| Goal | Practical starting point |
|---|---|
| Learn a language or framework | Follow its guide in [Languages](../languages/README.md) or [Frameworks](../frameworks/README.md), then install the toolchain for the target OS. |
| Build a web service | Use the team's supported host OS, project-local package manager, automated tests, and a container only when it improves reproducibility or deployment. |
| Build an Apple-native app | Use macOS with current supported Xcode and Apple's simulator/signing tools. |
| Build Android apps | Install Android Studio/SDK and use the framework's current emulator and device requirements. |
| Develop Linux-first software on Windows | Use WSL2 or a Linux container; keep the repository and toolchain in the same environment. |
| Deploy to cloud | Use an approved cloud CLI, least-privilege credentials, and infrastructure-as-code; verify region, cost, and quota first. |
