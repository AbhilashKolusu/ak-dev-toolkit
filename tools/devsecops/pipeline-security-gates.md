# Pipeline Security Gates

**Category:** [DevSecOps index](README.md)

```mermaid
flowchart LR
    Push[Code change] --> Precommit[Local checks: secrets · lint]
    Precommit --> CI[CI: SAST · dependencies · IaC]
    CI --> Build[Build artifact + SBOM]
    Build --> Image[Container scan + signing]
    Image --> Policy[Deployment policy + least privilege]
    Policy --> Runtime[Runtime monitoring + patching]
    Runtime --> Feedback[Findings triage and remediation]
    Feedback --> Push
```
