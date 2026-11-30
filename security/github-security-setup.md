# GitHub Security Setup

**Category:** [Security index](README.md)

## Two-Factor Authentication (2FA)
1. GitHub → Settings → Security → Enable 2FA
2. Use an authenticator app (1Password, Authy, or hardware key)
3. Save backup codes securely

## Dependabot Alerts
1. Repository → Settings → Security & analysis
2. Enable Dependabot alerts
3. Enable Dependabot security updates
4. Enable secret scanning

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Dev["Developer and source"]
    Topic["GitHub Security Setup"]
    Controls["Security controls"]
    Ci["CI review"]
    Release["Approved release"]
    Dev -->|"adopts"| Topic
    Topic -->|"configures"| Controls
    Controls -->|"runs in"| Ci
    Ci -->|"gates"| Release
```
