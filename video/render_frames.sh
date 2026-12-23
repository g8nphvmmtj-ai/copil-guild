#!/usr/bin/env bash
# Render the HTML frames to PNG with headless Chrome. Usage: render_frames.sh <file.html>...
set -u; P=$(mktemp -d -p "$HOME/.cache"); trap 'rm -rf "$P"' EXIT
for f in "$@"; do a=$(readlink -f "$f"); S=1920,1080; case "$f" in *cover*) S=1000,420;; esac
timeout 35 google-chrome --headless=new --no-first-run --disable-gpu --disable-background-networking --disable-sync --hide-scrollbars --user-data-dir="$P" --window-size=$S --timeout=6000 --screenshot="${a%.html}.png" "file://$a" >/dev/null 2>&1 && echo "ok $(basename "$f")" || echo "FAIL $f"; done
