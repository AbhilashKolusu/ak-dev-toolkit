# AI/ML Frameworks — Setup & Reference

Updated: November 2026

> **Version and model note:** The package versions and model identifiers in snippets are examples and may be outdated, renamed, gated, or unavailable for your hardware/provider. Verify model cards, provider documentation, licenses, and framework release notes before use. Pin dependencies and record the model/version used in reproducible experiments.

| Need | Starting point |
|---|---|
| Deep learning | [PyTorch docs](https://pytorch.org/docs/stable/index.html) |
| Models and datasets | [Hugging Face docs](https://huggingface.co/docs) |
| Agent frameworks | [Separate framework guides](agent-frameworks/README.md) |
| Local inference | [Ollama](https://docs.ollama.com/) · [vLLM](https://docs.vllm.ai/) |
| Evaluate and trace | [MLflow](https://mlflow.org/docs/latest/index.html) · [Langfuse](https://langfuse.com/docs) |

---

## Individual guides

| Guide | Contents |
|---|---|
| [PyTorch](pytorch.md) | Train and serve neural networks; verify accelerator and driver compatibility. |
| [Hugging Face Transformers](hugging-face-transformers.md) | Use pretrained transformer models, tokenizers, and datasets. |
| [LangChain](langchain.md) | Compose model calls and integrations when the abstraction fits the application. |
| [LlamaIndex](llamaindex.md) | Connect data sources to retrieval and knowledge applications. |
| [scikit-learn](scikit-learn.md) | Classical machine learning, preprocessing, and model evaluation. |
| [MLflow (Experiment Tracking)](mlflow-experiment-tracking.md) | Track experiments, artifacts, and model lifecycle metadata. |
| [Weights & Biases (W&B)](weights-and-biases-w-and-b.md) | Collaborate on experiment tracking and model-development workflows. |
| [ML and AI stack by task](ml-and-ai-stack-by-task.md) | Select libraries by data, training, inference, evaluation, and serving needs. |

Agent framework details are split into individual files in [agent-frameworks/README.md](agent-frameworks/README.md).
Python package and environment choices are summarized in [Package Management and Toolchains](../../docs/package-management-and-toolchains.md). Check model licenses, hardware requirements, and data-processing terms before deployment.

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    App["AI application"]
    Topic["AI/ML Frameworks - Setup Reference"]
    Model["Model or data service"]
    Eval["Evaluation"]
    Ops["Tracing and operations"]
    App -->|"integrates"| Topic
    Topic -->|"uses"| Model
    Model -->|"is checked by"| Eval
    Eval -->|"feeds"| Ops
```
