#!/usr/bin/env bash
# KhanFliX Android TV: check that patches/ still go onto upstream's newest release tag (or a given
# tag), the way khanflix-release.yml applies them, then that the rebrand runs. Linux, no Gradle.
# Used by Saad's VPS agent before it pushes an automatic fix, and handy by hand:
#   scripts/check_patches.sh            # newest upstream tag
#   scripts/check_patches.sh <tag>      # a given tag
set -euo pipefail
fork="$(cd "$(dirname "$0")/.." && pwd)"
url="$(sed -n 's/^  UPSTREAM_URL: *//p' "${fork}/.github/workflows/khanflix-release.yml" | head -n1 | tr -d '"')"
tag="${1:-$(python3 "${fork}/scripts/newest_upstream_tag.py" "${url}")}"
work="$(mktemp -d)"
trap 'rm -rf "${work}"' EXIT

git clone -q --filter=blob:none --no-checkout "${url}" "${work}/upstream"
git -C "${work}/upstream" checkout -q "refs/tags/${tag}"
git -C "${work}/upstream" config user.name "KhanFliX check"
git -C "${work}/upstream" config user.email "khanflix@users.noreply.github.com"
echo "upstream ${tag}"

python3 "${fork}/scripts/rebase_patches.py" apply --repo "${work}/upstream" --patches "${fork}/patches" >"${work}/apply.log" 2>&1 \
  || { echo "FAIL: patches don't apply to ${tag}"; tail -n 30 "${work}/apply.log"; exit 1; }
if grep -rIl --exclude-dir=.git -e '^<<<<<<< ' -e '^>>>>>>> ' "${work}/upstream" >/dev/null; then
  echo "FAIL: conflict markers in the patched tree"; exit 1
fi
if python3 -c 'import PIL' 2>/dev/null; then
  python3 "${fork}/branding/rebrand.py" androidtv "${work}/upstream" --build 1 --upstream-tag "${tag}" >"${work}/brand.log" 2>&1 \
    || { echo "FAIL: rebrand"; tail -n 20 "${work}/brand.log"; exit 1; }
  echo "OK: $(ls "${fork}"/patches/*.patch | wc -l) patches apply to ${tag} and the rebrand runs"
else
  echo "OK: $(ls "${fork}"/patches/*.patch | wc -l) patches apply to ${tag} (rebrand skipped: no Pillow)"
fi
