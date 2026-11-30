# MCP Server Setup

> Examples may be version-sensitive. Verify current official documentation, compatibility, license, and security guidance before adoption.

**Category:** [AI tools index](README.md)

MCP (Model Context Protocol) connects Claude Code to external tools.

## Install popular MCP servers

```bash
## GitHub — code, PRs, issues
claude mcp add --transport http github https://api.githubcopilot.com/mcp/

## Sentry — error monitoring
claude mcp add --transport http sentry https://mcp.sentry.dev/mcp

## Notion — docs and wikis
claude mcp add --transport http notion https://mcp.notion.com/mcp

## Slack — team communication
claude mcp add --transport http slack https://mcp.slack.com/mcp

## Jira — project management
claude mcp add --transport http jira https://mcp.atlassian.com/mcp

## PostgreSQL — database queries
claude mcp add --transport stdio postgres -- \
  npx -y @bytebase/dbhub --dsn "postgresql://user:pass@host:5432/db"

## Filesystem — local file access
claude mcp add --transport stdio filesystem -- \
  npx -y @modelcontextprotocol/server-filesystem /path/to/dir

## Browser — web automation
claude mcp add --transport stdio playwright -- \
  npx -y @playwright/mcp@latest

## Fetch — web content fetching
claude mcp add --transport stdio fetch -- \
  npx -y @modelcontextprotocol/server-fetch

## Memory — persistent key-value store
claude mcp add --transport stdio memory -- \
  npx -y @modelcontextprotocol/server-memory
```

## List and manage servers
```bash
claude mcp list
claude mcp get github
claude mcp remove github
## In Claude Code session:
/mcp
```

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    App["Application or team"]
    Client["Project client"]
    Topic["MCP Server Setup"]
    Service["Tool or service"]
    Review["Security and operations"]
    App -->|"integrates"| Client
    Client -->|"uses"| Topic
    Topic -->|"connects to"| Service
    Service -->|"requires"| Review
```
