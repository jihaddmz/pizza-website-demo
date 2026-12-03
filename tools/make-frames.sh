#!/usr/bin/env bash
# Turn the Google Flow export into scroll-scrubbed frames.
#   tools/make-frames.sh story.mp4
# -> assets/frames/0001.webp... + manifest.json
set -euo pipefail
story=${1:?usage: tools/make-frames.sh story.mp4}
story=$(cd "$(dirname "$story")" && pwd)/$(basename "$story")
cd "$(dirname "$0")/.."
command -v ffmpeg >/dev/null || { echo "ffmpeg is required (brew install ffmpeg / apt install ffmpeg)"; exit 1; }

out=assets/frames
rm -rf "$out" && mkdir -p "$out"
# 24 fps (Veo's native rate), 1280px wide. Raise -quality for sharper frames, lower it for a lighter page.
ffmpeg -loglevel error -i "$story" -an -vf "fps=24,scale=1280:-2" -c:v libwebp -quality 72 "$out/%04d.webp"
count=$(ls "$out"/*.webp | wc -l | tr -d ' ')
[ "$count" -gt 0 ] || { echo "no frames extracted"; exit 1; }
echo "{\"count\": $count, \"ext\": \"webp\"}" > "$out/manifest.json"
echo "$count frames, $(du -sh "$out" | cut -f1) in $out"
