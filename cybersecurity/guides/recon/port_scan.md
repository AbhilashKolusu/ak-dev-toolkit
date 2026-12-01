# Port Exposure Management

**Status:** Documentation only. The former Nmap wrapper has been removed; no scan profiles, targets, or port-scanning commands are provided.

For defensive exposure management, use approved cloud, firewall, and endpoint inventories first. If an organization authorizes active validation, document the specific assets, permitted techniques, time window, rate limits, notification path, and stop conditions in its assessment plan.

Review results with the service owner before changing network controls. Keep findings private and track remediation through the organization's approved process.

## Exposure review

```mermaid
flowchart LR
    Inventory["Approved asset inventory"]
    Policy["Expected exposure policy"]
    Review["Owner-approved validation"]
    Finding["Review discrepancies"]
    Fix["Track remediation"]
    Inventory --> Policy --> Review --> Finding --> Fix
```
