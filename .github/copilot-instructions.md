---
description: "DevOps & Developer Toolkit Documentation Standards - Ensure comprehensive, up-to-date tool guides with analysis and proper organization"
applyTo: "**/*.md"
---

# AK Developer Toolkit Documentation Standards

## Core Principles
When working with DevOps and developer tool documentation in this repository:

### 1. Installation and Platform Coverage
- State the supported platforms and link to official install instructions for each.
- For software-product guides, use `docs/software-guide-template.md` and distinguish vendor-supported platforms from configurations actually verified in the guide.
- Include concrete commands only when the package source and command are verified; otherwise link to the vendor's current installation page.
- Explain when a platform needs a separate environment (for example, WSL2 or an Apple-only build toolchain).
- Include a safe verification step where practical.
- Prefer supported release channels and version managers over hard-coded "latest" versions.
- Label the operating system, shell, prerequisites, and privilege level for setup commands; explain commands that change system state.

### 2. Use, Ecosystem, and Evidence
- Explain the problem solved, common use cases, and where the technology is commonly used.
- Describe the package manager, manifest, lockfile, runtime, or plugin ecosystem that applies.
- Compare relevant alternatives, limitations, maturity, and integration points.
- Label adoption/trend statements with a source and date; do not present a survey as universal market share.
- Link to cross-cutting references in `docs/` instead of duplicating package and platform explanations.
- Add relevant limitations, support/maturity status, troubleshooting, and security, privacy, license, or cost notes; do not imply documentation checks certify product compatibility or safety.

### 3. Folder Organization
- Group related technologies under a clear category index; keep one focused Markdown guide per technology when useful.
- Keep one canonical guide per product and link to it from other relevant indexes instead of duplicating its setup instructions.
- Add an index to user-facing topic folders. Do not create a directory for every short reference.
- Keep code, configuration, and scripts beside the workflow that owns them.
- Use lowercase, hyphen-separated file names that work on macOS, Linux, and Windows.
- Before removing an executable during a documentation migration, add and review its replacement guide, update inbound links, and state clearly if functionality is being dropped.

### 4. Documentation Quality
- **Step-by-step guides** - break down complex setups into clear steps
- **Code examples** - include safe, scoped snippets and commands; label version-sensitive examples
- **Troubleshooting** - anticipate common issues and solutions
- **Links & references** - provide official docs and additional resources; keep local links valid
- Every Markdown guide must include at least one Mermaid architecture, relationship, or workflow diagram. Make it specific to the page; for reference topics without an application architecture, show how the language, tool, or process fits into a typical workflow.
- Put the diagram after the introductory overview when practical, or in a clearly labeled architecture section. Keep labels concise and describe when it is conceptual rather than a deployment blueprint.
- Run `make lint-docs` from the repository root to check diagram coverage, local Markdown links, and fenced code blocks.
- Keep secrets, live credentials, and sensitive customer data out of examples.
- Do not describe a script, configuration, or runnable demo as present unless it exists in the repository.

## Enforcement Level
This is a **strong preference** - suggest improvements for incomplete documentation but don't block creation. Flag missing elements like "Consider adding installation verification commands" or "This tool analysis could include integration examples".

## Cross-cutting references

- `docs/package-management-and-toolchains.md`
- `docs/platforms-and-workflows.md`
- `docs/technology-trends-2026.md`

## Examples to Follow
- `tools/devops/docker/README.md` - comprehensive with multi-stage builds, best practices
- `tools/devops/kubernetes/README.md` - covers installation, security, operations
- `tools/developer/git/README.md` - branching strategies, advanced commands

## When This Applies
- Creating new tool documentation
- Updating existing guides
- Reviewing PRs for documentation changes
- Any .md file in tools/, setup/, or documentation folders

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Request["Contributor request"]
    Rules["Repository instructions"]
    Change["Proposed change"]
    Checks["Automated checks"]
    Review["Human review"]
    Request -->|"uses"| Rules
    Rules -->|"guides"| Change
    Change -->|"runs through"| Checks
    Checks -->|"supports"| Review
```
