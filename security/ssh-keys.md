# SSH Keys

**Category:** [Security index](README.md)

```bash
## Generate key (Ed25519 is preferred over RSA)
ssh-keygen -t ed25519 -C "you@example.com"

## Add to SSH agent
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519

## Copy public key
pbcopy < ~/.ssh/id_ed25519.pub

## Test connection
ssh -T git@github.com
```

Add the public key in GitHub → Settings → SSH and GPG keys.

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Dev["Developer and source"]
    Topic["SSH Keys"]
    Controls["Security controls"]
    Ci["CI review"]
    Release["Approved release"]
    Dev -->|"adopts"| Topic
    Topic -->|"configures"| Controls
    Controls -->|"runs in"| Ci
    Ci -->|"gates"| Release
```
