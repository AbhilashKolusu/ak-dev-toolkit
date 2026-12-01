# Local Network Inventory

**Status:** Documentation only. The former ARP discovery script has been removed; no network discovery command is provided.

## Safe use

Maintain an approved inventory through network-management systems, DHCP records, or cloud control planes where possible. Any active discovery requires explicit authorization for the network, time window, and permitted methods; a local connection does not imply permission to probe the whole network.

Document expected impact, notify network owners, avoid collecting unrelated device data, and stop if activity affects service. Do not publish inventories containing private addresses or device identifiers.

## Inventory flow

```mermaid
flowchart LR
    Owner["Network owner"]
    Scope["Written scope"]
    Inventory["Approved inventory source"]
    Review["Confirm known assets"]
    Update["Update asset record"]
    Owner --> Scope --> Inventory --> Review --> Update
```
