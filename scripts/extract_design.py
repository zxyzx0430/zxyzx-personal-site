#!/usr/bin/env python3
"""Reverse-Engineer Any Website URL into a Starter DESIGN.md Draft.

Uses Playwright when available (for exact computed styles), and falls back to
standard-library HTML/CSS hex-color & font extraction when Playwright is absent.

Usage:
  python3 scripts/extract_design.py https://leerob.com --out ./DESIGN.md
"""
import argparse
import collections
import re
import sys
import urllib.request
from pathlib import Path

HEX_RE = re.compile(r"#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")
FONT_RE = re.compile(r"font-family\s*:\s*([^;}{]+)", re.IGNORECASE)


def extract_via_playwright(url: str) -> dict:
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1440, "height": 900})
        page.goto(url, wait_until="domcontentloaded", timeout=30000)
        page.wait_for_timeout(1000)
        info = page.evaluate(
            """() => {
              const bs = getComputedStyle(document.body);
              const h1 = document.querySelector('h1');
              const hs = h1 ? getComputedStyle(h1) : bs;
              const a = document.querySelector('a');
              const as = a ? getComputedStyle(a) : bs;
              const btn = document.querySelector('button, a.btn');
              const bts = btn ? getComputedStyle(btn) : bs;
              return {
                title: document.title,
                bg: bs.backgroundColor,
                ink: bs.color,
                accent: as.color,
                bodyFont: bs.fontFamily,
                displayFont: hs.fontFamily,
                h1Size: hs.fontSize,
                bodySize: bs.fontSize,
                lineHeight: bs.lineHeight,
                radius: bts.borderRadius,
              };
            }"""
        )
        browser.close()
        info["method"] = "playwright-computed"
        return info


def extract_via_http(url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; PortfolioDesignExtractor/1.0)"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        html = resp.read().decode("utf-8", errors="ignore")
    title_m = re.search(r"<title[^>]*>(.*?)</title>", html, re.IGNORECASE | re.DOTALL)
    colors = collections.Counter(c.upper() for c in HEX_RE.findall(html))
    fonts = collections.Counter(f.strip() for f in FONT_RE.findall(html))
    top_colors = [c for c, _ in colors.most_common(6)]
    top_font = fonts.most_common(1)[0][0] if fonts else "system-ui, sans-serif"
    return {
        "title": title_m.group(1).strip() if title_m else url,
        "bg": top_colors[0] if len(top_colors) > 0 else "#F6F6F4",
        "ink": top_colors[1] if len(top_colors) > 1 else "#1C1D20",
        "accent": top_colors[2] if len(top_colors) > 2 else "#455CE9",
        "bodyFont": top_font,
        "displayFont": top_font,
        "h1Size": "clamp(2.2rem, 5vw, 3.6rem)",
        "bodySize": "16px",
        "lineHeight": "1.75",
        "radius": "10px",
        "detectedPalette": top_colors,
        "method": "http-static-fallback",
    }


def render_design_md(url: str, info: dict) -> str:
    return f"""# DESIGN.md — 反向提取自 {info.get('title', url)}

> 参考源站：{url}（提取方式：`{info.get('method')}`）。请人工复核强调色与文字对比度后再锁死。

## 1. 提取到的视觉令牌
- 背景色 (`--bg`)：`{info.get('bg')}`
- 主文字色 (`--ink`)：`{info.get('ink')}`
- 强调色 (`--accent`)：`{info.get('accent')}`（控制在全屏面积 5% 以内）
- 标题字体 (`--font-display`)：`{info.get('displayFont')}`
- 正文字体 (`--font-body`)：`{info.get('bodyFont')}`
- H1 / 正文字号：`{info.get('h1Size')}` / `{info.get('bodySize')}`（行高 `{info.get('lineHeight')}`）
- 按钮/卡片圆角 (`--radius`)：`{info.get('radius')}`

## 2. Deslop 反 AI 味红线（默认继承）
- 严禁紫蓝发光渐变、霓虹发光边框与视频上叠加 `backdrop-filter: blur()`。
- 严禁卡片套卡片；桌面 `1440px` 与手机 `390px` 均需 0 横向溢出且触控热区 `>= 44px`。
- 严禁“赋能、重塑、一站式”等空洞 AI 套话。
"""


def main():
    parser = argparse.ArgumentParser(description="Extract a starter DESIGN.md from any live website URL.")
    parser.add_argument("url", help="Target website URL (e.g. https://leerob.com)")
    parser.add_argument("--out", default="", help="Optional output file path (prints to stdout if omitted)")
    args = parser.parse_args()

    try:
        info = extract_via_playwright(args.url)
    except Exception:
        info = extract_via_http(args.url)

    md = render_design_md(args.url, info)
    if args.out:
        Path(args.out).write_text(md, encoding="utf-8")
        print(f"Wrote DESIGN.md draft to {args.out}")
    else:
        print(md)


if __name__ == "__main__":
    main()
