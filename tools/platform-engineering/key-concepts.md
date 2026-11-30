# Key Concepts

**Category:** [Platform engineering index](README.md)

```mermaid
flowchart TB
    Developer[Developer needs] --> Portal[Developer portal / service catalog]
    Portal --> Path[Golden path and service template]
    Path --> API[Self-service APIs and workflows]
    API --> Platform[Infrastructure · CI/CD · identity · secrets]
    Platform --> Service[Running service]
    Service --> Signals[Ownership · health · cost · security scorecards]
    Signals --> Portal
```

Treat the platform as a product: measure onboarding friction, lead time, reliability, and developer satisfaction before adding abstractions.
