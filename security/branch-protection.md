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
