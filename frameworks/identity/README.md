# Identity and Authentication

Choose between application-level authentication libraries and a dedicated identity provider.

| Guide | Primary fit |
|---|---|
| [Auth.js](authjs.md) | Authentication integrations for JavaScript web applications |
| [Better Auth](better-auth.md) | TypeScript-first authentication for web applications |
| [Keycloak](keycloak.md) | Self-managed identity and access management |

```mermaid
flowchart LR
    App[Application] --> Choice{Identity ownership}
    Choice -->|Application-integrated library| Auth[Auth.js or Better Auth]
    Choice -->|Central identity provider| IdP[Keycloak or managed IdP]
    Auth --> Policy[Session, MFA, authorization, audit]
    IdP --> Policy
```

Do not treat authentication as authorization. Define session lifetime, account recovery, MFA, role policy, audit, and secret rotation before production.
