# Secret Scanning

**Category:** [Security index](README.md)

```bash
## gitleaks — scan git history for secrets
brew install gitleaks
gitleaks detect --source=. --verbose

## git-secrets — prevent committing secrets
brew install git-secrets
git secrets --install
git secrets --register-aws

## trufflehog — deep secret scanning
pip install trufflehog
trufflehog git file://. --only-verified
```
