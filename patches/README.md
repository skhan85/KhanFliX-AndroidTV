# KhanFliX Android TV patches

Since Jan 2027 these apply to **Nuvio Arc** (ysosrs123/NuvioTV-Fork, built at its newest `*-arc.*` tag;
`BASE` is 1.2.0-arc.10.2). Before that they applied to official NuvioMedia/NuvioTV (see git history).

Each upstream file belongs to exactly one patch. New fork files live in
`app/src/main/java/com/nuvio/tv/fork/`.

| Patch | Feature | Files it owns |
|---|---|---|
| `01-khanflix-style.patch` | KhanFliX Style: indigo / gold / violet palette (on by default, Settings > Appearance), play circle on Continue Watching cards; Appearance row opening the onn's hidden picture / AI upscaling screen | `fork/KhanFliXStyle.kt`, `fork/KhanFliXDeviceSettings.kt`, `NuvioApplication.kt`, `ui/theme/Theme.kt`, `ui/screens/settings/ThemeSettingsScreen.kt`, `ui/components/ContinueWatchingSection.kt` |
| `02-home-rows.patch` | KhanFliX Home rows: Because you watched, Top 10 Movies / Shows Today (movies only once out on digital, disc or TV), Coming Soon (TMDB; needs `TMDB_API_KEY`); Kids profiles (name contains "kid") get G/PG and TV-Y..TV-PG titles only. (New Episodes is left to Arc's own Coming up row.) | `fork/KhanFliXHomeRows.kt`, `ui/screens/home/HomeViewModel.kt`, `ui/screens/home/HomeViewModelCatalogPipeline.kt` |
| `03-card-tags.patch` | Home cards: TOP 10 / NEW EPISODE / COMING SOON tags, big numbers on the Top 10 rows, iPhone-style folder tiles (folder backdrop, dark fade, name on the picture, gold frame, no caption), the Continue Watching play circle drawing (violet / gold in KhanFliX Style) | `fork/KhanFliXCardTags.kt`, `fork/KhanFliXLook.kt`, `ui/screens/home/ModernHomeRows.kt` |
| ~~`04-family-speed.patch`~~ | Dropped on Arc: Arc has its own faster start, seek thumbnails and source fallback. (Hold OK for 2x went with it; its hooks lived in `PlayerScreen.kt`.) | - |
| `05-profile-fixes.patch` | Folder sync writes to the profile it pulled for: switching profiles while a sync was in flight copied one profile's folders into the other (e.g. adult folders into Kids) | `data/local/CollectionsDataStore.kt`, `core/sync/CollectionSyncService.kt` |
| `06-notflix-ideas.patch` | Ideas from Notflix 1.1 (DaoeZ/notflix): sources the TV can't show (Dolby Vision-only, HDR, 4K beyond the screen) go to the end of each add-on's list and auto-play skips them; sources tagged only with other audio languages go after yours; a "Last used" tag on sources played before; a "What to watch today?" Home row (Surprise me, Top rated, Under 100 minutes, Animation, Feel-good, Thrills) that picks from the profile's own Home | `fork/KhanFliXSources.kt`, `fork/KhanFliXHoldSpeed.kt`, `fork/KhanFliXPicker.kt`, `core/player/StreamAutoPlaySelector.kt`, `data/local/StreamLinkCacheDataStore.kt`, `ui/screens/stream/StreamScreen.kt`, `ui/screens/home/HomeScreen.kt` |
| `07-updater.patch` | Arc's updater only takes APKs named `app-full-<abi>-release.apk`; it also takes KhanFliX's `KhanFliX-TV-<abi>.apk` | `updater/AbiSelector.kt` (full flavour) |
| `08-trackers.patch` | Settings > Tracking lists only Simkl and WeTrakr (KhanFliX's builds ship sign-in for those two: repo secrets `SIMKL_CLIENT_ID`, `WETRAKR_CLIENT_ID`); Trakt, MDBList and Floppy show only on a profile already signed in to them | `fork/KhanFliXTrackers.kt`, `ui/screens/settings/TrackingSettingsScreen.kt` |
