#!/usr/bin/env python3
from __future__ import annotations

import re
import sys
from pathlib import Path


def check_html(path: Path) -> int:
    print(f"Validation report for {path}")
    print("=" * 72)
    if not path.exists():
        print("FAIL: file does not exist")
        return 2
    text = path.read_text(encoding="utf-8", errors="replace")
    lower = text.lower()
    failures = 0
    warnings = 0

    def ok(condition: bool, label: str, warn: bool = False):
        nonlocal failures, warnings
        if condition:
            print(f"PASS: {label}")
        else:
            if warn:
                warnings += 1
                print(f"WARN: {label}")
            else:
                failures += 1
                print(f"FAIL: {label}")

    ok("<!doctype html" in lower, "contains <!doctype html>")
    ok(bool(re.search(r'<meta[^>]+name=["\']viewport["\']', lower)), "contains viewport meta tag")
    ok(any(tag in lower for tag in ["<main", "<header", "<section", "<article", "<nav", "<footer"]), "contains semantic landmarks or major sections")
    ok("prefers-reduced-motion" in lower, "contains prefers-reduced-motion")
    ok(":focus-visible" in lower, "contains :focus-visible")
    ok(any(token in lower for token in [":focus-visible", "tabindex=", "<button", "<a "]), "contains keyboard/focus-safe indicators")

    external = re.findall(r'(?:src|href)=["\']https?://([^/"\']+)', text, flags=re.I)
    cdn_like = [host for host in external if any(key in host.lower() for key in ["cdn", "unpkg", "jsdelivr", "googleapis", "gstatic", "cloudflare"])]
    ok(not cdn_like, f"external CDN use not detected ({', '.join(cdn_like) if cdn_like else 'none'})", warn=True)

    img_tags = re.findall(r'<img\b[^>]*>', text, flags=re.I)
    missing_alt = [tag for tag in img_tags if not re.search(r'\salt\s*=', tag, flags=re.I)]
    ok(not missing_alt, f"all images include alt attributes ({len(missing_alt)} missing)", warn=True)

    style_bytes = sum(len(m.group(1)) for m in re.finditer(r'<style[^>]*>(.*?)</style>', text, flags=re.I | re.S))
    script_bytes = sum(len(m.group(1)) for m in re.finditer(r'<script[^>]*>(.*?)</script>', text, flags=re.I | re.S))
    ok(style_bytes < 120_000, f"inline CSS appears reasonably sized ({style_bytes} bytes)", warn=True)
    ok(script_bytes < 80_000, f"inline JS appears reasonably sized ({script_bytes} bytes)", warn=True)

    print("-" * 72)
    print(f"Failures: {failures}")
    print(f"Warnings: {warnings}")
    if failures:
        return 1
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: validate_html_output.py path/to/file.html")
        raise SystemExit(2)
    raise SystemExit(check_html(Path(sys.argv[1])))
