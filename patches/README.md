# KhanFliX Android TV patches

Each upstream file belongs to exactly one patch. New fork files live in
`app/src/main/java/com/nuvio/tv/fork/`.

| Patch | Feature | Files it owns |
|---|---|---|
| `01-khanflix-style.patch` | KhanFliX Style: indigo / gold / violet palette (on by default, Settings > Appearance), violet Continue Watching progress bars, play circle on Continue Watching cards | `fork/KhanFliXStyle.kt`, `NuvioApplication.kt`, `ui/theme/Theme.kt`, `ui/screens/settings/ThemeSettingsScreen.kt`, `ui/components/ContinueWatchingSection.kt` |
| `02-home-rows.patch` | KhanFliX Home rows: New Episodes (calendar, last 7 days), Because you watched, Top 10 Movies / Shows Today, Coming Soon (TMDB; needs `TMDB_API_KEY`) | `fork/KhanFliXHomeRows.kt`, `ui/screens/home/HomeViewModel.kt`, `ui/screens/home/HomeViewModelCatalogPipeline.kt` |
| `03-card-tags.patch` | Home cards: TOP 10 / NEW EPISODE / COMING SOON tags, big numbers on the Top 10 rows, gold frame and no caption on folder tiles, the Continue Watching play circle drawing (violet / gold in KhanFliX Style) | `fork/KhanFliXCardTags.kt`, `fork/KhanFliXLook.kt`, `ui/screens/home/ModernHomeRows.kt` |
