# DevSecOps — Security in the Delivery Lifecycle

> Integrate security at every stage of the development lifecycle, not just at the end.
>
> Use these checks on systems and repositories you own or are authorized to assess. Tool behavior, rules, and licensing vary; review current official docs and tune checks to your threat model.

## Individual guides

| Guide | Contents |
|---|---|
| [DevSecOps Maturity Model](devsecops-maturity-model.md) | Assess delivery controls and prioritize improvements by risk and capacity. |
| [Pipeline Security Gates](pipeline-security-gates.md) | Add proportionate, reviewable checks to CI/CD workflows. |
| [Supply Chain Security](supply-chain-security.md) | Improve dependency provenance, artifact integrity, and release confidence. |
| [Sign Images with Cosign (Sigstore)](sign-images-with-cosign-sigstore.md) | Sign and verify container artifacts in a controlled release process. |
| [Container Security](container-security.md) | Reduce image and runtime risk before deployment. |
| [Hadolint — Dockerfile Best Practices](hadolint-dockerfile-best-practices.md) | Lint Dockerfiles for maintainability and common configuration problems. |
| [SAST — Static Analysis](sast-static-analysis.md) | Find code patterns for review before changes reach production. |
| [Secret Scanning](secret-scanning.md) | Detect exposed credentials and follow a safe rotation/response process. |
| [Kubernetes Security](kubernetes-security.md) | Apply identity, workload, network, and configuration controls to clusters. |
| [IaC Security](iac-security.md) | Review infrastructure definitions before they create cloud resources. |
| [Automation references](automation.md) | Accurate inventory of documented workflows and assets; documentation is not executable automation. |
| [Security pipeline reference](security-pipeline.md) | Design considerations for defensive CI security checks. |

Install scanners as CI tools or project development dependencies according to their official instructions. Keep findings actionable, assign ownership, and avoid treating a scanner's output as a complete security assessment.

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Source["Source and dependencies"]
    Topic["DevSecOps - Security in the Delivery Lifec"]
    Policy["Security controls"]
    Review["Findings and review"]
    Release["Approved release"]
    Source -->|"is checked by"| Topic
    Topic -->|"enforces"| Policy
    Policy -->|"produces"| Review
    Review -->|"gates"| Release
```
