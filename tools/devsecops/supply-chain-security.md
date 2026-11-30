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
