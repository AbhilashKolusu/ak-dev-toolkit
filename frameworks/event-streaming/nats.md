# NATS

> Messaging system supporting publish/subscribe, request/reply, and durable streaming patterns.

**Category:** [Event streaming index](README.md)

## When it fits

- Services need lightweight messaging and straightforward request/reply.
- JetStream persistence and replay capabilities fit the delivery requirements.

## Trade-offs to evaluate

- Distinguish core NATS delivery from JetStream persistence and acknowledgement behavior.
- Plan subject naming, permissions, retention, and cluster operations.
- Compare durability and ecosystem requirements with Kafka or managed queues.

## Start here

- [NATS documentation](https://docs.nats.io/)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Producer["Producer"]
    Topic["NATS"]
    Broker["Durable event broker"]
    Consumer["Consumer"]
    Ops["Monitoring"]
    Producer -->|"publishes through"| Topic
    Topic -->|"uses"| Broker
    Broker -->|"delivers to"| Consumer
    Consumer -->|"reports to"| Ops
```
