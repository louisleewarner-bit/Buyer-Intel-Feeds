#!/usr/bin/env bash
# Zip each skill folder for upload to the Claude app (Settings > Capabilities > Skills).
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p dist
for d in */; do
  d=${d%/}
  [ -f "$d/SKILL.md" ] || continue
  rm -f "dist/$d.zip"
  zip -qr "dist/$d.zip" "$d" -x '*/__pycache__/*' '*.pyc'
done
ls dist
