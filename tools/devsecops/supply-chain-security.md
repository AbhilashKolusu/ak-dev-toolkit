# Supply Chain Security

**Category:** [DevSecOps index](README.md)

SLSA (Supply chain Levels for Software Artifacts) is a framework for securing the software supply chain.

```bash
## Generate SBOM (Software Bill of Materials) with Syft
brew install syft

## Generate SBOM for local directory
syft . -o spdx-json=sbom.spdx.json
syft . -o cyclonedx-json=sbom.cyclonedx.json

## Generate SBOM for Docker image
syft your-image:tag -o spdx-json=image-sbom.spdx.json

## Scan SBOM for vulnerabilities with Grype
brew install grype
grype sbom:sbom.spdx.json
grype your-image:tag --fail-on high
```

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Source["Source and dependencies"]
    Topic["Supply Chain Security"]
    Policy["Security controls"]
    Review["Findings and review"]
    Release["Approved release"]
    Source -->|"is checked by"| Topic
    Topic -->|"enforces"| Policy
    Policy -->|"produces"| Review
    Review -->|"gates"| Release
```
