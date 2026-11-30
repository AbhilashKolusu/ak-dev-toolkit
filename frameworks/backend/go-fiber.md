# Go Fiber

> Setup notes, examples, and practical guidance for Go Fiber. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Backend index](README.md)

**Best for**: High-performance Go APIs, Express-like syntax.

```bash
mkdir my-api && cd my-api
go mod init my-api
go get github.com/gofiber/fiber/v2
```

**`main.go`**:
```go
package main

import (
	"github.com/gofiber/fiber/v2"
	"github.com/gofiber/fiber/v2/middleware/cors"
	"github.com/gofiber/fiber/v2/middleware/logger"
)

func main() {
	app := fiber.New()

	app.Use(logger.New())
	app.Use(cors.New())

	app.Get("/health", func(c *fiber.Ctx) error {
		return c.JSON(fiber.Map{"status": "ok"})
	})

	app.Get("/users", getUsers)
	app.Post("/users", createUser)

	app.Listen(":8000")
}

func getUsers(c *fiber.Ctx) error {
	return c.JSON([]map[string]string{{"name": "Alice"}})
}

func createUser(c *fiber.Ctx) error {
	var body map[string]string
	if err := c.BodyParser(&body); err != nil {
		return c.Status(400).JSON(fiber.Map{"error": err.Error()})
	}
	return c.Status(201).JSON(body)
}
```

```bash
go run main.go
```

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Client["Client or event"]
    Topic["Go Fiber"]
    Service["Application services"]
    Data["Database or queue"]
    Ops["Logs and metrics"]
    Client -->|"calls"| Topic
    Topic -->|"routes to"| Service
    Service -->|"reads or writes"| Data
    Service -->|"emits"| Ops
```
