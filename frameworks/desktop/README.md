# Desktop Application Frameworks

Compare frameworks for shipping desktop applications with web technologies.

| Guide | Primary fit |
|---|---|
| [Tauri](tauri.md) | Native shell with web UI and Rust-backed application capabilities |
| [Electron](electron.md) | Broad Node.js and Chromium ecosystem |

```mermaid
flowchart LR
    WebUI[Web UI] --> Choice{Desktop runtime}
    Choice -->|Rust host, system webview| Tauri[Tauri]
    Choice -->|Bundled Chromium and Node.js| Electron[Electron]
    Tauri --> Package[Sign, package, update]
    Electron --> Package
```

Compare application footprint, native integration, security boundaries, supported operating systems, and update distribution with a representative prototype.
