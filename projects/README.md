# Projects and Learning Demos

This folder is for runnable examples and small learning projects built from the language, framework, and tool guides. A project should state what it teaches, how to install its dependencies, how to run tests, and which platforms it supports.

## Current contents

| Project | Status | Focus |
|---|---|---|
| [Sandbox Demo](sandbox-demo/README.md) | Documentation placeholder; no runnable application is checked in yet | Future cross-platform sample project |

## Suggested project lifecycle

```mermaid
flowchart LR
    Goal[Choose a learning goal] --> Stack[Select language + framework]
    Stack --> Setup[Follow platform setup]
    Setup --> Dependencies[Pin packages and tool versions]
    Dependencies --> Demo[Build the smallest useful example]
    Demo --> Checks[Document run · test · cleanup]
```

Use [Frameworks](../frameworks/README.md), [Languages](../languages/README.md), [Setup](../setup/README.md), and [Package Management](../docs/package-management-and-toolchains.md) to assemble a reproducible project. Do not treat an unimplemented folder as a working application.
