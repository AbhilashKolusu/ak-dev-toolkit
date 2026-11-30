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
