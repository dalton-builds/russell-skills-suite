---
name: minimal-immersive-html-builder
description: Use this skill when the user asks Claude to turn provided notes, data, project information, product information, portfolio items, reports, or structured content into a polished standalone HTML document or lightweight interactive web experience using minimalist immersive 3D card organization, spatial card grids, scroll reveals, pointer tilt, editorial spacing, and accessible responsive frontend patterns.
---

# Minimal Immersive HTML Builder

Use this skill to transform user-provided content into a polished, standalone `.html` document or lightweight static prototype. The visual language is minimalist immersive 3D card organization: content remains readable, modular, and semantic, while cards gain controlled spatial depth through CSS perspective, layered transforms, scroll reveal, pointer-aware tilt, and editorial spacing.

## Activate this skill when the user asks for

- Turn this information into a beautiful HTML page.
- Build a standalone interactive webpage from this data.
- Create a portfolio/project page from these notes.
- Make a minimalist immersive 3D card-based HTML document.
- Create an HTML report/landing page/gallery with subtle 3D interactions.
- Use the immersive card design skill.
- Build a single-file web experience from this content.

## Do not activate this skill for

- Backend application development.
- Unrelated Python/data analysis.
- Purely textual writing tasks.
- Full production apps unless the user specifically asks for a static HTML prototype.

## Core workflow

1. Parse the user-provided content. Preserve facts, labels, names, numbers, dates, and user wording unless editing is requested.
2. Identify the content type: portfolio, product/service landing page, report, gallery, case study, dashboard-style summary, event page, resume/profile, or mixed content.
3. Select the best blueprint from `references/html-document-blueprints.md`.
4. Create a complete standalone `.html` file unless the user asks for separated files.
5. Use semantic HTML: `header`, `main`, `section`, `article`, `nav`, `footer`, lists, headings, links, and buttons.
6. Use CSS custom properties for theme, spacing, radius, shadow, perspective, transition duration, and colors.
7. Use restrained immersive effects: `perspective`, `transform-style: preserve-3d`, `translateZ`, `rotateX`, `rotateY`, scroll reveal, pointer tilt, and layered parallax.
8. Use JavaScript only where it improves interaction: requestAnimationFrame pointer tilt, IntersectionObserver reveal states, prefers-reduced-motion checks, and keyboard-safe interactions.
9. Avoid unnecessary dependencies.
10. Do not use external libraries unless the user requests or approves them.
11. Do not use external fonts, images, or CDNs unless provided or explicitly allowed.
12. Ensure the document works offline when possible.
13. Include mobile fallbacks.
14. Include reduced-motion fallbacks.
15. Keep content readable and usable without animation.
16. Include visible focus states and keyboard navigation.
17. Validate the output against `references/accessibility-performance-checklist.md` and optionally run `scripts/validate_html_output.py`.

## Default architecture

Default to pure HTML/CSS plus small vanilla JavaScript. Use WebGL, Three.js, GSAP, or other external libraries only when the content genuinely requires advanced scene rendering or complex timeline choreography and the user accepts the tradeoffs.

## Design principles

- Cards are the central content unit. Each card must have a visible purpose: project, feature, stat, step, image, quote, pricing tier, timeline event, or profile item.
- Depth supports hierarchy. Elevation, parallax, and perspective should help users understand what is primary, secondary, or interactive.
- Minimalism prevents overload. Use whitespace, restrained color, strong typography, and limited motion intensity.
- Motion must be optional. Honor `prefers-reduced-motion`, keep essential content visible, and never trap users in scroll or hover states.
- Mobile should flatten depth. On small screens, use a clean vertical card stack, static transforms, and no required hover.

## Code-quality standards

- Use readable, maintainable code.
- Keep CSS organized by sections: tokens, reset/base, layout, components, motion, responsive, reduced motion.
- Use comments sparingly but helpfully.
- Avoid fragile magic numbers where possible.
- Use data attributes for behavior, such as `data-tilt-card` and `data-reveal`.
- Avoid scroll hijacking.
- Avoid trapping keyboard users.
- Avoid animations that hide required content.
- Use `loading="lazy"` for images.
- Use `aria-label` only when helpful; prefer visible labels and semantic structure.
- Use `:focus-visible`.
- Keep contrast high enough for readability.
- Do not place essential content only on hover.

## Output requirements

When generating an HTML artifact, provide the complete HTML. If writing to files, name the primary output clearly, such as `immersive-card-report.html` or `portfolio-card-page.html`. Include a brief note describing the blueprint used and any reduced-motion/mobile fallbacks.
