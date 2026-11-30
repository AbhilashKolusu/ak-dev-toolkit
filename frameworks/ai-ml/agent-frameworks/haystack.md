# Haystack

**Category:** AI pipelines, search, RAG, and agents  
**Language:** Python  
**Reviewed:** November 2026

Haystack provides reusable components and explicit pipelines for search, retrieval, and LLM applications, with agent components for tasks that need model-directed decisions. Its pipeline model can make data flow inspectable and repeatable.

## Good fit

- Search and RAG applications with composable components.
- Workflows where deterministic pipeline stages should remain explicit.
- Applications combining retrieval, model calls, and evaluation.

## Design notes

- Use a pipeline for predictable operations; add agent control only where the task needs adaptive decisions.
- Test retrieval separately from answer generation.
- Track source permissions and citations through the full pipeline.

## Start here

- [Haystack documentation](https://docs.haystack.deepset.ai/docs/intro)
- [Haystack source repository](https://github.com/deepset-ai/haystack)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["User or event"]
    Topic["Haystack"]
    Model["Model and approved tools"]
    Review["Human review"]
    Trace["Evaluation and traces"]
    User -->|"starts"| Topic
    Topic -->|"coordinates"| Model
    Model -->|"returns for"| Review
    Review -->|"records"| Trace
```
