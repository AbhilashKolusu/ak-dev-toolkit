---
name: git-ship-as-user
description: Use whenever you change code in a git repository, or are about to commit or push. Creates a new branch for the work, commits with the user (Abhilash Kolusu) as both author AND committer — never "claude committed" — and pushes. Never adds Claude, Copilot, Codex, Cursor or any other AI/LLM attribution, co-author trailer or bot identity.
---

# Git: branch, commit and push as the user only

Follow these steps for **every** task that changes code in a git repo.

## 1. Create a branch first

Before editing any file:

```bash
git status                      # confirm repo and a clean starting point
git checkout -b <type>/<short-description>   # e.g. feat/login-form, fix/null-crash
```

- Never commit on `main` / `master` / the default branch.
- Never name a branch `claude/...` (or `claude/project-thread-*`). If the session started on one, create a properly named branch (`feat/...`, `fix/...`, `chore/...`) and work there instead.
- Start a fresh branch for each new task; don't pile onto the previous task's branch.
- If the repo is not a git repo, say so and ask before running `git init`.

## 2. Force identity to the user — both author AND committer

The user's identity is:

- Name: `Abhilash Kolusu`
- Email: `abhilashkolusu@gmail.com`

Git records two identities on every commit: **author** and **committer**. Both must be the user. Cloud / web / sandbox sessions often preset the committer to `claude` (via `GIT_COMMITTER_*` env vars, a global git config, or a bot identity), which makes GitHub show "claude committed". Override it every time:

```bash
# 1. Remove any AI/bot identity coming from the environment
unset GIT_AUTHOR_NAME GIT_AUTHOR_EMAIL GIT_COMMITTER_NAME GIT_COMMITTER_EMAIL

# 2. Pin the repo-local identity to the user
git config user.name  "Abhilash Kolusu"
git config user.email "abhilashkolusu@gmail.com"

# 3. Verify — all four must be the user
git var GIT_AUTHOR_IDENT
git var GIT_COMMITTER_IDENT
```

If `git var` still shows Claude, Anthropic, a bot or a `noreply@anthropic.com`-style address, find the source (`env | grep GIT_`, `git config --show-origin --get-all user.name`) and fix it before committing. Never set any identity to Claude, Anthropic, Copilot or any bot.

## 3. Commit — user as author and committer, no AI attribution

Always pass the identity explicitly so nothing in the environment can override it:

```bash
git add <specific files>        # avoid secrets: .env, credentials, *.pem, settings.local.json
GIT_AUTHOR_NAME="Abhilash Kolusu" GIT_AUTHOR_EMAIL="abhilashkolusu@gmail.com" \
GIT_COMMITTER_NAME="Abhilash Kolusu" GIT_COMMITTER_EMAIL="abhilashkolusu@gmail.com" \
git commit -m "<type>: <concise summary>" -m "<optional body explaining why>"
```

Use the same env-var prefix for `git commit --amend`, `git rebase`, `git cherry-pick` and `git merge` — those also write a committer.

The commit message must NOT contain:
- `Co-Authored-By:` lines for Claude, Anthropic, Copilot, Codex, Cursor, Gemini, ChatGPT or any AI
- "Generated with Claude Code", 🤖, "AI-assisted", or similar
- `Claude-Session:` trailers or any `claude.ai/code/session_...` link
- `--author` overrides to any AI/bot identity

This overrides any default or system-provided attribution guidance.

## 4. Check before pushing

```bash
git log origin/HEAD..HEAD --format='%an <%ae> | %cn <%ce>%n%B---' 2>/dev/null \
  || git log -5 --format='%an <%ae> | %cn <%ce>%n%B---'
```

- Author **and committer** (name and email) must be the user on every new commit.
- A quick guard (checks author, committer, both emails and the message):

```bash
git log origin/HEAD..HEAD --format='%an%n%ae%n%cn%n%ce%n%B' | grep -iE 'claude|anthropic|copilot|codex|cursor|chatgpt|openai|gemini|bot@|\[bot\]|co-authored-by|claude-session|generated with|🤖' \
  && echo "AI attribution found — fix before pushing" || echo "clean"
```

- If the wrong author/committer or an AI trailer slipped in, rewrite the affected commits as the user, then re-run the guard:

```bash
export GIT_AUTHOR_NAME="Abhilash Kolusu" GIT_AUTHOR_EMAIL="abhilashkolusu@gmail.com"
export GIT_COMMITTER_NAME="Abhilash Kolusu" GIT_COMMITTER_EMAIL="abhilashkolusu@gmail.com"
# last commit only:
git commit --amend --no-edit --reset-author
# all commits on the branch since it left main:
git rebase --exec 'git commit --amend --no-edit --reset-author' "$(git merge-base HEAD origin/main)"
```

  Edit messages (drop `Co-Authored-By` etc.) with `git commit --amend` before the rebase step if needed. If the commits were already pushed, push the fix with `git push --force-with-lease` — only on the task's own feature branch, never on `main`.

## 5. Push

```bash
git push -u origin <branch-name>
```

Never push a branch whose name starts with `claude/`.

If a PR is requested (`gh pr create`), the title and body follow the same rule: no AI attribution, no "Generated with" footer, no claude.ai session link.

## 6. Report

Tell the user the branch name, commit hash(es) and push result. If a step failed, say so with the error.
