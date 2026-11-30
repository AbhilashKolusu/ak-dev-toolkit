# Branch Protection

**Category:** [Security index](README.md)

Recommended settings for `main` branch:

1. Repository → Settings → Branches → Add rule
2. Apply to: `main`
3. Enable:
   - Require pull request reviews before merging (1 reviewer min)
   - Require status checks to pass before merging
   - Require branches to be up to date before merging
   - Restrict who can push to matching branches
   - Do not allow bypassing the above settings

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Dev["Developer and source"]
    Topic["Branch Protection"]
    Controls["Security controls"]
    Ci["CI review"]
    Release["Approved release"]
    Dev -->|"adopts"| Topic
    Topic -->|"configures"| Controls
    Controls -->|"runs in"| Ci
    Ci -->|"gates"| Release
```
