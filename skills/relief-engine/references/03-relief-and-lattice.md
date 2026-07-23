# 03 — Relief and Lattice (S1)

## The relief scale (the only depth vocabulary)
R0 carved (recessed decor) · R1 flush (prose plane) · R2 raised (cards,
--relief-2) · R3 proud (primary tiles, glass eligible, --relief-3) ·
R4 freestanding (focal/modal, one visible at a time, --relief-4).
Adjacent sections differ ≤1 level. Interaction promotes exactly one level
and demotes on exit; coarse-pointer/reduced-motion swap promotion for a
border/accent change.

## Lattice (bento)
CSS Grid, spans encode hierarchy. ≤2 hero tiles per section; size =
importance, never volume; 12–24px uniform gutters; container-typed
self-aware tiles; DOM source order = reading order; overlaps flatten <800px.

## Active tile
ONE behavior per tile: single-level promotion, OR gated muted-media
un-pause, OR <details>-based reveal. Essential content never behind it.

## Plate Stack (template: plate-stack-hero.html)
3–5 flat plates bound to relief levels (sky R0 → content card R3), framed by
a physical aperture (window/doorway/device). Plates aria-hidden; meaning on
the R3 element; text never rides a drifting plate. Parallax is native CSS
(animation-timeline: view()) triple-gated: @supports ∧ no-preference ∧
pointer:fine. Authored default = the finished flat composite. Zero JS.
Plates: inline SVG (self-contained) or photographic exports (field style).

## Ambient ground-truth (template: ambient-footer.html)
Live presence as data: local-time clocks (client clock + IANA zones, minute-
aligned tick), counters, coordinates. HONESTY IS STRUCTURAL: data must be
real; the no-JS fallback states a truth (UTC offset), never a frozen fake.
Truth-of-data is a standing manual check — static analysis can't verify it.
