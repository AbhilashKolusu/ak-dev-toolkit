# Web Application Assessment Planning

**Status:** Documentation only. The former multi-tool web scanning script has been removed; this page does not provide scan recipes or payloads.

Start with a defined security objective, written authorization, a test environment, named application owners, and a plan for handling unexpected data or service impact. Prefer code review, dependency analysis, and staging validation for routine development feedback.

External scanners can create load, alter state, or expose sensitive responses. Use only organization-approved tooling, restrict access to results, and review findings with the application owner before remediation.

See the [DevSecOps guides](../../../tools/devsecops/README.md) for defensive pipeline controls.

## Assessment lifecycle

```mermaid
flowchart LR
    Objective["Define objective"]
    Approval["Approve scope and owners"]
    Stage["Use a controlled environment"]
    Review["Review findings"]
    Remediate["Track fixes and retest"]
    Objective --> Approval --> Stage --> Review --> Remediate
```
