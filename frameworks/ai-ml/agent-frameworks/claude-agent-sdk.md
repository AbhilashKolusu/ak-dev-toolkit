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
