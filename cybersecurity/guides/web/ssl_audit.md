# TLS Configuration Review

**Status:** Documentation only. The former TLS-audit script has been removed; no host-checking command is provided.

Use vendor-supported configuration guidance for the server, load balancer, or managed service. Review certificate ownership, renewal, supported protocol policy, and client compatibility. Test changes against representative clients in staging before production rollout.

Treat internal hostnames and certificate details as operational information. Keep assessment results in approved systems and assign a service owner to each finding.

## Review lifecycle

```mermaid
flowchart LR
    Service["Service owner"]
    Policy["Vendor-supported TLS policy"]
    Stage["Staging compatibility check"]
    Review["Review certificate and telemetry"]
    Change["Approved rollout"]
    Service --> Policy --> Stage --> Review --> Change
```
