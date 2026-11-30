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
