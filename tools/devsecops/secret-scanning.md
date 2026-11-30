# Secret Scanning

**Category:** [DevSecOps index](README.md)

```bash
## Gitleaks — scan for secrets in git history
brew install gitleaks

## Scan entire repo (including history)
gitleaks detect --source . --verbose

## Scan staged changes (pre-commit hook)
gitleaks protect --staged

## Scan specific branch
gitleaks detect --source . --log-opts "main..HEAD"

## Custom config for allowlists
gitleaks detect --config .gitleaks.toml

## TruffleHog — more comprehensive, checks entropy
pip install trufflesecurity
trufflehog git file://. --only-verified
trufflehog github --org=your-org --only-verified
```
