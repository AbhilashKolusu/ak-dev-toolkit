# Electron

> Desktop application framework using Chromium and Node.js.

**Category:** [Desktop application index](README.md)

## When it fits

- The application benefits from consistent Chromium rendering and a large Node.js ecosystem.
- The team can manage a bundled runtime and cross-platform desktop release process.

## Trade-offs to evaluate

- Treat renderer content as untrusted: isolate it from privileged APIs and use a narrow preload bridge.
- Keep Electron and bundled dependencies updated; define a signing and auto-update strategy.
- Measure package size and memory use on target hardware.

## Start here

- [Electron documentation](https://www.electronjs.org/docs/latest/)
- [Electron security recommendations](https://www.electronjs.org/docs/latest/tutorial/security)
