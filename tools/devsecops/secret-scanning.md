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

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Source["Source and dependencies"]
    Topic["Secret Scanning"]
    Policy["Security controls"]
    Review["Findings and review"]
    Release["Approved release"]
    Source -->|"is checked by"| Topic
    Topic -->|"enforces"| Policy
    Policy -->|"produces"| Review
    Review -->|"gates"| Release
```
