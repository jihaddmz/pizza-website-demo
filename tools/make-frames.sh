#!/usr/bin/env bash
# Turn Google Flow exports into site assets.
#   tools/make-frames.sh story.mp4 [hero.mp4]
# story.mp4 -> assets/frames/0001.webp... + manifest.json (scrubbed by scroll)
# hero.mp4  -> assets/hero.mp4 (muted, web-optimised loop)
set -euo pipefail
story=${1:?usage: tools/make-frames.sh story.mp4 [hero.mp4]}
hero=${2:-}
cd "$(dirname "$0")/.."
command -v ffmpeg >/dev/null || { echo "ffmpeg is required (brew install ffmpeg / apt install ffmpeg)"; exit 1; }

out=assets/frames
rm -rf "$out" && mkdir -p "$out"
# 24 fps, 1280px wide: smooth scrubbing at ~5-10 MB total. Raise -quality for sharper frames.
ffmpeg -loglevel error -i "$story" -an -vf "fps=24,scale=1280:-2" -c:v libwebp -quality 72 "$out/%04d.webp"
count=$(ls "$out"/*.webp | wc -l | tr -d ' ')
[ "$count" -gt 0 ] || { echo "no frames extracted"; exit 1; }
echo "{\"count\": $count, \"ext\": \"webp\"}" > "$out/manifest.json"
echo "story: $count frames, $(du -sh "$out" | cut -f1)"

if [ -n "$hero" ]; then
  ffmpeg -loglevel error -y -i "$hero" -an -vf "scale=1600:-2" -c:v libx264 -crf 26 -preset slow -pix_fmt yuv420p -movflags +faststart assets/hero.mp4
  echo "hero: $(du -sh assets/hero.mp4 | cut -f1)"
fi
