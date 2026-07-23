# Implementation Patterns

## Choose pure HTML/CSS when

- Content is mostly text, cards, stats, images, profile items, projects, or report sections.
- Depth can be conveyed with shadows, borders, `translateY`, `translateZ`, or static layered backgrounds.
- Motion is decorative and not required for comprehension.

## Choose HTML/CSS plus small vanilla JavaScript when

- Cards should reveal on scroll.
- Interactive cards benefit from pointer tilt.
- A visible motion toggle is useful.
- You need simple progress or section-state behavior.

Use:

- `IntersectionObserver` for reveal states.
- `requestAnimationFrame` for pointer tilt.
- `matchMedia('(prefers-reduced-motion: reduce)')` for motion gating.
- CSS custom properties for all dynamic transform values.

## Choose GSAP-enhanced version when

- The user requests a complex, art-directed, multi-step timeline.
- Scroll-scrubbed sequences need exact choreography.
- The user approves an external dependency.

Avoid GSAP when simple reveal/elevation is enough.

## Choose Three.js/WebGL when

- The page needs real 3D geometry, object rotation, model inspection, shader effects, or camera movement.
- A static image/video/CSS illusion would not meet the user goal.
- The user accepts asset, performance, accessibility, and fallback complexity.

Avoid WebGL when cards, layered images, and CSS transforms can accomplish the same hierarchy.

## Vanilla pointer tilt pattern

- Attach listeners to `[data-tilt-card]`.
- On pointer move, save coordinates and schedule a single rAF update.
- Write `--rx`, `--ry`, and optionally `--mx`, `--my` CSS variables.
- On pointer leave, reset variables.
- Do nothing under reduced motion or coarse pointer.

## Reveal pattern

- Default elements with `[data-reveal]` to visible if JS is unavailable.
- Add `.has-js` on load to enable pre-reveal states.
- IntersectionObserver adds `.is-visible`.
- Under reduced motion, all reveal elements are visible with no transform.
