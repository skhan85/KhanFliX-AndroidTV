#!/usr/bin/env python3
"""Rename Nuvio Arc (Android TV) to KhanFliX and point its in-app updater at this repo.

Run on a checked-out ysosrs123/NuvioTV-Fork (Nuvio Arc) tree after the patches are applied:

    python3 branding/rebrand.py androidtv <source> --build 21 --upstream-tag 1.2.0-arc.10.2

Also works on an official NuvioMedia/NuvioTV tree (the base until Jan 2027).

What it changes:
  * the launcher name ("Nuvio" -> "KhanFliX") in every values*/strings.xml that sets app_name
  * the launcher icon (mipmap-*/ic_launcher.png) and the TV banner (mipmap-xhdpi/banner.png,
    plus a sharper mipmap-xxxhdpi copy)
  * the start-up screen: KhanFliX symbol on navy instead of Nuvio's logo and its Lottie animation
  * the Nuvio wordmark (sidebar, profile screen, updates) -> the KhanFliX wordmark
  * "Nuvio" -> "KhanFliX" in on-screen text about the app itself; text about the Nuvio account,
    Nuvio Sync, supporting the Nuvio project and the licences keeps the Nuvio name
  * BuildConfig GITHUB_OWNER / GITHUB_REPO, so Settings > Updates finds KhanFliX releases
  * versionName / versionCode, so every build installs over the last one
  * on Arc: the application id back to com.nuvio.tv (Arc uses com.nuvio.tv.test), so KhanFliX
    keeps installing over the KhanFliX already on the box, signed with the same key

Storage keys and backend URLs stay as upstream has them.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
ASSETS = HERE / "assets"
APP_NAME = "KhanFliX"
GITHUB_OWNER = "skhan85"
GITHUB_REPO = "KhanFliX-AndroidTV"
ICON_SIZES = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}


class RebrandError(RuntimeError):
    pass


def rename_app(res: Path) -> int:
    changed = 0
    pattern = re.compile(r'(<string name="app_name"[^>]*>)([^<]*)(</string>)')
    for strings in sorted(res.glob("values*/strings.xml")):
        text = strings.read_text(encoding="utf-8")
        new = pattern.sub(lambda m: m.group(1) + APP_NAME + m.group(3), text)
        if new != text:
            strings.write_text(new, encoding="utf-8")
            changed += 1
    if changed == 0:
        raise RebrandError("no app_name string found to rename")
    return changed


def install_artwork(res: Path) -> None:
    icon = Image.open(ASSETS / "icon-1024.png").convert("RGB")
    for density, size in ICON_SIZES.items():
        folder = res / f"mipmap-{density}"
        target = folder / "ic_launcher.png"
        if not target.exists():
            raise RebrandError(f"missing {target}")
        icon.resize((size, size), Image.LANCZOS).save(target)
    # Arc draws its default launcher icon as an adaptive icon, which would win over the PNGs on
    # Android 8+: drop those two files so the KhanFliX PNG shows. (Arc's other icon choices stay.)
    for adaptive in ("mipmap-anydpi-v26", "mipmap-anydpi-v33"):
        (res / adaptive / "ic_launcher.xml").unlink(missing_ok=True)
    banner = Image.open(ASSETS / "banner-640x360.png").convert("RGB")
    # Official ships banner.png, Arc banner.webp: keep whichever the tree has.
    target = next((res / "mipmap-xhdpi" / f"banner.{ext}" for ext in ("png", "webp")
                   if (res / "mipmap-xhdpi" / f"banner.{ext}").exists()), None)
    if target is None:
        raise RebrandError(f"missing {res / 'mipmap-xhdpi'}/banner.png or banner.webp")
    fmt = "WEBP" if target.suffix == ".webp" else "PNG"
    banner.resize((320, 180), Image.LANCZOS).save(target, fmt)
    (res / "mipmap-xxxhdpi").mkdir(exist_ok=True)
    banner.save(res / "mipmap-xxxhdpi" / target.name, fmt)


SPLASH_BACKGROUND = "#0B0B1B"  # KhanFliX navy, as on iPhone
# Strings that keep "Nuvio": the account and its sync service, supporting the Nuvio project,
# credits and licences, and the name of a Nuvio feature.
KEEP_NUVIO_KEYS = re.compile(
    r"sync|support|sponsor|patreon|membership|contributor|donate|licen|attribution|auth|account"
    r"|login|sign_?in|sign_?out|logged|nuvio_focus|source_nuvio|qr|about_nuvio|credits"
    r"|made_with_love",  # About's credit line keeps "Nuvio Arc by ysosrs123"
    re.I,
)
KEEP_NUVIO_TEXT = re.compile(r"Nuvio (Sync|account|TV|Media|Supporter|servers?|web panel)|nuvio\.tv|Support Nuvio")


def rename_ui_strings(res: Path) -> int:
    pattern = re.compile(r'(<string name="([^"]+)"[^>]*>)([^<]*)(</string>)')
    changed = 0

    def repl(m: re.Match) -> str:
        nonlocal changed
        key, body = m.group(2), m.group(3)
        if key == "app_name" or KEEP_NUVIO_KEYS.search(key) or KEEP_NUVIO_TEXT.search(body):
            return m.group(0)
        new = re.sub(r"\bNuvio\b", APP_NAME, body)
        new = new.replace(f"{APP_NAME} Arc", APP_NAME)  # Arc: "Nuvio Arc" is the app itself
        if new != body:
            changed += 1
        return m.group(1) + new + m.group(4)

    for strings in sorted(res.glob("values*/strings.xml")):
        text = strings.read_text(encoding="utf-8")
        new = pattern.sub(repl, text)
        if new != text:
            strings.write_text(new, encoding="utf-8")
    return changed


def install_startup_branding(res: Path) -> None:
    drawables = res / "drawable-nodpi"
    wordmarks = sorted(drawables.glob("app_logo_wordmark*.png")) + sorted(drawables.glob("app_logo_wordmark*.webp"))
    if not wordmarks:
        raise RebrandError("no drawable-nodpi/app_logo_wordmark*.png/.webp; upstream moved its logo")
    wordmark = Image.open(ASSETS / "wordmark-1085x344.png").convert("RGBA")
    for target in wordmarks:
        size = Image.open(target).size
        fmt = "WEBP" if target.suffix == ".webp" else "PNG"
        wordmark.resize(size, Image.LANCZOS).save(target, fmt, **({"lossless": True} if fmt == "WEBP" else {}))
    # Official has a splash logo; Arc draws its start-up in the window and has none.
    splashes = sorted(drawables.glob("ic_splash_logo*.webp"))
    symbol = Image.open(ASSETS / "splash-symbol-770.png").convert("RGBA")
    for target in splashes:
        size = Image.open(target).size
        symbol.resize(size, Image.LANCZOS).save(target, "WEBP", lossless=True)
    # No Nuvio Lottie animation: the system splash with the KhanFliX symbol shows instead.
    themes = res / "values" / "themes.xml"
    text = themes.read_text(encoding="utf-8")
    new = re.sub(r'\s*<item name="launchAnimation">@raw/[^<]*</item>', "", text)
    themes.write_text(new, encoding="utf-8")
    colors = res / "values" / "colors.xml"
    text = colors.read_text(encoding="utf-8")
    new, count = re.subn(r'(<color name="splash_background">)[^<]*(</color>)',
                         rf"\g<1>{SPLASH_BACKGROUND}\2", text)
    if count != 1:
        raise RebrandError("splash_background colour not found")
    colors.write_text(new, encoding="utf-8")


def set_build_fields(gradle: Path, version_name: str | None, version_code: int | None) -> None:
    text = gradle.read_text(encoding="utf-8")

    def replace(pattern: str, value: str, what: str) -> None:
        nonlocal text
        new, count = re.subn(pattern, value, text, count=1)
        if count != 1:
            raise RebrandError(f"could not set {what} in {gradle.name}")
        text = new

    replace(r'buildConfigField\("String", "GITHUB_OWNER", "\\"[^"\\]*\\""\)',
            f'buildConfigField("String", "GITHUB_OWNER", "\\\\"{GITHUB_OWNER}\\\\"")', "GITHUB_OWNER")
    replace(r'buildConfigField\("String", "GITHUB_REPO", "\\"[^"\\]*\\""\)',
            f'buildConfigField("String", "GITHUB_REPO", "\\\\"{GITHUB_REPO}\\\\"")', "GITHUB_REPO")
    # Arc: the repo's later name, also used for release downloads.
    text = re.sub(r'buildConfigField\("String", "GITHUB_REPO_NEW_NAME", "\\"[^"\\]*\\""\)',
                  f'buildConfigField("String", "GITHUB_REPO_NEW_NAME", "\\\\"{GITHUB_REPO}\\\\"")', text)
    # Arc: com.nuvio.tv.test -> com.nuvio.tv, the id KhanFliX has always installed as.
    text = text.replace('applicationId = "com.nuvio.tv.test"', 'applicationId = "com.nuvio.tv"')
    # Official: versionName = "1.2.0". Arc: versionName = providers.gradleProperty(...) ?: "...".
    if version_name:
        replace(r'versionName = [^\n]+', f'versionName = "{version_name}"', "versionName")
    if version_code:
        replace(r"versionCode = [^\n]+", f"versionCode = {version_code}", "versionCode")
    gradle.write_text(text, encoding="utf-8")


def upstream_version(gradle: Path) -> tuple[str, int]:
    text = gradle.read_text(encoding="utf-8")
    name = re.search(r'versionName = "([^"]*)"', text)
    code = re.search(r"versionCode = (\d+)", text)
    if not name or not code:
        raise RebrandError("upstream versionName/versionCode not found")
    return name.group(1), int(code.group(1))


def arc_version(tag: str, build: int) -> tuple[str, int]:
    """KhanFliX build `build` of Nuvio Arc `tag` (1.2.0-arc.10.2 -> 1.2.0-k.21, 20000021).

    The name keeps the -k.N form of the official-based builds, so the updater of a KhanFliX
    already installed sees it as newer (k.21 > k.20). The code is 20000000 + build, above every
    official-based code (1091xxxx for 1.2.0) and growing with each build.
    """
    if build < 1 or build >= 10000:
        raise RebrandError("build number must be 1..9999")
    core = re.match(r"v?(\d+\.\d+\.\d+)", tag)
    if not core:
        raise RebrandError(f"not a version tag: {tag}")
    return f"{core.group(1)}-k.{build}", 20_000_000 + build


def fork_version(upstream_name: str, upstream_code: int, build: int) -> tuple[str, int]:
    """KhanFliX build `build` of upstream `upstream_name`.

    Prereleases gain a numeric part (1.2.0-beta.10 -> 1.2.0-beta.10.37); stable versions gain
    -k.N (1.2.0 -> 1.2.0-k.37), which sorts after every 1.2.0 beta in the updater's semver order.
    The code is upstream's times 10000 plus the build, so it always grows.
    """
    if build < 1 or build >= 10000:
        raise RebrandError("build number must be 1..9999")
    name = f"{upstream_name}.{build}" if "-" in upstream_name else f"{upstream_name}-k.{build}"
    return name, upstream_code * 10000 + build


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("platform", choices=["androidtv"])
    parser.add_argument("source")
    parser.add_argument("--build", type=int, help="KhanFliX build number (sets versionName/versionCode)")
    parser.add_argument("--upstream-tag", help="the Arc tag being built (Arc's gradle file has no real version)")
    args = parser.parse_args(argv)

    source = Path(args.source)
    res = source / "app" / "src" / "main" / "res"
    gradle = source / "app" / "build.gradle.kts"
    try:
        renamed = rename_app(res)
        install_artwork(res)
        install_startup_branding(res)
        ui_strings = rename_ui_strings(res)
        name = code = None
        if args.build and args.upstream_tag and "-arc" in args.upstream_tag:
            name, code = arc_version(args.upstream_tag, args.build)
        elif args.build:
            name, code = fork_version(*upstream_version(gradle), args.build)
        set_build_fields(gradle, name, code)
    except RebrandError as error:
        print(f"rebrand: {error}", file=sys.stderr)
        return 1
    print(f"rebrand: app name set in {renamed} file(s); {ui_strings} on-screen strings renamed; "
          f"artwork, wordmark and start-up screen installed; updater -> {GITHUB_OWNER}/{GITHUB_REPO}")
    if name:
        print(f"rebrand: version {name} ({code})")
        print(f"version_name={name}")
        print(f"version_code={code}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
