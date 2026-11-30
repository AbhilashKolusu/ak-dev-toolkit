# LlamaIndex

> Setup notes, examples, and practical guidance for LlamaIndex. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Ai Ml index](README.md)

**Best for**: Document ingestion, RAG, structured data queries.

```bash
pip install llama-index llama-index-core
pip install llama-index-llms-anthropic llama-index-llms-ollama
pip install llama-index-embeddings-ollama llama-index-vector-stores-qdrant
```

**Advanced RAG**:
```python
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, Settings
from llama_index.llms.anthropic import Anthropic
from llama_index.embeddings.ollama import OllamaEmbedding
from llama_index.vector_stores.qdrant import QdrantVectorStore
from qdrant_client import QdrantClient

# Configure globally
Settings.llm = Anthropic(model="claude-sonnet-4-6")
Settings.embed_model = OllamaEmbedding(model_name="nomic-embed-text")
Settings.chunk_size = 512

# Use Qdrant as vector store
client = QdrantClient(url="http://localhost:6333")
vector_store = QdrantVectorStore(client=client, collection_name="my_docs")

# Load and index
documents = SimpleDirectoryReader("./docs").load_data()
index = VectorStoreIndex.from_documents(documents, vector_store=vector_store)

# Query with metadata filters
from llama_index.core.vector_stores import MetadataFilter, MetadataFilters

query_engine = index.as_query_engine(
    similarity_top_k=5,
    filters=MetadataFilters(
        filters=[MetadataFilter(key="category", value="tech")]
    )
)

response = query_engine.query("What are the latest trends?")
print(response)
```

---
