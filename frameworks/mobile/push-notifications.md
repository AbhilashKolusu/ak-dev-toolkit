# Push Notifications

> Setup notes, examples, and practical guidance for Push Notifications. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Mobile index](README.md)

## Expo Notifications
```bash
npx expo install expo-notifications
```

```typescript
import * as Notifications from 'expo-notifications'

async function registerForPush() {
  const { status } = await Notifications.requestPermissionsAsync()
  if (status !== 'granted') return

  const token = await Notifications.getExpoPushTokenAsync({
    projectId: 'your-project-id'
  })
  return token.data
}
```

## Firebase Cloud Messaging (FCM)
```bash
npx expo install @react-native-firebase/app @react-native-firebase/messaging
```

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["Mobile user"]
    App["Mobile application"]
    Topic["Push Notifications"]
    Native["Native platform services"]
    Api["Backend API"]
    User -->|"uses"| App
    App -->|"runs with"| Topic
    Topic -->|"bridges to"| Native
    App -->|"communicates with"| Api
```
