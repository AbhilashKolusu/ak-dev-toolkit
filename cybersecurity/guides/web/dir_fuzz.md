# Web Content Discovery

**Status:** Documentation only. The former path-fuzzing wrapper has been removed; no wordlists, target examples, or request commands are provided.

Automated path discovery can generate significant traffic and may access data outside an intended test area. Use it only against an application you own or an explicitly authorized test environment, within a written scope and approved rate limits.

For defensive discovery, prefer application route inventories, source review, and authenticated platform telemetry. Coordinate with service owners and stop if unexpected load or sensitive data appears.

## Web assessment flow

```mermaid
flowchart LR
    Owner["Application owner"]
    Scope["Written test scope"]
    Plan["Approved test plan"]
    Observe["Monitor impact"]
    Report["Review findings privately"]
    Owner --> Scope --> Plan --> Observe --> Report
```
