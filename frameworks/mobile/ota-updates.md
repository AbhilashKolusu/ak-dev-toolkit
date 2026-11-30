# OTA Updates

> Setup notes, examples, and practical guidance for OTA Updates. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Mobile index](README.md)

```bash
# Expo EAS Update (recommended)
npm install expo-updates
eas update --branch production --message "Fix crash"

# CodePush (Microsoft)
npm install react-native-code-push
```

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["Mobile user"]
    App["Mobile application"]
    Topic["OTA Updates"]
    Native["Native platform services"]
    Api["Backend API"]
    User -->|"uses"| App
    App -->|"runs with"| Topic
    Topic -->|"bridges to"| Native
    App -->|"communicates with"| Api
```
