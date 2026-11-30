# LangGraph

**Category:** Stateful agent orchestration  
**Languages:** Python and JavaScript/TypeScript  
**Reviewed:** November 2026

LangGraph models a workflow as **state, nodes, and edges**. It is a low-level orchestration runtime for applications that need explicit control flow, persistence, streaming, retries, or human approval.

## Good fit

- Long-running or resumable workflows.
- Mixed deterministic steps and model-driven decisions.
- Explicit state transitions, checkpoints, and human-in-the-loop pauses.
- Teams that need control over orchestration rather than a fixed agent abstraction.

## Design notes

- LangGraph does not require LangChain; use it when the graph/runtime capabilities are useful.
- Define state narrowly and validate tool inputs/outputs at boundaries.
- Add persistence and interruption handling only where recovery or approval requires them.
- Test graph transitions independently from model quality.

## Start here

- [LangGraph overview](https://docs.langchain.com/oss/python/langgraph/overview)
- [LangGraph JavaScript docs](https://docs.langchain.com/oss/javascript/langgraph/overview)
- [Persistence](https://docs.langchain.com/oss/python/langgraph/persistence)
- [Human-in-the-loop](https://docs.langchain.com/oss/python/langgraph/interrupts)

Follow the docs for install commands and current API usage.
