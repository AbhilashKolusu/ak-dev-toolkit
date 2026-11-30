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
