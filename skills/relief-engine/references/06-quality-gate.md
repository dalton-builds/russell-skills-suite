# 06 — Quality Gate: validator + CCP

## The validator (scripts/relief_validate.py)
Tier-0 blocking: doctype · viewport meta · NO zoom lock (user-scalable=no /
maximum-scale=1 fails) · landmarks · reduced-motion path · :focus-visible ·
img alt · canvas-presentation-only · reveal-state audit (no unguarded
opacity:0; guards = @supports/@media/JS-gate class).
Law blocking: one-apex · landing check · poster contract · sequence-budget
audit (reads manifest.json) · commitment lint · title.
Advisories (treat as blocking at build time): ≤3 chromatic colors · ≤8 font
sizes · relief-token shadows · no CDNs · no raw scroll listeners.
Verdict: any blocking → REVISE (exit 1) · clean, unmeasured → PROTOTYPE-ONLY
· clean + --evidence '{"lcp_ms","inp_ms","cls"}' within LCP≤2500/INP≤200/
CLS≤0.05 → SHIP. Static analysis can NEVER grant SHIP.

## CCP (Confirmation Check Protocol) — run per artifact
Pass A: spec-conformance trace (every requirement implemented or its absence
written down with a reason).
Pass B: the validator, 0 blocking AND 0 advisories minimum.
Pass C: one sentence per law (L1–L5) + anti-pattern sweep, incl. the manual
items: truth-of-ambient-data, commitment-to-concept.
Batch: scripts/ccp.sh *.html at build close; nothing ships below
PROTOTYPE-ONLY. Findings are fixed in the artifact, never excused in a log.
False positives fix the checker or the pattern — whichever is loose.

## Anti-patterns (fail Pass C even when the machine can't see them)
tourist techniques (concept doesn't reach the error strings) · dead ambience
(fake/stale liveness) · orphaned apex · tunnel scrolly · axis abuse (kinetic
prose) · glass fog (glass below R3 or on reading surfaces) · depth inflation
· loudness collapse (equal-size bento) · moment sprawl (2+ apexes).
