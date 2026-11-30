# OpenAI Agents SDK

**Category:** Provider SDK for agent applications  
**Language:** Python  
**Reviewed:** November 2026

The OpenAI Agents SDK provides a small set of primitives for agents, tools, handoffs, guardrails, and tracing. It suits applications that want a direct SDK approach without a large orchestration layer.

## Good fit

- Python applications using tool-calling agents and explicit handoffs.
- Projects that value a small API surface and built-in tracing.
- Prototypes that need a clear path to evaluate behavior before production.

## Design notes

- Assess provider coupling and model portability for your use case.
- Treat tool calls as privileged application actions: validate arguments and enforce authorization in code.
- Add deterministic checks and human approval for consequential operations.
- Evaluate traces and outputs against representative test cases before release.

## Start here

- [OpenAI Agents SDK documentation](https://openai.github.io/openai-agents-python/)
- [SDK source repository](https://github.com/openai/openai-agents-python)
- [OpenAI agent platform documentation](https://platform.openai.com/docs/guides/agents)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["User or event"]
    Topic["OpenAI Agents SDK"]
    Model["Model and approved tools"]
    Review["Human review"]
    Trace["Evaluation and traces"]
    User -->|"starts"| Topic
    Topic -->|"coordinates"| Model
    Model -->|"returns for"| Review
    Review -->|"records"| Trace
```
