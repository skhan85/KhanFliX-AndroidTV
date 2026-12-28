# KhanFliX Android TV patches

Each upstream file belongs to exactly one patch. New fork files live in
`app/src/main/java/com/nuvio/tv/fork/`.

| Patch | Feature | Files it owns |
|---|---|---|
| `01-khanflix-style.patch` | KhanFliX Style: indigo / gold / violet palette (on by default, Settings > Appearance), violet Continue Watching progress bars, play circle on Continue Watching cards | `fork/KhanFliXStyle.kt`, `NuvioApplication.kt`, `ui/theme/Theme.kt`, `ui/screens/settings/ThemeSettingsScreen.kt`, `ui/components/ContinueWatchingSection.kt` |
| `02-home-rows.patch` | KhanFliX Home rows: New Episodes (calendar, last 7 days), Because you watched, Top 10 Movies / Shows Today, Coming Soon (TMDB; needs `TMDB_API_KEY`) | `fork/KhanFliXHomeRows.kt`, `ui/screens/home/HomeViewModel.kt`, `ui/screens/home/HomeViewModelCatalogPipeline.kt` |
| `03-card-tags.patch` | Home cards: TOP 10 / NEW EPISODE / COMING SOON tags, big numbers on the Top 10 rows, iPhone-style folder tiles (folder backdrop, dark fade, name on the picture, gold frame, no caption), the Continue Watching play circle drawing (violet / gold in KhanFliX Style) | `fork/KhanFliXCardTags.kt`, `fork/KhanFliXLook.kt`, `ui/screens/home/ModernHomeRows.kt` |
| `04-family-speed.patch` | Faster playback start, ported from [Brandon168/NuvioTV](https://github.com/Brandon168/NuvioTV) (Nuvio Family, `family` branch, on the same 1.2.0-beta.10): source search prefetched while a Continue Watching tile or Play button has focus, the auto-play stream's head and Matroska Cues preloaded, frame-rate switch overlapped with player start-up (measured 4.45 s -> 2.12 s on an onn 4K Pro); seek preview thumbnails; fall back to the next source when one fails or answers with an error clip; resume-point and search-cache fixes; voice search retry; `nuvio://play` deep link. Family's updater, app-health reporter and branding are left out. | player files, `ContinueWatchingStreamPrefetch.kt`, `StreamStartupPreloader.kt`, `SeekThumbnail*.kt`, `ErrorClipDetection.kt`, `VoiceSearch.kt` and the other files listed in the patch |
| `05-profile-fixes.patch` | Folder sync writes to the profile it pulled for: switching profiles while a sync was in flight copied one profile's folders into the other (e.g. adult folders into Kids) | `data/local/CollectionsDataStore.kt`, `core/sync/CollectionSyncService.kt` |
