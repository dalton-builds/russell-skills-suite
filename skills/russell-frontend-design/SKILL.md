---
name: russell-frontend-design
description: >-
  Give Russell Construction web UI and internal tools a distinctive, intentional visual design
  that still reads as unmistakably Russell. Use this skill whenever building or reshaping the look
  of a Russell web page, dashboard, internal tool, AskRuss/AskIT front end, keynote page, or HTML
  artifact — anywhere aesthetic direction, typography, layout, and palette decisions are being
  made. Balances Russell's brand system (JVR Blue, Aqua Blue, Aptos) with real design taste so
  outputs don't look like templated defaults. Pairs with minimal-immersive-html-builder (for the
  immersive-card aesthetic) and russell-web-artifacts (for complex React builds). Do NOT use for
  document formatting (use russell-docx/pptx).
---

# Russell Frontend Design

Approach every Russell interface as a design lead who refuses to ship a templated look — while
staying inside Russell's brand system. The tension is the point: distinctive *and* on-brand.

## The brand is the floor, not the ceiling

`russell-brand-guidelines` defines the mandatory palette and type. Treat those as fixed anchors:

- **JVR Blue `#13377C`** and **Aqua Blue `#00ABC8`** are the core identity colors.
- **Aptos** is the required brand typeface for anything official.
- Logo usage, contrast rules, and accent discipline (Safety Orange sparingly, etc.) hold.

Within those anchors, make deliberate, subject-specific choices about hierarchy, layout, motion,
and supporting palette. Do not spend your freedom on the generic AI-design defaults (cream +
serif + terracotta; near-black + acid accent; hairline broadsheet). Russell is a construction and
development company — the visual world of built structure, materials, blueprints, and scale is
where distinctive-but-appropriate choices come from.

## Process

1. **Ground it in the subject.** Name the tool's single job and its user (a PM on a jobsite? a
   leader reviewing a dashboard?). Design for that.
2. **Plan a compact token system** before coding: 4–6 named hex values (anchored on the brand
   blues), a display + body + utility type pairing (Aptos-compatible), a layout concept, and one
   signature element the page is remembered by.
3. **Critique the plan against the brief.** If any part reads like the default you'd produce for
   any construction company, revise it and say why.
4. **Build**, watching CSS specificity collisions (type-based vs element-based selectors
   canceling padding/margins).
5. **Critique again** before showing the user.

## Relationship to sibling skills

- For the immersive spatial-card aesthetic (scroll reveals, pointer tilt, editorial spacing),
  hand off to `minimal-immersive-html-builder` rather than reinventing it.
- For complex multi-component React/Tailwind/shadcn artifacts, use `russell-web-artifacts`.

## Governance

If the interface is a front end to a RussAI capability, it must not present unvalidated data as
authoritative, and it must expose a low-friction "this looks wrong" feedback path (SOP §9.2). The
UI is a surface over governed data — never a way around the governance.

---
*Adapted for Russell Construction from Anthropic's `frontend-design` skill (Apache 2.0).*
