# Code Analysis

**Category:** [Security index](README.md)

| Tool | Purpose | Setup |
|---|---|---|
| SonarQube | Code quality + security scan | `docker run -p 9000:9000 sonarqube` |
| Semgrep | Static analysis, SAST | `pip install semgrep && semgrep --config auto .` |
| CodeQL | GitHub-native deep analysis | Enabled via GitHub Advanced Security |
| Bandit | Python security linter | `pip install bandit && bandit -r .` |
| ESLint security | JS/TS security rules | `npm install eslint-plugin-security` |

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Dev["Developer and source"]
    Topic["Code Analysis"]
    Controls["Security controls"]
    Ci["CI review"]
    Release["Approved release"]
    Dev -->|"adopts"| Topic
    Topic -->|"configures"| Controls
    Controls -->|"runs in"| Ci
    Ci -->|"gates"| Release
```
