# Claude Agent SDK

**Category:** Agent SDK built on Claude Code capabilities  
**Languages:** Python and TypeScript  
**Reviewed:** November 2026

The Claude Agent SDK lets an application run the Claude Code agent loop as a library, including built-in tools, permissions, sessions, and hooks. It is distinct from the Anthropic Client SDK, which provides direct API access and leaves more of the agent loop to the application.

## Good fit

- Applications that need Claude Code-style agent behavior embedded in Python or TypeScript.
- Workflows that benefit from built-in permissions, sessions, and hooks.
- Developer tools where the application operator controls the environment and tool policy.

## Design notes

- Carefully scope file and command permissions; review tool actions and logs.
- Keep secrets out of prompts and repository files.
- Choose the Client SDK instead if you only need direct model API calls or want to implement the agent loop yourself.

## Start here

- [Agent SDK overview](https://code.claude.com/docs/en/agent-sdk/overview)
- [Agent SDK guides](https://code.claude.com/docs/en/agent-sdk/quickstart)
- [Anthropic Client SDKs](https://platform.claude.com/docs/en/cli-sdks-libraries/overview)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["User or event"]
    Topic["Claude Agent SDK"]
    Model["Model and approved tools"]
    Review["Human review"]
    Trace["Evaluation and traces"]
    User -->|"starts"| Topic
    Topic -->|"coordinates"| Model
    Model -->|"returns for"| Review
    Review -->|"records"| Trace
```
