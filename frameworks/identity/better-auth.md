# Better Auth

> TypeScript authentication framework for web applications.

**Category:** [Identity index](README.md)

## When it fits

- The application is TypeScript-based and needs application-managed authentication features.
- The team prefers a code-oriented integration over operating a separate identity service.

## Trade-offs to evaluate

- Check database adapters, framework integrations, and feature maturity for the required flows.
- Review session security, account recovery, MFA, and rate-limiting requirements.
- Use an external identity provider when centralized identity governance is required.

## Start here

- [Better Auth documentation](https://www.better-auth.com/docs)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["User or workload"]
    App["Application"]
    Topic["Better Auth"]
    Token["Scoped identity token"]
    Api["Protected API"]
    User -->|"accesses"| App
    App -->|"integrates"| Topic
    Topic -->|"obtains"| Token
    Token -->|"authorizes"| Api
```
