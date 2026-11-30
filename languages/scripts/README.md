# Language and Scripting Utilities

This directory is the canonical home for reusable language and shell helpers maintained by the toolkit.

| Script | Purpose |
|---|---|
| [check-env.sh](check-env.sh) | Check common developer tools, language runtimes, and environment setup |

Keep application- or domain-specific automation with its owning documentation. Language examples and setup instructions live in the parent [language catalog](../README.md).

## Conventions

- Add a clear shebang and document supported operating systems and usage.
- Prefer safe defaults, explicit errors, and quoted paths and arguments.
- Run shell scripts through ShellCheck and format with shfmt when available.
- Do not put credentials in scripts; read them from an approved secret store or environment.

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Author["Developer"]
    Source["Source files"]
    Topic["Language and Scripting Utilities"]
    Deps["Project packages and tools"]
    Target["Program library or runtime"]
    Author -->|"writes"| Source
    Source -->|"uses"| Topic
    Topic -->|"combines with"| Deps
    Deps -->|"builds or runs"| Target
```
