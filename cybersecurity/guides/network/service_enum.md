# Service Exposure Review

**Status:** Documentation only. The former service-identification script has been removed; no probing or banner-collection instructions are provided.

## Defensive inventory

For systems you own, prefer cloud inventory, configuration management, endpoint management, or firewall records to identify expected services. Compare observed exposure with an approved asset baseline and assign an owner to each exception.

Do not collect service banners or probe hosts without written authorization. Unnecessary probing can disrupt fragile services and can expose version details that should be treated as sensitive operational data.

## Review flow

```mermaid
flowchart LR
    Assets["Approved asset inventory"]
    Expected["Expected service owners"]
    Compare["Review exposure differences"]
    Remediate["Approve remediation"]
    Record["Update baseline"]
    Assets --> Expected --> Compare --> Remediate --> Record
```
