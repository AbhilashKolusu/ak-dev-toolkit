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
