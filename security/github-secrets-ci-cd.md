# GitHub Secrets (CI/CD)

**Category:** [Security index](README.md)

```
Repository → Settings → Secrets and variables → Actions
→ New repository secret
```

Reference in workflow:
```yaml
env:
  API_KEY: ${{ secrets.API_KEY }}
```
