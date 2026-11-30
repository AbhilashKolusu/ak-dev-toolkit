# Security & Compliance

A defensive reference for secure development, secret management, dependency hygiene, and compliance. Use these practices in systems and repositories you own or are authorized to administer.

```mermaid
flowchart LR
    Code[Source + dependencies] --> Review[Code and dependency checks]
    Review --> Build[Protected build pipeline]
    Build --> Artifact[Verified artifact]
    Artifact --> Deploy[Least-privilege deployment]
    Deploy --> Observe[Monitor and respond]
    Observe --> Improve[Review controls and incidents]
    Improve --> Code
```

These controls are commonly used in application delivery, cloud operations, and regulated environments. Begin with secrets and dependency hygiene; add specialized tools only when they address a defined risk and can be maintained. For tool installation by OS and ecosystem, see [Package Management and Toolchains](../docs/package-management-and-toolchains.md).

---

## Individual guides

| Guide | Contents |
|---|---|
| [GitHub Security Setup](github-security-setup.md) | Repository settings, access controls, and security features. |
| [SSH Keys](ssh-keys.md) | Secure key creation, storage, and rotation for developer access. |
| [.env files — never commit](env-files-never-commit.md) | Keep local configuration and secrets out of version control. |
| [GitHub Secrets (CI/CD)](github-secrets-ci-cd.md) | Supply workflow secrets through protected GitHub settings. |
| [HashiCorp Vault (production secrets)](hashicorp-vault-production-secrets.md) | Centralized secret storage and runtime access patterns. |
| [Doppler (SaaS secret management)](doppler-saas-secret-management.md) | Managed configuration and secrets for local and deployed apps. |
| [Branch Protection](branch-protection.md) | Require reviews and checks before important branches change. |
| [Code Analysis](code-analysis.md) | Static analysis and code-quality checks in the development lifecycle. |
| [Dependency Scanning](dependency-scanning.md) | Identify and review known vulnerable dependencies. |
| [Secret Scanning](secret-scanning.md) | Detect accidentally committed credentials and respond safely. |
| [Container Security](container-security.md) | Reduce image and runtime risk in container workflows. |
| [Pre-commit Security Hooks](pre-commit-security-hooks.md) | Catch common issues before changes are committed. |
| [Compliance Checklist](compliance-checklist.md) | Organize evidence and recurring control reviews. |
