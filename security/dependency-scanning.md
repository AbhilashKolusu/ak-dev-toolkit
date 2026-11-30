# Dependency Scanning

Dependency scanning compares project packages or built artifacts with vulnerability and policy data. It supports remediation; it does not prove that an application is secure.

## Use cases

- Check direct and transitive application dependencies during development and CI.
- Identify vulnerable operating-system packages in container images.
- Prioritize fixes using the affected version, reachability, exploitability, and deployment context.
- Produce reviewable dependency reports for release and compliance workflows.

## Start with the project's package ecosystem

| Ecosystem | Safe starting check |
|---|---|
| Node.js | `npm audit` or the equivalent command for the project's chosen npm-compatible manager |
| Python | `pip-audit` against the project's environment or requirements file |
| Rust | `cargo audit` using the committed Cargo lockfile |
| Go | `govulncheck ./...` from the module root |
| .NET | `dotnet list package --vulnerable --include-transitive` |
| Container image | Trivy or Docker Scout against an image you own or are authorized to assess |

Install scanning tools in a project development environment or CI image, not as undocumented global dependencies. See [Package Management and Toolchains](../docs/package-management-and-toolchains.md) for ecosystem-specific setup.

## Practical workflow

1. Commit the dependency manifest and lockfile.
2. Scan on a scheduled cadence and during pull requests.
3. Review the affected package and dependency path before changing versions.
4. Update through the project package manager; run tests and review release notes.
5. Record exceptions with an owner, rationale, and review date.

Avoid applying automated upgrades blindly: a scanner can report an issue that is not reachable, and a broad update can introduce breaking changes. Conversely, a clean report is not a substitute for secure design and code review.

## Platform and tool notes

The package scan usually runs on macOS, Linux, or Windows CI, while container-image scanning depends on the image format and scanner support. Pin the scanner version in CI where reproducibility matters and follow its official installation instructions.

## Sources

- [GitHub dependency review](https://docs.github.com/code-security/supply-chain-security/understanding-your-software-supply-chain/about-dependency-review)
- [pip-audit](https://github.com/pypa/pip-audit)
- [RustSec / cargo-audit](https://rustsec.org/)
- [Go vulnerability management](https://go.dev/doc/security/vuln/)
- [Trivy](https://trivy.dev/)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Dev["Developer and source"]
    Topic["Dependency Scanning"]
    Controls["Security controls"]
    Ci["CI review"]
    Release["Approved release"]
    Dev -->|"adopts"| Topic
    Topic -->|"configures"| Controls
    Controls -->|"runs in"| Ci
    Ci -->|"gates"| Release
```
