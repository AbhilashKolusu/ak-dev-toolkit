# Host Security Review

**Status:** Documentation only. The former system-audit script has been removed; no automated host audit is provided here.

## Purpose

Use a documented review process to check a host against an organization-approved baseline. Review OS updates, account access, exposed services, endpoint protection, logging, backups, and configuration drift using your platform's supported administration tools.

## Safety and change control

An audit may read sensitive system state. Limit access to authorized administrators, protect collected output, and redact secrets and personal data. Separate read-only assessment from remediation; approve changes, record a rollback plan, and verify service health after changes.

For platform-specific controls, use vendor hardening documentation and your organization's baseline. See [Security and Compliance](../../../security/README.md).

## Review flow

```mermaid
flowchart LR
    Baseline["Approved baseline"]
    Read["Read-only evidence"]
    Compare["Review deviations"]
    Change["Approved remediation"]
    Verify["Verify and record"]
    Baseline --> Read --> Compare --> Change --> Verify
```
