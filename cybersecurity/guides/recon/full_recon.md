# Asset Discovery Planning

**Status:** Documentation only. The former broad discovery pipeline has been removed; no multi-tool reconnaissance workflow is provided.

Build an inventory from authoritative sources such as cloud asset management, DNS administration, endpoint management, and approved CMDB records. Set a clear owner, scope, and data-retention policy before reconciling records.

Active discovery can generate traffic, expose sensitive metadata, or affect services. Use only a written authorization that names the exact assets, methods, time window, and stop conditions. Never treat a public domain or IP range as permission to test it.

## Inventory flow

```mermaid
flowchart LR
    Owner["Asset owner"]
    Sources["Authoritative inventory sources"]
    Scope["Written scope"]
    Reconcile["Reconcile approved records"]
    Review["Owner review"]
    Owner --> Sources --> Scope --> Reconcile --> Review
```
