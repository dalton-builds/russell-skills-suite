# Design Taxonomy Summary

This skill synthesizes reusable patterns from evidence-labeled web experience research. It does not copy proprietary site layouts or code.

## Most useful pattern families

1. **Card organization and modular content**: bento grids, portfolio cards, pricing cards, feature cards, editorial image cards, metadata chips, expandable/detail cards, and card-as-portal navigation.
2. **Spatial layout systems**: overlapping card stacks, z-axis layers, floating panels, layered parallax, and controlled perspective grids.
3. **Scroll and narrative choreography**: scroll reveal, sticky narrative panels, timeline sections, progressive reveal, and scroll-scrubbed transforms.
4. **Pointer and direct manipulation**: hover/focus elevation, pointer-aware tilt, cursor-follow parallax, and magnetic accents.
5. **Minimalist visual systems**: whitespace-first composition, large typography, neutral palette, restrained accent color, and simple navigation.
6. **Fallback patterns**: reduced-motion CSS, static mobile layout, lazy media, progressive enhancement, and no-framework implementation.

## Target thesis

Minimalist immersive 3D card organization works when depth is used for hierarchy rather than spectacle. A strong page should read well with all motion disabled; motion only adds affordance, rhythm, and focus.

## Recommended defaults

- One page shell with `header`, `main`, named sections, and `footer`.
- A fluid max-width layout and responsive CSS grid.
- Cards as semantic `article` or `a` elements.
- Scroll reveal through IntersectionObserver.
- Pointer tilt only for cards that are already interactive.
- `prefers-reduced-motion` and mobile flattening.
