---
name: russell-pptx
description: >-
  Create, edit, and analyze PowerPoint decks (.pptx / .potx) in Russell Construction's brand for
  training guides, tool talks, leadership presentations, project reviews, and workshop material.
  Use this skill whenever a Russell "deck", "slides", "presentation", "tool talk", or "training"
  is requested or referenced, when turning a how-to guide or SOP into slides, or when any .pptx /
  .potx file must be opened, created, or edited. Applies JVR Blue title slides, Aptos typography,
  Russell logo placement, and the six core values framing automatically. Do NOT use for Word,
  Excel, or PDF as the primary output.
---

# Russell PPTX — Branded Presentations

Build and edit decks using the base PPTX mechanics (`extract-text` and `thumbnail.py` to read;
unpack → edit XML → pack to edit a template; pptxgenjs to create from scratch). Apply the Russell
brand layer below on top.

**Brand authority:** `russell-brand-guidelines`. Read it; do not fork its rules.

## Slide brand standards

- **Title slide:** JVR Blue `#13377C` background, `Russell Logo_white.png` top-left or centered,
  title in white Aptos Bold, subtitle in Aqua Blue `#00ABC8` or white.
- **Content slides:** white background, `Russell Logo_navy.png` bottom-right footer, slide titles
  in JVR Blue, section accents in Aqua Blue. Body text Slate Gray `#485865`, Aptos.
- **Accents:** Citron Green `#CADB2E` for positive status/highlights; Safety Orange `#F7911D`
  only for warnings, deadlines, or action items. Never Aqua Blue text on a JVR Blue fill.
- **Logo embedding is mandatory** — real image objects, never the text "RUSSELL". Copy logo
  files from the brand skill's `/logos` folder first.

## Common Russell deck types

- **Tool talk / training:** built from a how-to guide or SOP. Open with the problem and the time
  saved, one concept per slide, end with a "try it / next steps" slide. Keep it short — these are
  10-minute talks, not manuals.
- **Leadership presentation:** executive summary slide first, tie content back to the six core
  values (Safety, Integrity, Client-Centric, Appreciating People, Community, Innovation) and the
  mission "Building Great People, Relationships, and Communities" where it lands naturally.
- **Project review:** status, milestones, risks (Safety Orange), wins (Citron Green).

## Tone

Confident and concise. One idea per slide. Speaker notes carry the detail; slides carry the
signal.

## Governance

If a deck presents figures or claims drawn from a Russell system, those figures must be validated
first. Do not let a polished slide launder an unverified number.

## Verify

Render thumbnails and review every slide for logo placement, contrast, and overflow before
delivering.

---
*Adapted for Russell Construction from Anthropic's `pptx` skill (source-available; see original
LICENSE terms). Brand layer sourced from `russell-brand-guidelines`.*
