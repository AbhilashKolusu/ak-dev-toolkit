# Claude Code (Anthropic)

> Examples may be version-sensitive. Verify current official documentation, compatibility, license, and security guidance before adoption.

**Category:** [AI tools index](README.md)

**Best for**: Autonomous coding tasks, agentic workflows, large codebases.

```bash
## Install
npm install -g @anthropic-ai/claude-code

## Run in any project
claude

## Headless / non-interactive (CI mode)
claude --print "Summarize this codebase"

## Use a specific model
claude --model claude-opus-4-6

## MCP server mode
claude mcp serve
```

**Key features**:
- Full file system access (read/edit/write)
- Git-aware context
- MCP server integration
- Extended thinking (Opus 4.6)
- Background agents via SDK

**Config** (`~/.claude/settings.json`); keep credentials in a secure environment variable or approved secret manager:
```json
{
  "model": "claude-sonnet-4-6",
  "permissions": {
    "allow": [],
    "deny": []
  }
}
```

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    App["Application or team"]
    Client["Project client"]
    Topic["Claude Code Anthropic"]
    Service["Tool or service"]
    Review["Security and operations"]
    App -->|"integrates"| Client
    Client -->|"uses"| Topic
    Topic -->|"connects to"| Service
    Service -->|"requires"| Review
```
