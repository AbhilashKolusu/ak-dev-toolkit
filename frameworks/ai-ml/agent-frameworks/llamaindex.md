# LlamaIndex

**Category:** Data framework for LLM applications  
**Languages:** Python and TypeScript  
**Reviewed:** November 2026

LlamaIndex focuses on connecting applications to data: ingestion, indexing, retrieval, query workflows, and agents that use data/tools. It is a strong candidate when a product's main challenge is retrieving relevant information from varied sources.

## Good fit

- Document ingestion and retrieval-augmented generation (RAG).
- Data connectors, indexes, query engines, and retrieval evaluation.
- Agent workflows grounded in application data.

## Design notes

- Retrieval quality depends on source permissions, chunking, metadata, ranking, and evaluation—not only the framework.
- Enforce authorization before returning retrieved content.
- Compare built-in abstractions with direct database or search APIs to avoid unnecessary complexity.

## Start here

- [LlamaIndex documentation](https://docs.llamaindex.ai/)
- [LlamaIndex Python repository](https://github.com/run-llama/llama_index)
- [LlamaIndex TypeScript repository](https://github.com/run-llama/LlamaIndexTS)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["User or event"]
    Topic["LlamaIndex"]
    Model["Model and approved tools"]
    Review["Human review"]
    Trace["Evaluation and traces"]
    User -->|"starts"| Topic
    Topic -->|"coordinates"| Model
    Model -->|"returns for"| Review
    Review -->|"records"| Trace
```
