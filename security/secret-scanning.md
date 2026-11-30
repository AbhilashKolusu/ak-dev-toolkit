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

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Dev["Developer and source"]
    Topic["Secret Scanning"]
    Controls["Security controls"]
    Ci["CI review"]
    Release["Approved release"]
    Dev -->|"adopts"| Topic
    Topic -->|"configures"| Controls
    Controls -->|"runs in"| Ci
    Ci -->|"gates"| Release
```
