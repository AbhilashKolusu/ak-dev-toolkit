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
