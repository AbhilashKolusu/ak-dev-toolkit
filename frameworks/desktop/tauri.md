# Tauri

> Desktop application framework that combines a web frontend with a Rust application layer.

**Category:** [Desktop application index](README.md)

## When it fits

- A web UI should use operating-system webviews rather than bundling a browser runtime.
- The team can maintain Rust-backed commands and platform-specific packaging.

## Trade-offs to evaluate

- Webview behavior differs across operating systems; test each supported target.
- Review command permissions and capability scopes so the frontend receives only required native access.
- Confirm plugin, signing, update, and build requirements for every target platform.

## Start here

- [Tauri documentation](https://v2.tauri.app/)
- [Tauri security guide](https://v2.tauri.app/security/)
