# Motif Library

## Minimal hero section
Use a compact hero with a strong heading, one paragraph, one or two CTAs, and an optional floating visual card. Avoid filling the screen with unrelated motion.

## Floating card grid
A responsive CSS grid where each card has a clear role. Use subtle shadow, border, gradient, and transform states for depth.

## Spatial project cards
Project cards can include title, short description, metadata chips, and a link. Add `translateZ` or `rotateX/rotateY` only when the project card is focused or hovered.

## Pointer-aware tilt card
Use requestAnimationFrame to normalize pointer coordinates and write CSS variables. Disable on touch/coarse pointers and reduced motion.

## Scroll-revealed card stack
Use IntersectionObserver to add `.is-visible` to each card. The hidden state should still preserve layout and not remove content from assistive technology.

## Editorial image gallery
Use aspect-ratio, object-fit, captions, and lazy loading. Keep captions visible and do not hide essential image context behind hover.

## Bento card layout
Use grid spans for variety but keep source order logical. On mobile, flatten to a one-column stack.

## Portal-style feature cards
Make the whole card a link when it navigates. Include visible labels and `:focus-visible` treatment.

## Timeline/scrollytelling section
Use ordered sections or list items. Pair sticky panels with normal document flow so screen readers and keyboard users still get the right order.

## Lightweight parallax background layers
Use decorative layers with `aria-hidden="true"`. Update only a few CSS variables and do not parallax text required for reading.

## Sticky narrative panels
Use `position: sticky` for a summary card beside scrolling steps. Disable sticky on small or short viewports.

## Accessible modal/detail expansion
Prefer native `<details>` when possible. For custom modals, manage focus, Escape close, labelled heading, and return focus.

## Reduced-motion fallback
Use `@media (prefers-reduced-motion: reduce)` to remove transforms/transitions and expose all content statically.

## Static mobile fallback
Flatten transforms, remove tilt, reduce shadows, and turn overlapping sections into normal stacked cards.
