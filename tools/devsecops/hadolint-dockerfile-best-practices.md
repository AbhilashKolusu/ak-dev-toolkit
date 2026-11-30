# Hadolint — Dockerfile Best Practices

**Category:** [DevSecOps index](README.md)

```bash
## Install
brew install hadolint

## Lint Dockerfile
hadolint Dockerfile

## In CI
docker run --rm -i hadolint/hadolint < Dockerfile

## Common issues it catches:
## DL3007: Using :latest tag — use specific version
## DL3008: Pin apt-get versions
## DL3013: Pin pip versions
## DL3025: Use JSON notation for CMD/ENTRYPOINT
## DL3045: COPY to absolute destination
```
