# Compliance Checklist

**Category:** [Security index](README.md)

## Per Repository

- [ ] `.gitignore` covers `.env`, secrets, OS files
- [ ] Branch protection enabled on `main`
- [ ] Dependabot alerts enabled
- [ ] Secret scanning enabled (GitHub Advanced Security)
- [ ] `pre-commit` hooks installed with secret scanning
- [ ] No secrets in git history (check with `gitleaks`)
- [ ] All contributors using 2FA
- [ ] Third-party dependencies audited (`npm audit` / `safety check`)
- [ ] Docker images scanned (`trivy`)

## For Production Apps

- [ ] Secrets stored in vault (Vault / Doppler / AWS Secrets Manager)
- [ ] Environment variables injected at runtime, not baked into images
- [ ] Least-privilege IAM roles for cloud resources
- [ ] TLS/HTTPS enforced everywhere
- [ ] Rate limiting on all public APIs
- [ ] Input validation + parameterized queries (prevent SQLi/XSS)
- [ ] Audit logging enabled
- [ ] Incident response runbook documented

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Dev["Developer and source"]
    Topic["Compliance Checklist"]
    Controls["Security controls"]
    Ci["CI review"]
    Release["Approved release"]
    Dev -->|"adopts"| Topic
    Topic -->|"configures"| Controls
    Controls -->|"runs in"| Ci
    Ci -->|"gates"| Release
```
