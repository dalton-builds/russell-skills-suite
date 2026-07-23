#!/usr/bin/env python3
"""relief_validate.py — RELIEF validator v3.

The engine's own quality gate. Extends the MIHB hygiene checks with the laws
added in Phase 2 (E8) and issues a CDJE verdict: REVISE, PROTOTYPE-ONLY, or
SHIP. Static analysis can never grant SHIP by itself — measured field data
must be supplied via --evidence, because a stated target with no measurement
does not satisfy the gate.

Usage:
  relief_validate.py page.html [--assets DIR] [--evidence metrics.json]

  --assets    directory containing manifest.json for sequence-budget audit
              (defaults to resolving data-manifest relative to the page)
  --evidence  JSON of real measurements: {"lcp_ms": 1800, "inp_ms": 140,
              "cls": 0.02, "device": "...", "notes": "..."}

Exit codes: 0 = SHIP or PROTOTYPE-ONLY, 1 = REVISE (blocking failures).
"""
import argparse
import json
import os
import re
import sys
from html.parser import HTMLParser

# ————— thresholds (RELIEF §7 unified vitality budget) —————
LCP_MS_GATE = 2500
INP_MS_GATE = 200
CLS_GATE = 0.05
ACCENT_ADVISORY = 3      # distinct chromatic colors before the restraint flag
TYPE_SIZE_ADVISORY = 8   # distinct font-size declarations before the flag

PLACEHOLDER_PATTERNS = [
    (r"lorem\s+ipsum", "lorem ipsum filler"),
    (r"\bTODO\b|\bFIXME\b|\bTBD\b", "TODO/FIXME/TBD marker"),
    (r"©\s*0{4}|&copy;\s*0{4}", "unfilled copyright year (the ©0000 bug)"),
    (r"\{\{[^}]*\}\}", "unrendered template braces"),
    (r"your\s+(text|title|content)\s+here", "template placeholder copy"),
]


class Page(HTMLParser):
    """Collects everything the checks need in one pass."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tags = []            # (tag, attrs-dict)
        self.doctype = False
        self.text = []
        self.styles = []
        self.inline_scripts = []
        self._bucket = None

    def handle_decl(self, decl):
        if decl.lower().startswith("doctype html"):
            self.doctype = True

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        self.tags.append((tag, d))
        if tag == "style":
            self._bucket = self.styles
        elif tag == "script" and "src" not in d:
            self._bucket = self.inline_scripts

    def handle_endtag(self, tag):
        if tag in ("style", "script"):
            self._bucket = None

    def handle_data(self, data):
        if self._bucket is not None:
            self._bucket.append(data)
        else:
            self.text.append(data)

    # convenience
    def find(self, tag, **attr_filter):
        out = []
        for t, d in self.tags:
            if t != tag:
                continue
            if all(k.replace("_", "-") in d and
                   (v is True or v.lower() in d[k.replace("_", "-")].lower())
                   for k, v in attr_filter.items()):
                out.append(d)
        return out


class Report:
    def __init__(self):
        self.tier0 = []      # (ok, label, detail)
        self.laws = []
        self.advisories = []
        self.manual = []     # items only a browser/human can verify

    def check(self, bucket, ok, label, detail=""):
        bucket.append((ok, label, detail))

    def blocking_failures(self):
        return [(l, d) for ok, l, d in self.tier0 + self.laws if not ok]


def read_css(page, html_src):
    return "\n".join(page.styles) + "\n" + "\n".join(
        re.findall(r"<style[^>]*>(.*?)</style>", html_src, re.S | re.I))


# ————————————————————————————— checks —————————————————————————————

def tier0_checks(rep, page, html_src, css, linked_css):
    c = lambda ok, l, d="": rep.check(rep.tier0, ok, l, d)
    all_css = css + "\n" + linked_css

    c(page.doctype, "doctype present")
    metas = page.find("meta", name="viewport")
    c(bool(metas), "viewport meta present")

    # Viewport-lock detector — the award-tier import RELIEF rejected.
    locked = any(re.search(r"user-scalable\s*=\s*no|maximum-scale\s*=\s*1(\.0)?\b",
                           m.get("content", ""), re.I) for m in metas)
    c(not locked, "no viewport zoom lock",
      "user-scalable=no / maximum-scale=1 blocks pinch zoom (WCAG 1.4.4)")

    landmarks = any(t in ("main", "header", "footer", "nav", "article", "section")
                    for t, _ in page.tags)
    c(landmarks, "semantic landmarks present")

    c("prefers-reduced-motion" in all_css or
      "prefers-reduced-motion" in "\n".join(page.inline_scripts) or
      "reduced-motion" in linked_css,
      "reduced-motion path exists",
      "must exist in page or linked component CSS")

    c(":focus-visible" in all_css, ":focus-visible styled")

    imgs = page.find("img")
    missing_alt = [i for i in imgs if "alt" not in i]
    c(not missing_alt, "all images carry alt attributes",
      f"{len(missing_alt)} missing" if missing_alt else "")

    # No meaning trapped in canvas: every canvas is aria-hidden or has
    # fallback content, and a non-canvas sibling image/text exists on page.
    canvases = page.find("canvas")
    bad_canvas = [cv for cv in canvases if cv.get("aria-hidden") != "true"]
    c(not bad_canvas, "canvas is presentation-only (aria-hidden)",
      "meaning must live in the DOM, not the canvas")

    # Reveal-state audit: base-state opacity:0 with NO guard is the classic
    # 'card stuck invisible' failure. Three guards are recognized: an
    # @supports/@media block, or a JS-gate class in the selector (.rs-js /
    # .has-js / .js) — the standard progressive-enhancement pattern, which
    # can only apply once JS has run.
    stripped = re.sub(r"@(supports|media)[^{]*\{(?:[^{}]|\{[^{}]*\})*\}",
                      "", all_css, flags=re.S)
    js_gate = re.compile(r"\.(rs-js|has-js|js)\b")
    stuck = []
    for sel, body in re.findall(r"([^{}@]+)\{([^{}]*)\}", stripped):
        if re.search(r"opacity\s*:\s*0(?![.\d])", body) and \
           not js_gate.search(sel):
            stuck.append(sel.strip().split(",")[0][:48])
    c(not stuck, "no unguarded opacity:0 base states",
      f"guard with @supports/@media or a JS-gate class: {', '.join(stuck)}"
      if stuck else "")


def law_checks(rep, page, html_src, args):
    c = lambda ok, l, d="": rep.check(rep.laws, ok, l, d)

    # One-apex law (L5): at most one choreographed apex per page.
    apexes = page.find("section", data_relief_sequence=True) + \
             [d for t, d in page.tags if "data-relief-sequence" in d and t != "section"]
    c(len(apexes) <= 1, "one earned moment (≤1 apex per page)",
      f"{len(apexes)} apex sections found")

    if apexes:
        apex = apexes[0]

        # Landing check (E3): the land target must exist in document flow.
        target = apex.get("data-land-target")
        if target and target.startswith("#"):
            landed = [d for _, d in page.tags if d.get("id") == target[1:]]
            c(bool(landed), "landing target exists in document flow",
              f"{target} not found" if not landed else "")
        else:
            c(False, "landing target declared",
              "apex has no data-land-target — nothing that rises may fail to return")

        # Poster contract: poster img present with alt; preloaded for LCP.
        posters = [d for _, d in page.tags
                   if "rs-poster" in d.get("class", "")]
        c(bool(posters) and all("alt" in p for p in posters),
          "poster image present with alt (LCP + fallback state)")
        preloads = page.find("link", rel="preload")
        c(any("poster" in p.get("href", "") for p in preloads),
          "poster is preloaded", "add <link rel=preload as=image>")

        # Sequence-budget audit: read the packer's manifest.
        manifest_path = None
        if args.assets:
            manifest_path = os.path.join(args.assets, "manifest.json")
        elif apex.get("data-manifest"):
            manifest_path = os.path.normpath(os.path.join(
                os.path.dirname(args.page), apex["data-manifest"]))
        if manifest_path and os.path.exists(manifest_path):
            with open(manifest_path) as f:
                sets = json.load(f).get("sets", {})
            over = [s for s in sets.values() if not s.get("within_budget")]
            detail = "; ".join(
                f"{s['id']}: {s['bytes']/1048576:.2f}/{s['budget_mb']}MB"
                for s in sets.values())
            c(not over and bool(sets), "sequence sets within byte budget", detail)
        else:
            c(False, "sequence manifest found for budget audit",
              f"looked for {manifest_path}")

    # Commitment lint (E8): placeholder text anywhere fails the concept.
    body_text = " ".join(page.text) + html_src
    hits = [label for pat, label in PLACEHOLDER_PATTERNS
            if re.search(pat, body_text, re.I)]
    c(not hits, "commitment lint (no placeholder strings)",
      "; ".join(hits))

    title = page.find("title")
    c(bool(title), "page has a title")


def advisory_checks(rep, page, css, linked_css):
    c = lambda ok, l, d="": rep.check(rep.advisories, ok, l, d)
    all_css = css + "\n" + linked_css

    # Restraint (v3.1): hue-FAMILY clustering. Shades of one hue (a navy
    # field family, a warm accent) are one design decision, not many; the
    # law limits distinct hue families, not shade count.
    import colorsys
    hexes = set(h.lower() for h in re.findall(r"#([0-9a-fA-F]{6})\b", all_css))
    fams = []
    for h in hexes:
        r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
        if max(r, g, b) - min(r, g, b) <= 24:
            continue  # achromatic
        hue = colorsys.rgb_to_hls(r/255, g/255, b/255)[0] * 360
        for f in fams:
            d = abs(hue - f[0]); d = min(d, 360 - d)
            if d <= 18:
                f[0] = (f[0] + hue) / 2; f[1].append(h); break
        else:
            fams.append([hue, [h]])
    c(len(fams) <= ACCENT_ADVISORY,
      f"accent restraint (≤{ACCENT_ADVISORY} hue families)",
      f"{len(fams)} families: " + "; ".join(
          f"{round(f[0])}deg({len(f[1])})" for f in fams))

    sizes = set(re.findall(r"font-size\s*:\s*([^;}]+)", all_css))
    c(len(sizes) <= TYPE_SIZE_ADVISORY,
      f"type-scale restraint (≤{TYPE_SIZE_ADVISORY} font-size declarations)",
      f"{len(sizes)} found")

    shadows = re.findall(r"box-shadow\s*:\s*([^;}]+)", all_css)
    adhoc = [s for s in shadows if "--relief-" not in s and "var(" not in s]
    c(not adhoc, "shadows use relief-scale tokens",
      f"{len(adhoc)} ad-hoc box-shadow value(s)")

    cdns = [d.get("src") or d.get("href") for t, d in page.tags
            if t in ("script", "link") and
            re.search(r"https?://(cdn|unpkg|jsdelivr|googleapis)",
                      (d.get("src") or d.get("href") or ""))]
    c(not cdns, "no external CDN dependencies", "; ".join(filter(None, cdns)))

    raw_scroll = any("addEventListener('scroll'" in s or
                     'addEventListener("scroll"' in s
                     for s in page.inline_scripts)
    c(not raw_scroll, "no raw scroll listeners in inline JS",
      "prefer IO-gated rAF or scroll timelines")


def manual_items(rep, evidence):
    """Items static analysis cannot verify — they gate SHIP."""
    if evidence:
        lcp, inp, cls_ = (evidence.get("lcp_ms"), evidence.get("inp_ms"),
                          evidence.get("cls"))
        rep.check(rep.manual, lcp is not None and lcp <= LCP_MS_GATE,
                  f"measured LCP ≤ {LCP_MS_GATE}ms", f"{lcp}ms")
        rep.check(rep.manual, inp is not None and inp <= INP_MS_GATE,
                  f"measured INP ≤ {INP_MS_GATE}ms", f"{inp}ms")
        rep.check(rep.manual, cls_ is not None and cls_ <= CLS_GATE,
                  f"measured CLS ≤ {CLS_GATE}", f"{cls_}")
    else:
        for label in (f"measured LCP ≤ {LCP_MS_GATE}ms on a real device",
                      f"measured INP ≤ {INP_MS_GATE}ms (keyboard + pointer)",
                      f"measured CLS ≤ {CLS_GATE}",
                      "reduced-motion path exercised by hand",
                      "full keyboard walk-through completed"):
            rep.check(rep.manual, None, label, "no evidence supplied")


# ————————————————————————————— report —————————————————————————————

def print_bucket(name, rows):
    print(f"\n{name}")
    print("-" * 72)
    for ok, label, detail in rows:
        mark = "PASS" if ok else ("HELD" if ok is None else "FAIL")
        line = f"{mark}: {label}"
        if detail:
            line += f"  — {detail}"
        print(line)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("page")
    ap.add_argument("--assets")
    ap.add_argument("--evidence")
    args = ap.parse_args()

    html_src = open(args.page, encoding="utf-8").read()
    page = Page()
    page.feed(html_src)

    # Pull linked local stylesheets so component CSS counts.
    linked_css = ""
    for d in page.find("link", rel="stylesheet"):
        href = d.get("href", "")
        p = os.path.normpath(os.path.join(os.path.dirname(args.page), href))
        if os.path.exists(p):
            linked_css += open(p, encoding="utf-8").read() + "\n"

    css = read_css(page, html_src)
    evidence = json.load(open(args.evidence)) if args.evidence else None

    rep = Report()
    tier0_checks(rep, page, html_src, css, linked_css)
    law_checks(rep, page, html_src, args)
    advisory_checks(rep, page, css, linked_css)
    manual_items(rep, evidence)

    print(f"RELIEF validator v3 — {args.page}")
    print("=" * 72)
    print_bucket("TIER-0 FOUNDATION (blocking)", rep.tier0)
    print_bucket("RELIEF LAW CHECKS (blocking)", rep.laws)
    print_bucket("RESTRAINT ADVISORIES (non-blocking)", rep.advisories)
    print_bucket("MEASUREMENT GATE (required for SHIP)", rep.manual)

    failures = rep.blocking_failures()
    measured_ok = evidence is not None and all(ok for ok, _, _ in rep.manual)
    warnings = [l for ok, l, _ in rep.advisories if not ok]

    print("\n" + "=" * 72)
    if failures:
        verdict = "REVISE"
    elif measured_ok:
        verdict = "SHIP"
    else:
        verdict = "PROTOTYPE-ONLY"
    print(f"VERDICT: {verdict}")
    print(f"blocking failures: {len(failures)} · advisories: {len(warnings)}"
          f" · evidence: {'supplied' if evidence else 'none'}")
    if verdict == "PROTOTYPE-ONLY":
        print("foundation is sound; supply --evidence from a real-device run "
              "to be eligible for SHIP.")
    for l, d in failures:
        print(f"  → {l}" + (f" ({d})" if d else ""))

    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
