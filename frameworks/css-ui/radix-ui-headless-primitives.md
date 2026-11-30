# Radix UI (Headless Primitives)

> Setup notes, examples, and practical guidance for Radix UI (Headless Primitives). Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Css Ui index](README.md)

**Best for**: Fully accessible, unstyled components — bring your own styles.

```bash
npm install @radix-ui/react-dialog @radix-ui/react-dropdown-menu
npm install @radix-ui/react-select @radix-ui/react-switch
```

```tsx
import * as Dialog from '@radix-ui/react-dialog'

function ConfirmDialog() {
  return (
    <Dialog.Root>
      <Dialog.Trigger asChild>
        <button>Open Dialog</button>
      </Dialog.Trigger>
      <Dialog.Portal>
        <Dialog.Overlay className="fixed inset-0 bg-black/50" />
        <Dialog.Content className="fixed left-1/2 top-1/2 -translate-x-1/2 -translate-y-1/2
                                    w-[450px] rounded-xl bg-white p-6 shadow-2xl">
          <Dialog.Title>Confirm Action</Dialog.Title>
          <Dialog.Description>Are you sure?</Dialog.Description>
          <div className="mt-4 flex gap-3 justify-end">
            <Dialog.Close asChild>
              <button>Cancel</button>
            </Dialog.Close>
            <button>Confirm</button>
          </div>
        </Dialog.Content>
      </Dialog.Portal>
    </Dialog.Root>
  )
}
```

---
