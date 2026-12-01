# SSH Hardening

**Status:** Documentation only. The former SSH-hardening script has been removed; this page does not change host configuration.

## Safe change planning

SSH changes can lock out administrators or interrupt automation. Before changing a server, identify its owner, confirm a separate recovery path, review the host vendor's current guidance, and schedule an approved maintenance window. Test proposed changes in a representative non-production environment first.

Use the operating system's supported SSH configuration and validation procedures. Apply the smallest policy change, preserve a rollback route, and verify both interactive and automation access before closing the session.

Do not copy configuration fragments from unreviewed sources into production. See [SSH keys](../../../security/ssh-keys.md) for key-handling practices.

## Change lifecycle

```mermaid
flowchart LR
    Owner["Confirm owner and access"]
    Plan["Review vendor guidance"]
    Test["Test outside production"]
    Apply["Approved maintenance change"]
    Verify["Verify access and rollback"]
    Owner --> Plan --> Test --> Apply --> Verify
```
