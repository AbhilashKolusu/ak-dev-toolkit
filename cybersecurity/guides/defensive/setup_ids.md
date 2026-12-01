# Intrusion Detection and Prevention Planning

**Status:** Documentation only. The former multi-product IDS installer has been removed; no repository-managed installation or service configuration remains.

## Before selecting a product

Define the systems and traffic that may be monitored, data-retention requirements, alert ownership, and expected response. Evaluate supported operating systems, resource use, update cadence, privacy, licensing, and integration with existing monitoring before selecting an IDS/IPS.

Install and configure one approved product at a time using its vendor's current documentation. Do not enable blocking actions until detections have been reviewed in a representative environment and a rollback plan is tested.

## Operations checklist

- Assign an owner to alerts and rule updates.
- Restrict access to captured traffic and event data.
- Test upgrades and rule changes before production rollout.
- Document false-positive handling, retention, and recovery procedures.

## Deployment lifecycle

```mermaid
flowchart LR
    Requirements["Requirements and scope"]
    Product["Select supported product"]
    Pilot["Monitor in a pilot"]
    Tune["Review alerts and privacy"]
    Operate["Approve and operate"]
    Requirements --> Product --> Pilot --> Tune --> Operate
```
