# Event Streaming

Use a message broker when producers and consumers need asynchronous communication or independent scaling.

| Guide | Primary fit |
|---|---|
| [Apache Kafka](kafka.md) | Durable event streams and replayable consumer logs |
| [NATS](nats.md) | Lightweight messaging and request/reply patterns |

```mermaid
flowchart LR
    Producer[Producer] --> Broker[Broker / stream]
    Broker --> ConsumerA[Consumer A]
    Broker --> ConsumerB[Consumer B]
    ConsumerA --> StateA[Independent state]
    ConsumerB --> StateB[Independent state]
```

Decide delivery semantics, ordering, retention, replay, schema evolution, and operational ownership before selecting a broker.
