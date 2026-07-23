#!/usr/bin/env bash
# relief-sequence extraction: rendered video -> raw frame sets (desktop + mobile).
# Real projects start here; pack_sequence.py then produces the WebP set + manifest.
#
# Usage: extract_frames.sh input.mp4 workdir [desk_fps] [mob_fps]
# Desktop keeps more frames for smoother scrub; mobile gets fewer, smaller ones
# (separate device sets are the field-standard architecture — see Phase 2 R1).
set -euo pipefail
IN="${1:?usage: extract_frames.sh input.mp4 workdir [desk_fps] [mob_fps]}"
WORK="${2:?workdir required}"
DESK_FPS="${3:-24}"
MOB_FPS="${4:-12}"
mkdir -p "$WORK/desk_png" "$WORK/mob_png"
ffmpeg -y -i "$IN" -vf "fps=${DESK_FPS},scale=1280:-2" "$WORK/desk_png/frame_%04d.png"
ffmpeg -y -i "$IN" -vf "fps=${MOB_FPS},scale=640:-2"  "$WORK/mob_png/frame_%04d.png"
echo "Extracted: $(ls "$WORK/desk_png" | wc -l) desktop / $(ls "$WORK/mob_png" | wc -l) mobile frames"
