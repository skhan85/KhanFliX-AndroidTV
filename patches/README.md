# KhanFliX Android TV patches

Each upstream file belongs to exactly one patch. New fork files live in
`app/src/main/java/com/nuvio/tv/fork/`.

| Patch | Feature | Files it owns |
|---|---|---|
| `01-khanflix-style.patch` | KhanFliX Style: indigo / gold / violet palette (on by default, Settings > Appearance), violet Continue Watching progress bars | `fork/KhanFliXStyle.kt`, `NuvioApplication.kt`, `ui/theme/Theme.kt`, `ui/screens/settings/ThemeSettingsScreen.kt`, `ui/components/ContinueWatchingSection.kt` |
