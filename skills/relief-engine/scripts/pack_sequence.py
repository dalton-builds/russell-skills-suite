#!/usr/bin/env python3
"""relief-sequence packer.

Takes a directory of raw frames (png/jpg) and emits an optimized WebP set plus
a manifest.json the runtime consumes. Enforces the RELIEF Apex-D budgets from
the Phase 2 field study.

Modes
  frames  one WebP per frame. Best for long sequences: decode memory stays
          one-frame-sized and HTTP/2 multiplexing absorbs the request count.
  sheet   one WebP spritesheet grid. Best for short sequences (<= 36 frames):
          a single request, preloadable — but the whole sheet is decoded into
          memory at once, so long/large sequences will blow RAM on mobile.
          The packer refuses to build sheets that exceed browser canvas limits.

Usage
  pack_sequence.py --in work/desk_png --out demo/assets/desk --id desk \
      --quality 80 --mode frames --budget 5.0 --manifest demo/assets/manifest.json
  pack_sequence.py --in work/mob_png --out demo/assets/mob --id mob \
      --quality 78 --mode frames --budget 2.5 --manifest demo/assets/manifest.json

Run once per set (desk, mob). The manifest accumulates sets; the runtime picks
one by viewport width. Exit code 1 if the set exceeds its byte budget.
"""
import argparse
import json
import math
import os
import sys
from PIL import Image

MAX_SHEET_DIM = 16000  # conservative browser canvas/image dimension ceiling


def load_frames(indir):
    names = sorted(n for n in os.listdir(indir)
                   if n.lower().endswith((".png", ".jpg", ".jpeg", ".webp")))
    if not names:
        sys.exit(f"no frames found in {indir}")
    return [Image.open(os.path.join(indir, n)).convert("RGB") for n in names]


def pack(args):
    frames = load_frames(args.indir)
    w, h = frames[0].size
    os.makedirs(args.outdir, exist_ok=True)
    entry = {"id": args.id, "width": w, "height": h, "count": len(frames),
             "mode": args.mode, "poster": "poster.webp",
             "quality": args.quality}

    # Poster = designated representative frame; doubles as LCP image and the
    # reduced-motion / no-JS state.
    frames[args.poster_frame].save(
        os.path.join(args.outdir, "poster.webp"), "WEBP",
        quality=args.quality, method=6)

    total = os.path.getsize(os.path.join(args.outdir, "poster.webp"))

    if args.mode == "frames":
        pattern = "frame_{:04d}.webp"
        for i, im in enumerate(frames):
            p = os.path.join(args.outdir, pattern.format(i + 1))
            im.save(p, "WEBP", quality=args.quality, method=6)
            total += os.path.getsize(p)
        entry["pattern"] = pattern
    else:  # sheet
        cols = math.ceil(math.sqrt(len(frames)))
        rows = math.ceil(len(frames) / cols)
        if cols * w > MAX_SHEET_DIM or rows * h > MAX_SHEET_DIM:
            sys.exit(f"sheet {cols * w}x{rows * h} exceeds {MAX_SHEET_DIM}px "
                     "canvas ceiling — use --mode frames")
        sheet = Image.new("RGB", (cols * w, rows * h))
        for i, im in enumerate(frames):
            sheet.paste(im, ((i % cols) * w, (i // cols) * h))
        p = os.path.join(args.outdir, "sheet.webp")
        sheet.save(p, "WEBP", quality=args.quality, method=6)
        total += os.path.getsize(p)
        entry.update({"sheet": "sheet.webp", "cols": cols, "rows": rows})

    entry["bytes"] = total
    mb = total / (1024 * 1024)
    entry["budget_mb"] = args.budget
    entry["within_budget"] = mb <= args.budget

    manifest = {}
    if os.path.exists(args.manifest):
        with open(args.manifest) as f:
            manifest = json.load(f)
    manifest.setdefault("sets", {})[args.id] = entry
    manifest["version"] = 1
    with open(args.manifest, "w") as f:
        json.dump(manifest, f, indent=2)

    status = "OK" if entry["within_budget"] else "OVER BUDGET"
    print(f"[{status}] set '{args.id}': {len(frames)} frames {w}x{h} "
          f"({args.mode}) = {mb:.2f} MB / {args.budget} MB budget")
    if not entry["within_budget"]:
        print("  → lower --quality, reduce frame count, or shrink dimensions")
        sys.exit(1)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="indir", required=True)
    ap.add_argument("--out", dest="outdir", required=True)
    ap.add_argument("--id", required=True, help="set id, e.g. desk | mob")
    ap.add_argument("--mode", choices=["frames", "sheet"], default="frames")
    ap.add_argument("--quality", type=int, default=80)
    ap.add_argument("--poster-frame", type=int, default=0)
    ap.add_argument("--budget", type=float, required=True,
                    help="byte budget for this set, in MB")
    ap.add_argument("--manifest", required=True)
    pack(ap.parse_args())
