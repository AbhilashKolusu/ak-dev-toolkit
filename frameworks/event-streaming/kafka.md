# Apache Kafka

> Distributed event-streaming platform for durable, partitioned logs and independent consumers.

**Category:** [Event streaming index](README.md)

## When it fits

- Many producers and consumers need durable streams, replay, and independent processing.
- The organization can operate a distributed broker or select a suitable managed offering.

## Trade-offs to evaluate

- Plan partitioning, retention, consumer lag, schema evolution, and delivery semantics.
- Design consumers to handle retries and duplicate delivery safely.
- For simpler messaging, compare with a lighter broker or managed queue.

## Start here

- [Apache Kafka documentation](https://kafka.apache.org/documentation/)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Producer["Producer"]
    Topic["Apache Kafka"]
    Broker["Durable event broker"]
    Consumer["Consumer"]
    Ops["Monitoring"]
    Producer -->|"publishes through"| Topic
    Topic -->|"uses"| Broker
    Broker -->|"delivers to"| Consumer
    Consumer -->|"reports to"| Ops
```
