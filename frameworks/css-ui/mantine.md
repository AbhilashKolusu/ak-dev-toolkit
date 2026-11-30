# Mantine

> Setup notes, examples, and practical guidance for Mantine. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Css Ui index](README.md)

**Best for**: Full-featured React UI with 100+ components, hooks library.

```bash
npm install @mantine/core @mantine/hooks @mantine/form @mantine/dates
npm install @mantine/notifications @mantine/modals
```

```tsx
import { MantineProvider, Button, TextInput, Select, Group } from '@mantine/core'
import { useForm } from '@mantine/form'

function App() {
  return (
    <MantineProvider>
      <MyForm />
    </MantineProvider>
  )
}

function MyForm() {
  const form = useForm({
    initialValues: { email: '', role: '' },
    validate: {
      email: (value) => (/^\S+@\S+$/.test(value) ? null : 'Invalid email'),
    },
  })

  return (
    <form onSubmit={form.onSubmit((values) => console.log(values))}>
      <TextInput label="Email" {...form.getInputProps('email')} />
      <Select label="Role" data={['Admin', 'User']} {...form.getInputProps('role')} />
      <Group justify="flex-end" mt="md">
        <Button type="submit">Submit</Button>
      </Group>
    </form>
  )
}
```

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["User"]
    Browser["Browser runtime"]
    Topic["Mantine"]
    Api["Application API"]
    State["Data and UI state"]
    User -->|"uses"| Browser
    Browser -->|"renders"| Topic
    Topic -->|"calls"| Api
    Api -->|"updates"| State
```
