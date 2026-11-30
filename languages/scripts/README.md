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
