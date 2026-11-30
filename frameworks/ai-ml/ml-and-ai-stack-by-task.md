# ML and AI stack by task

> Setup notes, examples, and practical guidance for ML and AI stack by task. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Ai Ml index](README.md)

| Task | Tool |
|---|---|
| Deep learning | PyTorch or JAX |
| Model and dataset ecosystem | Hugging Face Transformers and Datasets |
| Fine-tuning | PEFT / TRL; validate hardware and licensing |
| Agent workflows | LangGraph or Pydantic AI; use a provider SDK directly for simpler cases |
| Traditional ML | scikit-learn and XGBoost |
| Experiment tracking / evaluation | MLflow, Weights & Biases, Promptfoo |
| Data processing / analytics | Polars, Pandas, DuckDB |
| Model serving | vLLM for suitable GPU workloads; managed endpoints or API providers where appropriate |
| Local inference | Ollama or LM Studio for local development; validate model and hardware constraints |
| Retrieval storage | PostgreSQL with pgvector or a dedicated vector store when justified |

Review current provider and framework releases; model quality, licensing, hardware support, and APIs shift faster than this category list.
