# 02 — Tokens and Voice (S0)

## Token block (copy, then recolor per brief)
:root {
  --field:#101113; --field-raised:#1a1b1f; --ink:#efede6; --ink-muted:#99968c;
  --line:color-mix(in srgb, var(--ink) 14%, transparent);
  --accent:#d8a24a;                     /* ONE. Log the reason per use. */
  --font-display:/*characterful*/; --font-interface:system-ui;
  --font-mono:ui-monospace,Menlo,monospace;
  --font-accent-style:italic;           /* one accent word per display
                                           headline, display role only */
  --space:8px;
  --relief-1:0 1px 2px rgb(0 0 0/.25); --relief-2:0 4px 12px rgb(0 0 0/.30);
  --relief-3:0 12px 32px rgb(0 0 0/.38); --relief-4:0 24px 64px rgb(0 0 0/.45);
  --motion-reveal:600ms cubic-bezier(.16,1,.3,1);
  --ambient-tick:60s;                   /* data-ambient contract, ref 03 */
}

## Restraint (machine-checked)
≤3 chromatic colors total · ≤8 font-size declarations · ≤4 type roles ·
display/prose scale contrast ≥3.5× · prose measure 60–72ch. Dark-first;
derive light. A two-color palette took SOTM April 2026 — restraint wins.

## Texture
One aria-hidden grain layer (inline SVG feTurbulence, ~0.05 opacity, ≤3KB).
Glass (backdrop-filter + gradient border) only at R3–R4, never on prose.

## Voice spec
Declare: 2–4 voice adjectives · ONE signature syntactic device (italic
accent word, anaphora, or index numbering — indices only where order carries
information) · the commitment clause: the voice reaches every string —
buttons, form errors, empty states, footer. The gate's commitment lint fails
lorem ipsum, TODO/TBD, {{braces}}, template copy, and unfilled years.
