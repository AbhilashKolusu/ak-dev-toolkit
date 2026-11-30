# Sign Images with Cosign (Sigstore)

**Category:** [DevSecOps index](README.md)

```bash
## Install cosign
brew install cosign

## Generate key pair
cosign generate-key-pair

## Sign an image (keyless with OIDC in CI)
cosign sign --yes ghcr.io/your-org/your-image:latest

## Verify signature
cosign verify --certificate-identity-regexp="https://github.com/your-org" \
  --certificate-oidc-issuer="https://token.actions.githubusercontent.com" \
  ghcr.io/your-org/your-image:latest

## Sign with in-toto attestation (includes SBOM)
cosign attest --predicate sbom.spdx.json \
  --type spdxjson \
  ghcr.io/your-org/your-image:latest
```

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Source["Source and dependencies"]
    Topic["Sign Images with Cosign Sigstore"]
    Policy["Security controls"]
    Review["Findings and review"]
    Release["Approved release"]
    Source -->|"is checked by"| Topic
    Topic -->|"enforces"| Policy
    Policy -->|"produces"| Review
    Review -->|"gates"| Release
```
