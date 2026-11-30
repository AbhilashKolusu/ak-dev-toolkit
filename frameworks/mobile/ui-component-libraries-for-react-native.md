# UI Component Libraries for React Native

> Setup notes, examples, and practical guidance for UI Component Libraries for React Native. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Mobile index](README.md)

| Library | Best For |
|---|---|
| NativeWind | Tailwind CSS syntax for RN |
| React Native Paper | Material Design |
| Gluestack UI | Universal UI components |
| Tamagui | Cross-platform, performance |
| Shoutem UI | Component library |

**NativeWind setup**:
```bash
npm install nativewind tailwindcss
npx tailwindcss init

# babel.config.js — add preset: 'nativewind/babel'
```

```typescript
// Usage
<View className="flex-1 items-center justify-center bg-white">
  <Text className="text-2xl font-bold text-blue-600">Hello</Text>
  <Pressable className="mt-4 px-6 py-3 bg-blue-500 rounded-full">
    <Text className="text-white font-semibold">Press me</Text>
  </Pressable>
</View>
```

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["Mobile user"]
    App["Mobile application"]
    Topic["UI Component Libraries for React Native"]
    Native["Native platform services"]
    Api["Backend API"]
    User -->|"uses"| App
    App -->|"runs with"| Topic
    Topic -->|"bridges to"| Native
    App -->|"communicates with"| Api
```
