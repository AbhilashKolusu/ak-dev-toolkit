# SAST — Static Analysis

**Category:** [DevSecOps index](README.md)

```bash
## Semgrep — fast, OSS SAST
pip install semgrep

## Run security audit rules
semgrep --config p/security-audit .
semgrep --config p/owasp-top-ten .
semgrep --config p/python .
semgrep --config p/javascript .
semgrep --config p/secrets .

## Custom rules
semgrep --config semgrep-rules/ .

## Output as SARIF for GitHub
semgrep --config p/security-audit --sarif > semgrep.sarif
```

```bash
## Bandit — Python-specific SAST
pip install bandit

## Scan Python code
bandit -r . -f json -o bandit-report.json
bandit -r . -ll  # Only high severity

## Key checks:
## B101: assert statements in production code
## B102: exec usage
## B105/B106: hardcoded passwords
## B201: Flask debug mode
## B301: pickle deserialization
## B601/B602: shell injection
```

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Source["Source and dependencies"]
    Topic["SAST - Static Analysis"]
    Policy["Security controls"]
    Review["Findings and review"]
    Release["Approved release"]
    Source -->|"is checked by"| Topic
    Topic -->|"enforces"| Policy
    Policy -->|"produces"| Review
    Review -->|"gates"| Release
```
