# LLM-Ops: Operating Model-Powered Applications

LLM-Ops covers the application lifecycle around language models: provider or local serving, prompt and dependency versions, evaluation, tracing, privacy, reliability, and cost.

## Common use cases

- Compare candidate models against representative tasks before choosing one.
- Trace model and tool calls to diagnose quality, latency, and cost.
- Evaluate retrieval, prompts, and output formats against a versioned test set.
- Operate a local or hosted model behind an application boundary.
- Route requests through a gateway when policy, budgets, or provider choice justify the added component.

## Lifecycle

```mermaid
flowchart LR
    Requirement[Task + risk requirements] --> Choose[Hosted or local model]
    Choose --> App[Application integration]
    App --> Eval[Quality and safety evaluation]
    Eval --> Release[Reviewed release]
    Release --> Observe[Trace · latency · cost]
    Observe --> Improve[Versioned improvement]
    Improve --> Eval
```

## Tool categories

| Concern | Examples to evaluate | Decision factors |
|---|---|---|
| Provider SDKs and model APIs | OpenAI, Anthropic, Google, and other providers | Data location, retention, model availability, rate limits, cost, and API compatibility |
| Local inference | Ollama, llama.cpp, vLLM, LM Studio | Hardware support, model license, throughput, memory, and platform compatibility |
| Model gateways | LiteLLM and managed routing services | Add only when routing, budgets, audit, or provider portability is needed |
| Retrieval and data | LlamaIndex, LangChain, vector stores, PostgreSQL extensions | Retrieval quality, source permissions, freshness, and evaluation |
| Tracing and evaluation | Langfuse, LangSmith, MLflow, Promptfoo | Data retention, sensitive prompt handling, reproducibility, and vendor lock-in |

See the individual guides under [AI Tools](../ai/README.md) and [AI/ML frameworks](../../frameworks/ai-ml/README.md).

## Packages, platforms, and repository contents

Install SDKs and evaluation libraries as project-local dependencies using the language package manager; record versions in the manifest and lockfile. A model service or inference runtime is a separate tool and may be installed through an OS package manager, vendor installer, or container. Keep those layers distinct; see [Package Management and Toolchains](../../docs/package-management-and-toolchains.md).

The only checked-in script in this folder is [scripts/model_benchmark.py](scripts/model_benchmark.py). Other sample pipeline scripts, prompt folders, datasets, and configuration files mentioned in older notes are not present here; treat them as examples to design, not commands you can run from this repository.

Local model support varies by OS, CPU/GPU/NPU, drivers, memory, and model license. Verify the provider's current hardware matrix and test a small representative workload before investing in a local serving stack.

## Safe operating practices

- Evaluate correctness and safety on task-specific data before release; do not rely on a single demo prompt.
- Keep tools and data access narrow, and require human review for external or high-impact actions.
- Do not send sensitive data to a provider without an approved privacy and retention review.
- Add timeouts, rate limits, budget limits, and clear behavior for provider failure.
- Log useful metadata without storing secrets or unnecessary personal data.
- Treat retrieved documents, tool responses, and model-generated code as untrusted input.

## 2026 context

The Stack Overflow 2026 survey reports broad LLM use among respondents, while also reporting security and privacy issues as a significant source of wasted team time. GitHub's 2026 Octoverse reports rapid growth in agent-assisted development. These trends support learning evaluation and governance alongside model APIs; they do not justify unattended production actions.

## Sources

- [Stack Overflow Developer Survey 2026](https://survey.stackoverflow.co/2026/technology/)
- [GitHub Octoverse 2026](https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/)
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
