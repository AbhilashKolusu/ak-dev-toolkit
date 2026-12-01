# Packet Capture and Privacy

**Status:** Documentation only. The former packet-capture script has been removed; this page provides no capture filters or commands.

## Before collecting traffic

Packet captures can expose credentials, personal communications, internal hostnames, and application payloads. Obtain written authorization from the network and data owners, define a narrow interface and time window, and confirm applicable privacy and retention rules.

Prefer application telemetry or a vendor-supported diagnostic export when it answers the question. If a capture is approved, restrict access, encrypt storage, redact before sharing, and securely dispose of data according to policy.

## Evidence lifecycle

```mermaid
flowchart LR
    Question["Defined diagnostic question"]
    Approval["Owner and privacy approval"]
    Collect["Narrow authorized evidence"]
    Analyze["Restricted analysis"]
    Dispose["Retain or dispose by policy"]
    Question --> Approval --> Collect --> Analyze --> Dispose
```
