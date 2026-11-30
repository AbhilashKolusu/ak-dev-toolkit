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

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Source["Source and dependencies"]
    Topic["Hadolint - Dockerfile Best Practices"]
    Policy["Security controls"]
    Review["Findings and review"]
    Release["Approved release"]
    Source -->|"is checked by"| Topic
    Topic -->|"enforces"| Policy
    Policy -->|"produces"| Review
    Review -->|"gates"| Release
```
