# LangChain

> Setup notes, examples, and practical guidance for LangChain. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Ai Ml index](README.md)

**Best for**: LLM application development, chains, agents, RAG pipelines.

```bash
pip install langchain langchain-core langchain-community
pip install langchain-anthropic langchain-openai langchain-ollama
pip install langgraph
```

**RAG pipeline**:
```python
from langchain_anthropic import ChatAnthropic
from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import DirectoryLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains import RetrievalQA

# Load documents
loader = DirectoryLoader("./docs", glob="**/*.md")
docs = loader.load()

# Split
splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
chunks = splitter.split_documents(docs)

# Embed and store
embeddings = OllamaEmbeddings(model="nomic-embed-text")
vectorstore = Chroma.from_documents(chunks, embeddings, persist_directory="./chroma_db")

# RAG chain
llm = ChatAnthropic(model="claude-sonnet-4-6")
qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    retriever=vectorstore.as_retriever(search_kwargs={"k": 5})
)

result = qa_chain.invoke({"query": "What is the main topic?"})
```

**LangGraph agent**:
```python
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode
from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage
from typing import TypedDict, Annotated
import operator

class AgentState(TypedDict):
    messages: Annotated[list, operator.add]

llm = ChatAnthropic(model="claude-sonnet-4-6").bind_tools(tools)

def agent_node(state):
    response = llm.invoke(state["messages"])
    return {"messages": [response]}

def should_continue(state):
    last_message = state["messages"][-1]
    if last_message.tool_calls:
        return "tools"
    return END

graph = StateGraph(AgentState)
graph.add_node("agent", agent_node)
graph.add_node("tools", ToolNode(tools))
graph.set_entry_point("agent")
graph.add_conditional_edges("agent", should_continue, {"tools": "tools", END: END})
graph.add_edge("tools", "agent")

app = graph.compile()
result = app.invoke({"messages": [HumanMessage(content="Search for latest AI news")]})
```

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    App["AI application"]
    Topic["LangChain"]
    Model["Model or data service"]
    Eval["Evaluation"]
    Ops["Tracing and operations"]
    App -->|"integrates"| Topic
    Topic -->|"uses"| Model
    Model -->|"is checked by"| Eval
    Eval -->|"feeds"| Ops
```
