# Aider

> Examples may be version-sensitive. Verify current official documentation, compatibility, license, and security guidance before adoption.

**Category:** [AI tools index](README.md)

**Best for**: Git-aware AI pair programmer in terminal.

```bash
## Install
pip install aider-install
aider-install

## OR
pip install aider-chat

## Run with Claude
aider --model claude-opus-4-6

## Run with GPT-4o
aider --model gpt-4o

## Auto-commit mode
aider --auto-commits

## Watch mode (accepts prompts from .aider-prompts file)
aider --watch-files
```

**Config** (`.aider.conf.yml`):
```yaml
model: claude-sonnet-4-6
auto-commits: true
dark-mode: true
pretty: true
stream: true
```

---
