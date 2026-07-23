# 05 — Apex Playbook (S3): choose exactly ONE per page

**A. Pinned narrative** — sticky visual + stepped text; DOM stays linear;
exits and CTAs always visible (never a tunnel).
**B. Carried transition** — signature View Transition (shared
view-transition-name); the site's identity move.
**C. Zone-streamed scene** — bounded WebGL, Draco glTF, poster fallback,
full CDJE gate. Single-hero-object discipline: real inertia + lighting on
ONE subject beats a busy scene.
**D. Scrubbed Sequence** — consider BEFORE C: cinematic motion, zero runtime
3D. Markup contract in templates/sequence-section.html; runtime + CSS ship
in the relief-sequence package.

## Apex-D pipeline
extract_frames.sh video work 24 12  →  pack_sequence.py --in work/desk_png
--out assets/desk --id desk --budget 5.0 --manifest assets/manifest.json
(repeat --id mob --budget 2.5). Build FAILS over budget. Modes: frames
(default; decode memory stays one-frame-sized) vs sheet (short sequences
only; whole sheet decodes to RAM; packer refuses past canvas ceilings).
Poster = representative frame = preloaded LCP candidate = the entire
experience for reduced-motion / no-JS / Save-Data / any failure.

## The Landing rule (machine-checked)
Every apex declares data-land-target → a real element ALWAYS present in
document flow (AT and no-JS readers meet it first). Past the threshold the
spectacle bows out and the subject settles in. The page ends as a page.

## Budgets
Apex may consume ≤50% of page JS budget (D) / ≤180KB incl. renderer (C) and
100% of the wow budget — everything else in RELIEF is nearly free.
