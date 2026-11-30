# Remix

> Setup notes, examples, and practical guidance for Remix. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Fullstack index](README.md)

**Best for**: Full-stack React with web platform primitives, progressive enhancement.

```bash
npx create-remix@latest my-app
cd my-app && npm run dev
```

**Route with loader + action**:
```typescript
// app/routes/users.$id.tsx
import { json, redirect } from "@remix-run/node"
import { useLoaderData, Form, useNavigation } from "@remix-run/react"
import type { LoaderFunctionArgs, ActionFunctionArgs } from "@remix-run/node"

export async function loader({ params }: LoaderFunctionArgs) {
  const user = await db.user.findUnique({ where: { id: params.id } })
  if (!user) throw new Response("Not Found", { status: 404 })
  return json({ user })
}

export async function action({ request, params }: ActionFunctionArgs) {
  const formData = await request.formData()
  const name = formData.get("name") as string

  await db.user.update({
    where: { id: params.id },
    data: { name }
  })

  return redirect(`/users/${params.id}`)
}

export default function UserDetail() {
  const { user } = useLoaderData<typeof loader>()
  const navigation = useNavigation()
  const isSubmitting = navigation.state === "submitting"

  return (
    <Form method="post">
      <input name="name" defaultValue={user.name} />
      <button type="submit" disabled={isSubmitting}>
        {isSubmitting ? "Saving..." : "Save"}
      </button>
    </Form>
  )
}
```

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Browser["Browser client"]
    Topic["Remix"]
    Server["Server and API"]
    Data["Database or cache"]
    Ops["Telemetry"]
    Browser -->|"uses"| Topic
    Topic -->|"routes to"| Server
    Server -->|"reads or writes"| Data
    Server -->|"emits"| Ops
```
