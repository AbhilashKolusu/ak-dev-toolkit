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
