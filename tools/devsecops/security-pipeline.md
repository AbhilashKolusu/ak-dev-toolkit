# Security Pipeline Reference

**Status:** Documentation only. The former `security_pipeline.sh` implementation has been removed. This page describes a defensive pipeline design; it is not an executable scanner or a certification of a repository.

## Suggested control areas

Select maintained tools that match your languages, build system, threat model, and CI platform. Common control areas include:

| Control | Purpose | Guide |
|---|---|---|
| Secret detection | Catch accidental credentials before release; rotate any exposed secret. | [Secret scanning](secret-scanning.md) |
| Static analysis | Surface code patterns that need review. | [SAST](sast-static-analysis.md) |
| Dependency review | Identify vulnerable or unsupported dependencies. | [Supply-chain security](supply-chain-security.md) |
| Infrastructure policy | Review IaC before provisioning. | [IaC security](iac-security.md) |
| Container checks | Review image contents and container configuration. | [Container security](container-security.md) |

Pin tool versions in the CI configuration, scope permissions to the minimum required, protect scan artifacts, and assign an owner to each finding. Test policy changes against representative repositories before making them release blockers.

## Important limitations

Scanners can miss issues, report false positives, or fail without producing a trustworthy result. A green check is not proof of security. Preserve tool errors in CI, distinguish “not run” from “passed,” and include human review and remediation ownership.

## Pipeline flow

```mermaid
flowchart LR
    Change["Reviewed source change"]
    Checks["Scoped security checks"]
    Findings["Protected findings"]
    Owner["Assigned owner"]
    Release["Approved release decision"]
    Change --> Checks --> Findings --> Owner --> Release
```
