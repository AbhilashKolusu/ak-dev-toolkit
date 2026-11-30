# Chroma (Local Vector DB)

> Examples may be version-sensitive. Verify current official documentation, compatibility, license, and security guidance before adoption.

**Category:** [AI tools index](README.md)

```bash
pip install chromadb

## Embedded (no server)
import chromadb
client = chromadb.Client()
collection = client.create_collection("docs")
collection.add(documents=["text1", "text2"], ids=["1","2"])
results = collection.query(query_texts=["search query"], n_results=2)
```
