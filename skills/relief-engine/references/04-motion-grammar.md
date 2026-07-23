# 04 — Motion Grammar (S2)

## Triggers (native first; the fallback tier is IO + rAF)
enters view → animation-timeline:view() + animation-range · threshold fire →
animation-trigger (where supported) · scroll scrub → animation-timeline:
scroll()/named · stuck/snapped state → @container scroll-state() · DOM entry
→ @starting-style · route change → View Transitions (200–300ms; reduced
motion = no crossfade) · pointer tilt → rAF writing --rx/--ry (fine pointer
only).

## Verbs (every animation names one, or it's cut)
reveal · settle · promote · demote · scrub · pin · carry · pulse (≤1/page) ·
land (apex subject settles into flow; runtime toggles class, CSS owns the
crossfade) · tick (ambient real-data update on an aligned cadence).

## The reveal workhorse (authored default = revealed)
.card { opacity:1; translate:0 0; }
@supports (animation-timeline: view()) {
  @media (prefers-reduced-motion: no-preference) {
    .card { animation: rise both; animation-timeline: view();
            animation-range: entry 10% entry 60%; } } }
@keyframes rise { from { opacity:0; translate:0 24px; } }

## Axis choreography (flagship craft signal)
Variable-font weight scrubbed by view() on DISPLAY role only. Never on prose.

## Pocket toys (template: pocket-toy.html)
≤2 per page · ≤5KB JS each · job = material evidence · build on a NATIVE
control (input type=range gives focus/keys/AT semantics free) · authored
state renders before interaction · script failure leaves a working page ·
a toy claims no scroll and is not an apex.

## Escalation
GSAP only for pin-with-snap or multi-element timeline sync (log the decision).
Lenis only when a WebGL layer must share the scroll value.
