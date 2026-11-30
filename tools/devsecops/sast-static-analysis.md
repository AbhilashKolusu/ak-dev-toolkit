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
