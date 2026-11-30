# DaisyUI

> Setup notes, examples, and practical guidance for DaisyUI. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Css Ui index](README.md)

**Best for**: Tailwind component library with semantic class names.

```bash
npm install daisyui
```

```js
// tailwind.config.js
plugins: [require("daisyui")],
daisyui: {
  themes: ["light", "dark", "cupcake", "cyberpunk"]
}
```

```html
<button class="btn btn-primary">Button</button>
<div class="card bg-base-100 shadow-xl">
  <div class="card-body">
    <h2 class="card-title">Card Title</h2>
    <p>Content</p>
  </div>
</div>
<label class="input input-bordered flex items-center gap-2">
  <input type="text" class="grow" placeholder="Search" />
</label>
```

---
