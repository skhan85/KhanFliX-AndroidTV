# KhanFliX Android TV patches

Each upstream file belongs to exactly one patch. New fork files live in
`app/src/main/java/com/nuvio/tv/fork/`.

| Patch | Feature | Files it owns |
|---|---|---|
| `01-khanflix-style.patch` | KhanFliX Style: indigo / gold / violet palette (on by default, Settings > Appearance), violet Continue Watching progress bars | `fork/KhanFliXStyle.kt`, `NuvioApplication.kt`, `ui/theme/Theme.kt`, `ui/screens/settings/ThemeSettingsScreen.kt`, `ui/components/ContinueWatchingSection.kt` |
| `02-home-rows.patch` | KhanFliX Home rows: Because you watched, Top 10 Movies / Shows Today, Coming Soon (TMDB; needs `TMDB_API_KEY`) | `fork/KhanFliXHomeRows.kt`, `ui/screens/home/HomeViewModel.kt`, `ui/screens/home/HomeViewModelCatalogPipeline.kt` |
| `03-card-tags.patch` | TOP 10 / COMING SOON tags on Home posters (violet in KhanFliX Style) | `fork/KhanFliXCardTags.kt`, `ui/screens/home/ModernHomeRows.kt` |
