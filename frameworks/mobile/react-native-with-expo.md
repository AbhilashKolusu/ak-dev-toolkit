# React Native with Expo

> Setup notes, examples, and practical guidance for React Native with Expo. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Mobile index](README.md)

**Best for**: Cross-platform iOS & Android with JavaScript/TypeScript.

## Expo (Recommended for new projects)

```bash
npx create-expo-app@latest my-app --template
cd my-app

# Start dev server
npx expo start

# Run on device
npx expo start --ios
npx expo start --android

# Build for production (EAS)
npm install -g eas-cli
eas build --platform ios
eas build --platform android
```

**Project structure**:
```
my-app/
├── app/                    # Expo Router (file-based routing)
│   ├── _layout.tsx         # Root layout
│   ├── index.tsx           # Home screen
│   ├── (tabs)/
│   │   ├── _layout.tsx     # Tab navigator
│   │   ├── home.tsx
│   │   └── profile.tsx
│   └── [id].tsx            # Dynamic route
├── components/
├── hooks/
├── constants/
├── assets/
├── app.json
└── package.json
```

**Expo Router** (file-based navigation):
```typescript
// app/(tabs)/_layout.tsx
import { Tabs } from 'expo-router'
import { Ionicons } from '@expo/vector-icons'

export default function TabLayout() {
  return (
    <Tabs>
      <Tabs.Screen
        name="home"
        options={{
          title: 'Home',
          tabBarIcon: ({ color }) => <Ionicons name="home" color={color} size={24} />
        }}
      />
      <Tabs.Screen
        name="profile"
        options={{
          title: 'Profile',
          tabBarIcon: ({ color }) => <Ionicons name="person" color={color} size={24} />
        }}
      />
    </Tabs>
  )
}
```

**`app.json` config**:
```json
{
  "expo": {
    "name": "My App",
    "slug": "my-app",
    "version": "1.0.0",
    "orientation": "portrait",
    "icon": "./assets/icon.png",
    "splash": {
      "image": "./assets/splash.png",
      "backgroundColor": "#000000"
    },
    "ios": {
      "bundleIdentifier": "com.myco.myapp",
      "supportsTablet": true
    },
    "android": {
      "package": "com.myco.myapp",
      "adaptiveIcon": {
        "foregroundImage": "./assets/adaptive-icon.png",
        "backgroundColor": "#000000"
      }
    },
    "plugins": ["expo-router"]
  }
}
```

## Essential Expo packages

```bash
# Navigation
npx expo install expo-router react-native-safe-area-context react-native-screens

# UI
npx expo install @expo/vector-icons expo-linear-gradient expo-blur

# Storage
npx expo install expo-secure-store @react-native-async-storage/async-storage

# Media
npx expo install expo-camera expo-image-picker expo-media-library

# Notifications
npx expo install expo-notifications

# Auth
npx expo install expo-auth-session expo-web-browser

# Gestures & Animations
npx expo install react-native-gesture-handler react-native-reanimated

# Maps
npx expo install react-native-maps expo-location
```

---

## Bare React Native (without Expo)

```bash
npx @react-native-community/cli@latest init MyApp --template react-native-template-typescript
cd MyApp

# iOS
npx pod-install
npx react-native run-ios

# Android
npx react-native run-android
```

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["Mobile user"]
    App["Mobile application"]
    Topic["React Native with Expo"]
    Native["Native platform services"]
    Api["Backend API"]
    User -->|"uses"| App
    App -->|"runs with"| Topic
    Topic -->|"bridges to"| Native
    App -->|"communicates with"| Api
```
