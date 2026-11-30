# Pinecone Cloud

Pinecone is a managed vector database for applications that retrieve records by semantic similarity, metadata filters, or supported hybrid-search patterns.

## Common use cases

- Retrieval-augmented generation over authorized document collections.
- Similarity search for products, media, or support content.
- Search over records that need metadata filtering and managed scaling.

Use a vector database only when semantic retrieval is part of the product requirement. For modest workloads, compare PostgreSQL with pgvector or local vector stores before adding another hosted data system.

## Packages and setup

Install the SDK as a project dependency using the official guide for your language; Pinecone publishes SDKs for Python, JavaScript/TypeScript, and Go. Keep the SDK and application code in the project's manifest/lockfile rather than installing it globally.

For current package names and minimum runtime requirements, follow the [Pinecone quickstart](https://docs.pinecone.io/guides/get-started/quickstart). Keep the API key in an approved secret manager or local environment mechanism; never commit it or put it in a notebook, prompt, or log.

The service is managed in the cloud, so the developer host can be macOS, Windows, or Linux if the language SDK is supported. Runtime availability, region, data residency, network policy, and cost are service choices, not OS package choices.

## How it fits with the rest of the stack

```mermaid
flowchart LR
    Source[Authorized source data] --> Ingest[Chunk · metadata · embedding]
    Ingest --> Index[Pinecone index]
    Query[Application query] --> Retrieve[Filtered retrieval]
    Index --> Retrieve
    Retrieve --> App[Application or RAG workflow]
    App --> Model[Model provider or local model]
```

Embedding generation, source permissions, chunking, and retrieval evaluation affect quality as much as the database choice. Keep source access controls and deletion/update processes aligned with indexed records.

## Current ecosystem context

Vector search remains an active part of AI application development. The Stack Overflow 2026 survey reports broad PostgreSQL use, which makes pgvector a practical comparison for teams already operating Postgres; the survey does not measure Pinecone or vector-database adoption directly.

## Sources

- [Pinecone quickstart](https://docs.pinecone.io/guides/get-started/quickstart)
- [Pinecone SDKs](https://docs.pinecone.io/reference/sdks/overview)
- [Stack Overflow Developer Survey 2026](https://survey.stackoverflow.co/2026/technology/)
