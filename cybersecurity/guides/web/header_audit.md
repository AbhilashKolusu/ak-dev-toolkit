# HTTP Security Header Review

**Status:** Documentation only. The former header-audit script has been removed; no URL-checking command is provided.

Review browser-facing security headers against the application's threat model and current platform guidance. Test changes in staging, account for content and identity-provider integrations, and check browser behavior before rollout; an overly restrictive policy can break legitimate functionality.

Use the platform's approved observability and deployment process. Do not submit internal URLs or response headers to public testing services without permission.

## Review flow

```mermaid
flowchart LR
    App["Application owner"]
    Policy["Choose policy for app behavior"]
    Stage["Test in staging"]
    Observe["Review browser and service telemetry"]
    Deploy["Approve production change"]
    App --> Policy --> Stage --> Observe --> Deploy
```
