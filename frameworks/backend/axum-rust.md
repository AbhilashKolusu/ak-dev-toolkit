# Axum (Rust)

> Setup notes, examples, and practical guidance for Axum (Rust). Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Backend index](README.md)

**Best for**: Memory-safe, high-performance APIs.

```bash
cargo new my-api && cd my-api
# Cargo.toml dependencies:
# axum = "0.8"
# tokio = { version = "1", features = ["full"] }
# serde = { version = "1", features = ["derive"] }
```

```rust
use axum::{routing::get, Router, Json};
use serde::{Deserialize, Serialize};

#[derive(Serialize)]
struct User { name: String }

async fn get_users() -> Json<Vec<User>> {
    Json(vec![User { name: "Alice".into() }])
}

#[tokio::main]
async fn main() {
    let app = Router::new()
        .route("/users", get(get_users));

    let listener = tokio::net::TcpListener::bind("0.0.0.0:8000").await.unwrap();
    axum::serve(listener, app).await.unwrap();
}
```

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Client["Client or event"]
    Topic["Axum Rust"]
    Service["Application services"]
    Data["Database or queue"]
    Ops["Logs and metrics"]
    Client -->|"calls"| Topic
    Topic -->|"routes to"| Service
    Service -->|"reads or writes"| Data
    Service -->|"emits"| Ops
```
