# Mobile Frameworks — Setup & Reference

Updated: November 2026

> **Version note:** The version numbers and package APIs in the examples below can age quickly. Use the current framework installer, its compatibility matrix, and official upgrade guides when starting or updating an app.

| Approach | Current guide |
|---|---|
| React Native / Expo | [React Native](https://reactnative.dev/docs/getting-started) · [Expo](https://docs.expo.dev/) |
| Flutter | [Flutter documentation](https://docs.flutter.dev/) |
| iOS native | [SwiftUI](https://developer.apple.com/xcode/swiftui/) |
| Android native | [Jetpack Compose](https://developer.android.com/compose) |

---

## Individual guides

| Guide | Contents |
|---|---|
| [React Native with Expo](react-native-with-expo.md) | Cross-platform iOS and Android apps using JavaScript/TypeScript and native bridges. |
| [Flutter](flutter.md) | Cross-platform UI using Dart, with native integration through plugins. |
| [SwiftUI](swiftui.md) | Native Apple-platform UI development. |
| [Jetpack Compose](jetpack-compose.md) | Declarative native Android UI development. |
| [Kotlin Multiplatform](kotlin-multiplatform.md) | Share Kotlin code across supported platforms. |
| [UI Component Libraries for React Native](ui-component-libraries-for-react-native.md) | Choose reusable UI packages while preserving accessibility and native behavior. |
| [State Management for Mobile](state-management-for-mobile.md) | Manage local, remote, and persisted application state. |
| [Push Notifications](push-notifications.md) | Plan notification providers, consent, delivery, and platform-specific setup. |
| [OTA Updates](ota-updates.md) | Deliver eligible app updates within each platform's store and runtime rules. |
| [Publishing](publishing.md) | Prepare signing, testing, store metadata, and release workflows. |

Mobile toolchains are platform-sensitive: iOS build/signing requires Apple's supported environment, while Android setup uses Android Studio/SDK tooling. Check each framework's current OS and plugin matrix before choosing.
