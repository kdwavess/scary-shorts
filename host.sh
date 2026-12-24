#!/bin/sh
# Usage: sh host.sh 004=build/004-x/video.mp4 005=...
# Puts finished videos on the "videos" branch, replacing the last batch, and prints their public links.
set -e
ROOT="$(cd "$(dirname "$0")" && pwd)"; T=$(mktemp -d); URL=$(git -C "$ROOT" remote get-url origin); PIN=""
git init -q -b videos "$T"
for a in "$@"; do cp "$ROOT/${a#*=}" "$T/${a%%=*}.mp4"; done
echo "Temporary copies for uploading. Replaced every day." > "$T/README.md"
git -C "$T" add -A; git -C "$T" -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "Videos waiting to upload"
git -C "$T" push -q --force "$URL" videos 2>&1 | grep -v negotiation || true
SHA=$(git -C "$T" rev-parse HEAD); R=$(echo "$URL" | sed 's#.*github.com/##;s#.git$##')
[ "$(git ls-remote "$URL" refs/heads/videos | cut -f1)" = "$SHA" ] || { echo "PUSH FAILED"; exit 1; }
for a in "$@"; do U="https://raw.githubusercontent.com/$R/$SHA/${a%%=*}.mp4"; echo "$U $(curl -sIL -m 30 "$U" | grep -iE '^HTTP|content-length' | tr -d '\r' | tail -2 | tr '\n' ' ')"; done
rm -rf "$T"
