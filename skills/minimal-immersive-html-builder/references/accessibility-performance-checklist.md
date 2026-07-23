# Accessibility and Performance Checklist

## Accessibility

- Document has `lang`, viewport meta, and meaningful title.
- Page uses semantic landmarks: header, main, sections, footer, and nav where needed.
- Heading order is logical.
- Links and buttons have visible text.
- Focus states are visible with `:focus-visible`.
- Content is not hidden only behind hover.
- Cards that navigate are keyboard-focusable.
- Reduced-motion fallback is included.
- Decorative layers have `aria-hidden="true"`.
- Images have `alt` text or empty alt if decorative.
- Text contrast is readable.
- Sticky or animated sequences preserve source order.

## Performance

- No external dependencies by default.
- No external fonts unless provided or approved.
- Images use `loading="lazy"` where appropriate.
- Heavy background/video/WebGL is avoided unless essential.
- Motion uses transform and opacity, not layout-thrashing properties.
- requestAnimationFrame batches pointer updates.
- Mobile layout flattens transforms and removes pointer tilt.
- CSS and JS are organized and not excessive for the requested artifact.

## Final self-check

- The page reads well with JavaScript disabled.
- The page reads well with reduced motion.
- The mobile layout is not dependent on hover.
- The visual design supports the user content instead of replacing it.
