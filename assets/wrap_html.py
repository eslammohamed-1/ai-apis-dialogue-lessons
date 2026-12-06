#!/usr/bin/env python3
"""Wrap a lesson body HTML fragment in the self-contained Beginner Dialogue HTML shell."""

from __future__ import annotations

import argparse
import html
from pathlib import Path

ASSETS_DIR = Path(__file__).resolve().parent


def css_string(text: str) -> str:
    escaped = text.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def build_html(
    body_html: str,
    title: str,
    page_left: str = "",
    page_right: str = "",
    search_placeholder: str = "🔎 ابحث في الدرس...",
    embed_fonts: bool = True,
) -> str:
    fonts_css = (ASSETS_DIR / "fonts.css").read_text(encoding="utf-8") if embed_fonts else ""
    lesson_css = (ASSETS_DIR / "lesson.css").read_text(encoding="utf-8")
    lesson_js = (ASSETS_DIR / "lesson.js").read_text(encoding="utf-8")

    page_rules = []
    if page_left:
        page_rules.append(f"@top-left{{content:{css_string(page_left)};}}")
    if page_right:
        page_rules.append(f"@top-right{{content:{css_string(page_right)};}}")
    page_override = f"@page{{{''.join(page_rules)}}}" if page_rules else ""

    return f"""<!DOCTYPE html>
<html dir="rtl" lang="ar">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="color-scheme" content="light dark">
<script>
try{{const s=localStorage.getItem("color-scheme");if(s==="dark"||s==="light")document.querySelector('meta[name="color-scheme"]').content=s;}}catch(_){{}}
</script>
<title>{html.escape(title)}</title>
<style>
{fonts_css}
{lesson_css}
{page_override}
</style>
</head>
<body>
<div class="toolbar">
  <search>
    <input aria-label="بحث في الدرس" id="searchBox" placeholder="{html.escape(search_placeholder, quote=True)}" type="search">
  </search>
  <button id="darkBtn" type="button">🌙 وضع ليلي</button>
</div>
<main>
{body_html}
</main>
<script>
{lesson_js}
</script>
</body>
</html>
"""


def main() -> None:
    parser = argparse.ArgumentParser(description="Build self-contained HTML lesson from body HTML")
    parser.add_argument("body_file", type=Path, help="Path to body HTML fragment")
    parser.add_argument("-o", "--output", type=Path, required=True, help="Output HTML file path")
    parser.add_argument("--title", required=True, help="Document <title>")
    parser.add_argument("--page-left", default="", help="Print running header left text")
    parser.add_argument("--page-right", default="", help="Print running header right text")
    parser.add_argument("--placeholder", default="🔎 ابحث في الدرس...", help="Search input placeholder")
    parser.add_argument("--no-fonts", action="store_true", help="Skip embedding base64 fonts")
    args = parser.parse_args()

    body = args.body_file.read_text(encoding="utf-8")
    out = build_html(
        body_html=body,
        title=args.title,
        page_left=args.page_left,
        page_right=args.page_right,
        search_placeholder=args.placeholder,
        embed_fonts=not args.no_fonts,
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(out, encoding="utf-8")
    print(f"Wrote {args.output} ({args.output.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
