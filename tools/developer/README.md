# Developer Tools Central Index

Editor, source control, and daily workflow references.

## Directory overview

- [Git](git/README.md) - Version control and collaboration.
- [VS Code](vscode/README.md) - Editor setup and extensions.
- [Shell setup](../../setup/shell/README.md) - Terminal and command-line environment.
- [Developer tools index](../README.md) - CI/CD, AI, platform engineering, and observability.

## Documentation checks

Run the repository's dependency-free Markdown checks from the repository root:

```bash
python3 tools/developer/validate_docs.py
```

The checker verifies that every Markdown file has a Mermaid diagram, local inline links resolve, and fenced code blocks are balanced.

## A repeatable daily workflow

```mermaid
flowchart LR
    Setup[Project setup + editor] --> Branch[Focused Git branch]
    Branch --> Code[Implement small change]
    Code --> Check[Format · lint · test]
    Check --> Review[Review diff and security]
    Review --> PR[Pull request]
    PR --> CI[Automated checks]
    CI --> Merge[Merge and document]
```

## Getting started

1. Configure your identity and branching conventions using the [Git guide](git/README.md).
2. Set up the shell and runtime from [`setup/`](../../setup/README.md).
3. Configure the editor using the [VS Code guide](vscode/README.md).
4. Prefer repository-local tools and scripts so the team can reproduce the workflow.

For macOS, examples include `brew install git gh ripgrep fd fzf`; install only the tools needed for your project and review Homebrew's current package metadata.
