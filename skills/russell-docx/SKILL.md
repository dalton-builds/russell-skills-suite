---
name: russell-docx
description: >-
  Create, edit, and analyze Word documents (.docx / .dotx) that carry Russell Construction's
  brand identity automatically. Use this skill whenever a Russell memo, client proposal, bid
  document, project status report, scope of work, meeting agenda, SOP, or any Word deliverable
  is created or edited — including requests phrased as "write a memo", "draft a proposal",
  "make a Word doc", "put this in a .docx", or when reorganizing/extracting content from an
  existing Word file. Triggers on any .docx or .dotx mention in a Russell context, or any
  formal document intended for internal or client distribution. Applies JVR Blue headings,
  Aptos typography, Russell tone, and embedded logos without being asked. Do NOT use for PDFs,
  spreadsheets, or slide decks.
---

# Russell DOCX — Branded Word Documents

Layer Russell's brand identity onto every Word document. This skill governs the *look, voice,
and logo handling*; the underlying `.docx` mechanics (docx-js for creation, unzip→edit→zip for
editing, `pandoc -t markdown` for reading) are handled by the base document workflow. Follow the
base mechanics, then apply everything below.

**Brand authority:** `russell-brand-guidelines` is the single source of truth for colors, fonts,
tone, and logos. Do not restate or fork those rules here — read that skill and apply it. This
skill covers only how to realize them in a `.docx`.

## Non-negotiable brand application

- **Typography:** Aptos throughout (fallback Calibri → Arial). Title 24pt Bold, H1 18pt Bold, H2
  14pt Bold, H3 12pt Semi-Bold, body 11pt Regular. Line spacing 1.15 body, 1.0 in tables.
- **Colors:** Document title and H1 in JVR Blue `#13377C`. H2 in Aqua Blue `#00ABC8`. Body text
  Slate Gray `#485865`. Table header row = JVR Blue fill, white text. Alternating row fills use
  Flint Gray `#A0B0CF` or Fog Gray `#D8DBDB`. Safety Orange `#F7911D` only for action items,
  warnings, or deadline callouts — never as a text-block background.
- **Logo (mandatory):** Embed the real logo image, never the word "RUSSELL" as text. Copy logo
  files from the brand skill's `/logos` folder into the working directory first, load bytes with
  `fs.readFileSync`, and place `Russell Logo_navy.png` (0.5" tall, aspect locked) top-left in the
  header with a JVR Blue bottom border. Use `Russell Logo_white.png` on any JVR Blue / dark fill.
  Filenames contain a space — reference exactly.

## Document patterns

- **Internal memo:** header block (TO / FROM / DATE / RE), JVR Blue title rule, H2 sections in
  Aqua Blue, close with a clear "Next Steps" or action-item section. 1" margins all sides.
- **Client proposal / bid:** JVR Blue cover with white logo, executive summary first, Russell
  named in JVR Blue wherever it appears as a heading element.
- **Report / SOP:** page numbers right-aligned in the footer, Aptos 9pt Slate Gray.

## Tone

Professional, clear, authoritative, concise. State the document's purpose in the opening
paragraph. Avoid hedging ("we were thinking maybe"). Prefer "Russell recommends the following
action:". Use bullets for lists of three or more.

## Governance

Standard document creation carries no RussAI production risk. However, if a document embeds data
pulled from a Russell system or pipeline, that data must already be validated — do not present
unverified figures as authoritative. When in doubt, flag the source and route to
`russell-russai-sop-preflight`.

## Verify before delivering

Render to PDF and visually check that logos embedded, colors resolved, and no formula/layout
errors remain before presenting the file.

---
*Adapted for Russell Construction from Anthropic's `docx` skill (source-available; see original
LICENSE terms). Brand layer sourced from `russell-brand-guidelines`.*
