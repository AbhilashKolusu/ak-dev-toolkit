# Auth.js

> Authentication library and provider integrations for JavaScript applications.

**Category:** [Identity index](README.md)

## When it fits

- A JavaScript application needs established sign-in flows and provider integrations.
- The team wants authentication integrated with its framework and application deployment.

## Trade-offs to evaluate

- Verify the supported framework adapter and current migration guidance.
- Configure secure cookie, callback URL, session, and CSRF behavior for the deployment.
- Plan account linking and authorization separately from sign-in.

## Start here

- [Auth.js documentation](https://authjs.dev/)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["User or workload"]
    App["Application"]
    Topic["Auth.js"]
    Token["Scoped identity token"]
    Api["Protected API"]
    User -->|"accesses"| App
    App -->|"integrates"| Topic
    Topic -->|"obtains"| Token
    Token -->|"authorizes"| Api
```
