# Publishing

> Setup notes, examples, and practical guidance for Publishing. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Mobile index](README.md)

## App Store (iOS) via EAS
```bash
eas submit --platform ios
```

## Google Play via EAS
```bash
eas submit --platform android
```

## Flutter
```bash
# Build signed APK/AAB
flutter build appbundle
# Upload via Google Play Console

# iOS — open in Xcode, archive, distribute
open ios/Runner.xcworkspace
```

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["Mobile user"]
    App["Mobile application"]
    Topic["Publishing"]
    Native["Native platform services"]
    Api["Backend API"]
    User -->|"uses"| App
    App -->|"runs with"| Topic
    Topic -->|"bridges to"| Native
    App -->|"communicates with"| Api
```
