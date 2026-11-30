# Keycloak

> Open-source identity and access management server supporting common federation and authentication protocols.

**Category:** [Identity index](README.md)

## When it fits

- Multiple applications need centralized identity and organization-managed authentication.
- The team can operate, patch, back up, and monitor an identity service.

## Trade-offs to evaluate

- Plan high availability, upgrades, database recovery, and administrative access.
- Configure least-privilege clients, redirect URIs, and token lifetimes.
- Compare self-hosting effort with a managed identity provider.

## Start here

- [Keycloak documentation](https://www.keycloak.org/documentation)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["User or workload"]
    App["Application"]
    Topic["Keycloak"]
    Token["Scoped identity token"]
    Api["Protected API"]
    User -->|"accesses"| App
    App -->|"integrates"| Topic
    Topic -->|"obtains"| Token
    Token -->|"authorizes"| Api
```
