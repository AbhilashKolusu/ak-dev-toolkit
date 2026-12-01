# Password Hash Recovery

**Status:** Documentation only. The former multi-tool hash-cracking helper has been removed; no cracking commands, wordlists, or hash recipes are provided.

Access to a hash does not establish authorization to recover the password. For legitimate account recovery, use the service's supported reset process. For an approved internal audit, obtain written scope and data-owner approval, use synthetic or explicitly authorized samples, and keep results under restricted access.

Do not upload hashes to public lookup sites or place them in tickets, logs, or repositories. Prefer an identity-provider password audit and policy review that minimizes exposure of credential material.

## Recovery decision

```mermaid
flowchart LR
    Need["Account or audit need"]
    Reset["Use supported account recovery"]
    Approval["For audit, obtain written approval"]
    Minimize["Use minimum authorized data"]
    Protect["Restrict and dispose of results"]
    Need --> Reset
    Need --> Approval --> Minimize --> Protect
```
