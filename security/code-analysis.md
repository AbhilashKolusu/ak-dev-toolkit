# Code Analysis

**Category:** [Security index](README.md)

| Tool | Purpose | Setup |
|---|---|---|
| SonarQube | Code quality + security scan | `docker run -p 9000:9000 sonarqube` |
| Semgrep | Static analysis, SAST | `pip install semgrep && semgrep --config auto .` |
| CodeQL | GitHub-native deep analysis | Enabled via GitHub Advanced Security |
| Bandit | Python security linter | `pip install bandit && bandit -r .` |
| ESLint security | JS/TS security rules | `npm install eslint-plugin-security` |
