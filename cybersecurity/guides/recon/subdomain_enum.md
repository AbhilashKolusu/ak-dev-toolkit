# Owned-Domain Asset Inventory

**Status:** Documentation only. The former multi-tool subdomain enumeration script has been removed; no enumeration commands are provided.

Maintain domain and certificate inventories through your DNS provider, cloud account, certificate-management platform, and approved asset records. Restrict changes to authorized administrators and investigate unknown assets through the responsible owner.

Do not enumerate domains belonging to other organizations. Publicly visible DNS and certificate data does not grant authorization to probe discovered hosts.

## Inventory lifecycle

```mermaid
flowchart LR
    DomainOwner["Domain owner"]
    Sources["DNS and certificate records"]
    Reconcile["Reconcile owned assets"]
    Assign["Assign each asset"]
    Review["Review changes"]
    DomainOwner --> Sources --> Reconcile --> Assign --> Review
```
