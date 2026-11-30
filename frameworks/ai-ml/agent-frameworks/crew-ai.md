# CrewAI

**Category:** Python agent framework  
**Reviewed:** November 2026

CrewAI combines **Flows** for stateful, event-driven process control with **Crews** for groups of agents collaborating on a bounded task. A Flow can call one or more Crews; not every workflow needs autonomous multi-agent behavior.

## Good fit

- Role-based collaboration where tasks can be assigned to agents with different responsibilities.
- Workflows that need explicit state, branching, and event-driven execution around agent tasks.
- Python teams that want a higher-level abstraction than hand-building every tool loop.

## Design and operational notes

- Put deterministic steps, policy checks, retries, and approval boundaries in the Flow where practical.
- Give each agent only the tools and data it needs.
- Define success criteria and evaluate the final output; agent delegation alone does not ensure correctness.
- Measure latency and token/tool cost. Multiple agents can increase both.
- Avoid adding a multi-agent crew when a normal function or a single model call is sufficient.

```mermaid
flowchart LR
    Event[Input or trigger] --> Flow[CrewAI Flow: state + control]
    Flow --> Validate[Deterministic checks]
    Validate --> Crew[Crew: role-based agents]
    Crew --> Result[Structured result]
    Result --> Review[Validation or human approval]
    Review --> Flow
```

## Start here

- [CrewAI documentation](https://docs.crewai.com/en/introduction)
- [Flows guide](https://docs.crewai.com/en/guides/flows/first-flow)
- [Crews guide](https://docs.crewai.com/en/guides/crews/first-crew)
- [CrewAI source repository](https://github.com/crewAIInc/crewAI)

Use the official installation and quickstart instructions for current package names and APIs.
