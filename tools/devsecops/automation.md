# DevSecOps Automation References

This index describes documented workflows and assets that are actually present in this repository. A documentation page is not an executable automation.

| Resource | Type | Purpose |
|---|---|---|
| [Security pipeline reference](security-pipeline.md) | Markdown guide | Plan scoped, defensive CI security checks. |
| [DevSecOps guides](README.md) | Documentation | Browse security controls by topic. |

There is no checked-in shell-based security pipeline, SBOM signing tool, vulnerability report generator, or repository-wide secret-audit utility. Select and configure maintained products using their official instructions and your CI platform's supported workflow.

## Documentation lifecycle

```mermaid
flowchart LR
    Control["Security requirement"]
    Guide["Choose a documented control"]
    Tool["Configure maintained CI product"]
    Review["Review findings and failures"]
    Owner["Assign remediation owner"]
    Control --> Guide --> Tool --> Review --> Owner
```
