# KhanFliX TV for Android TV / Google TV (Saad's fork of Nuvio TV)

This repo builds KhanFliX for Android TV and Google TV boxes: Nuvio Arc (ysosrs123/NuvioTV-Fork) at its
newest release tag plus Saad's patches, renamed to KhanFliX at build time. (Until Jan 2027 the base was
official NuvioMedia/NuvioTV.) The app itself is not stored
here. Sibling repos: skhan85/NuvioMobile (iPhone), skhan85/NuvioTV (Apple TV), skhan85/NuvioTV-Next-.

## How a build is made

- `patches/*.patch` holds the fork's changes, grouped by FILE: every upstream file the fork edits
  belongs to exactly one patch, so no file may appear in two patches. `patches/README.md` maps
  features to patches. New fork files live under `app/src/main/java/com/nuvio/tv/fork/`.
- `patches/BASE` is the full upstream SHA the patches were made against.
- `scripts/newest_upstream_tag.py` picks upstream's newest release tag (betas included).
- `scripts/rebase_patches.py` applies the patches on BASE and rebases them onto the tag being
  built; a real conflict exits with code 2. It is a copy of the script in skhan85/NuvioMobile and
  skhan85/NuvioTV (those two are kept byte-identical; keep this one in step when they change).
- `branding/rebrand.py androidtv <source> --build N --upstream-tag <arc tag>` renames the app to
  KhanFliX, installs the icon and TV banner, points the in-app updater at this repo, sets the
  application id back to `com.nuvio.tv` (Arc uses `com.nuvio.tv.test`) so it installs over KhanFliX,
  and sets the version (`1.2.0-arc.10.2` -> `1.2.0-k.N`, code 20000000+N). Releases carry
  `<!-- nuvio-fork-version-code: CODE -->`, which Arc's updater reads. Storage keys and backend
  URLs stay as upstream has them.

## Workflow (`.github/workflows/khanflix-release.yml`)

Daily at 09:17 UTC, on push of patches/branding/scripts, and by hand. Linux only (no Mac). Builds
`assembleFullRelease`, signs with the repo's key and publishes `v<version>` with the APKs renamed
`KhanFliX-TV-<abi>.apk`. The app's own updater (Settings > Updates) installs new releases.

Secrets: `KHANFLIX_KEYSTORE_BASE64`, `KHANFLIX_KEYSTORE_PASSWORD` (alias `khanflix`) — every
release must be signed with this same key or Android refuses the update. `TMDB_API_KEY` optional.

## Rules

- Saad edits the workflows himself; don't undo his changes to them.
- Never force-push, and never delete releases, tags or branches.
- Fork code goes in `fork/` files where possible, so patches touch busy upstream files as little
  as possible. Comments on fork changes start with `Fork:`.
- Never put keys or secrets in commits or messages.
- Compile check on Linux: `./gradlew :app:compileFullReleaseKotlin` in a patched upstream tree.
