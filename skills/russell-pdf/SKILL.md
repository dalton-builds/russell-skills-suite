---
name: russell-pdf
description: >-
  Read, extract, create, fill, merge, split, and process PDF files in a Russell Construction
  context. Use this skill whenever a Russell PDF is involved — extracting text or tables from
  policies, estimates, SEMrush/SEO reports, submittals, plans, or scanned documents; filling PDF
  forms; merging or splitting document sets; watermarking; OCR on scanned drawings or field
  paperwork; or producing a branded PDF deliverable. Triggers on any .pdf mention in Russell
  work, or requests like "pull the numbers out of this estimate", "combine these into one PDF",
  or "fill out this form". Do NOT use for Word, Excel, or PowerPoint as the primary output.
---

# Russell PDF Processing

Handle PDFs for Russell using the base PDF mechanics (pypdf and command-line tools for
extract/merge/split/rotate/watermark/encrypt; OCR for scans; a dedicated forms workflow for
fillable PDFs). This skill adds Russell context and brand rules for anything *produced*.

## Reading and extraction

- Extract text and tables faithfully; preserve numbers exactly. Russell PDFs frequently carry
  financial and estimate figures — never round, reformat, or "clean up" a number during
  extraction.
- For scanned field paperwork or drawings, OCR first, then extract.
- When extracting from a multi-source set (e.g., several PSR snapshots), keep provenance: note
  which figure came from which file and page.

## Creating branded PDFs

When generating a new PDF deliverable, apply Russell brand standards (see
`russell-brand-guidelines`): JVR Blue `#13377C` headings, Aptos typography, Slate Gray body,
embedded Russell logo. The cleanest path for a branded PDF is usually to build it via
`russell-docx` and render to PDF rather than composing the PDF directly.

## Forms

Follow the base forms workflow. When filling a Russell form, do not invent values for blank
fields — leave them blank and list what's missing so the user can supply it.

## Governance

Data extracted from a PDF is not automatically validated data. If extracted figures feed a
RussAI pipeline or a production answer, they must pass the normal validation gate first (RussAI
non-negotiable #2). Extraction convenience never substitutes for the gospel-baseline check.

## Privacy

Russell PDFs may contain client-sensitive or PII content. Do not place extracted personal or
client data into filenames, and do not transmit it to any external endpoint.

---
*Adapted for Russell Construction from Anthropic's `pdf` skill (source-available; see original
LICENSE terms).*
