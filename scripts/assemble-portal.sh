#!/usr/bin/env bash
set -euo pipefail

generated="${1:?Usage: bash scripts/assemble-portal.sh GENERATED_ARTICLES NEW_PORTAL_DIRECTORY}"
stage="${2:?Provide a new portal directory}"
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

test -s "$generated/index.html"
test -s "$generated/feed.xml"
mkdir "$stage"
git -C "$root" archive HEAD | tar -x -C "$stage"
rm -r "$stage/blog" "$stage/articles"
cp -R "$generated" "$stage/blog"
python3 "$root/scripts/blog-routes.py" "$stage/blog" "$stage/articles"
rm -r "$stage/.github" "$stage/writing"

test -s "$stage/index.html"
test -s "$stage/blog/static/style.css"
test "$(cat "$stage/CNAME")" = jrtx.site
