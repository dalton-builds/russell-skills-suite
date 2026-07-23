---
name: relief-engine
description: Build complete, award-grade web experiences using the RELIEF design stack — semantic-first pages with carved depth, compositor-native motion, one earned apex moment, and a machine-checked quality gate. Use this skill whenever the user asks for a premium/immersive/cinematic/award-worthy website or landing page, a scroll-driven or scrollytelling experience, a product launch page, a portfolio or brand site with depth and motion, a "site like the Awwwards winners," a scrubbed frame-sequence section, a parallax hero, or asks to apply RELIEF, the relief scale, plate stacks, pocket toys, ambient clocks, or the Flagship Fiction protocol — even if they don't name RELIEF explicitly. Also use it to VALIDATE or gate any existing HTML page against RELIEF's quality standards.
---

# RELIEF Engine

Build web experiences where **the document is the material**: depth, motion,
and interaction are carved into semantic HTML, never bolted on. Everything
that rises must land back into document flow. Every page ships through a
machine-checked gate.

## Core workflow

1. **Classify the brief.** Name the subject, audience, and the page's single
   job. Apply the **Transplant Directive**: identify the category baseline,
   then the nearest *unclaimed premium grammar* for this category — that
   grammar, not a house default, drives the tokens.
2. **Read `references/01-laws-and-strata.md`** — the five laws and the four
   strata (S0 Surface → S1 Relief → S2 Motion → S3 Apex). Choose the highest
   stratum the brief actually justifies; a lower stratum must be complete
   before a higher one opens.
3. **Define S0** from `references/02-tokens-and-voice.md`: one accent with a
   logged reason, ≤4 type roles, ≤8 font sizes, the voice register (the
   commitment clause: the voice reaches every string, including errors).
4. **Compose S1** from `references/03-relief-and-lattice.md`: the five-level
   relief scale is the only depth vocabulary; bento lattice with ≤2 hero
   tiles per section; Plate Stack for aperture-parallax heroes; ambient
   ground-truth widgets only with REAL data.
5. **Choreograph S2** from `references/04-motion-grammar.md`: every animation
   names a verb and a native trigger; authored default = revealed/final
   state; at most 2 pocket toys, each on a native control.
6. **If (and only if) the brief earns it, build the one apex** from
   `references/05-apex-playbook.md`: pinned narrative, carried transition,
   zone-streamed scene, or Scrubbed Sequence (consider D before C). Declare
   `data-land-target` — the Landing rule is machine-checked.
7. **Gate it.** Run `scripts/relief_validate.py page.html` and fix every
   blocking failure AND advisory. Then run the CCP passes from
   `references/06-quality-gate.md`. Never call an unmeasured page more than
   PROTOTYPE-ONLY.

## Templates (start from these, don't reinvent)

- `templates/plate-stack-hero.html` — aperture-parallax hero, pure CSS
- `templates/sequence-section.html` — Apex-D markup contract (pair with
  `scripts/pack_sequence.py` + `src` runtime from the relief-sequence package)
- `templates/ambient-footer.html` — live local-time office cards
- `templates/pocket-toy.html` — the light dial (native-control toy pattern)

All templates share one recolorable `:root` token block.

## Scripts

- `scripts/relief_validate.py page.html [--evidence m.json]` — the gate.
  Verdicts: REVISE / PROTOTYPE-ONLY / SHIP (SHIP needs real measurements).
- `scripts/ccp.sh *.html` — batch gate for a whole build.
- `scripts/extract_frames.sh` + `scripts/pack_sequence.py` — the Apex-D
  pipeline (video → device-specific WebP sets + budget-enforced manifest).

## Hard rules (violations fail the gate)

Never `user-scalable=no`. Never unguarded `opacity:0` base states. Never
fake ambient data. Never more than one apex per page. Never placeholder
copy, TODOs, or unfilled years in shipped output. Meaning never lives only
in a canvas. The reduced-motion / no-JS state is the *authored* state.

## Flagship Fiction protocol

For self-initiated demonstration work: commit fully to one fictional concept
(the concept must reach the error strings), build it to award-jury weights
(Design 40 / Usability 30 / Creativity 20 / Content 10), extend it off-site
(spec sheet, repo, launch post), and end with a conversion line. Half
commitment reads as a costume; full commitment legitimizes every technique.
