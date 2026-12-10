#!/usr/bin/env python3
"""Lightweight desktop + mobile browser QA audit for personal portfolio sites.

Usage:
  python3 scripts/audit.py https://example.com
  python3 scripts/audit.py http://127.0.0.1:8080 --out ./audit-shots

Requires: pip install playwright && playwright install chromium
"""
import argparse
import json
import os
import sys

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    print("Playwright is not installed. Run: pip install playwright && playwright install chromium", file=sys.stderr)
    sys.exit(1)


VIEWPORTS = [
    ("desktop", 1440, 900),
    ("mobile", 390, 844),
]


def run_audit(url: str, out_dir: str) -> dict:
    os.makedirs(out_dir, exist_ok=True)
    report = {"url": url, "viewports": {}}

    with sync_playwright() as p:
        browser = p.chromium.launch()
        for name, width, height in VIEWPORTS:
            page = browser.new_page(viewport={"width": width, "height": height})
            page_errors = []
            console_errors = []
            page.on("pageerror", lambda err: page_errors.append(str(err)))
            page.on("console", lambda msg: console_errors.append(msg.text) if msg.type == "error" else None)

            page.goto(url, wait_until="domcontentloaded", timeout=30000)
            page.wait_for_timeout(800)

            metrics = page.evaluate(
                """() => {
                  const imgs = [...document.querySelectorAll('img')];
                  const brokenImgs = imgs
                    .filter(img => img.complete && img.naturalWidth === 0)
                    .map(img => img.getAttribute('src'));
                  const h1Count = document.querySelectorAll('h1').length;
                  const smallTargets = [...document.querySelectorAll('a, button')]
                    .filter(el => {
                      const r = el.getBoundingClientRect();
                      return r.width > 0 && r.height > 0 && (r.width < 36 || r.height < 36);
                    }).length;
                  return {
                    scrollWidth: document.documentElement.scrollWidth,
                    innerWidth: window.innerWidth,
                    hasHorizontalOverflow: document.documentElement.scrollWidth > window.innerWidth,
                    scrollHeight: document.documentElement.scrollHeight,
                    h1Count,
                    totalImgs: imgs.length,
                    brokenImgs,
                    smallTouchTargets: smallTargets,
                  };
                }"""
            )

            hero_shot = os.path.join(out_dir, f"{name}-hero.png")
            full_shot = os.path.join(out_dir, f"{name}-full.png")
            page.screenshot(path=hero_shot, full_page=False)
            page.screenshot(path=full_shot, full_page=True)

            report["viewports"][name] = {
                "viewport": f"{width}x{height}",
                "pageErrors": page_errors,
                "consoleErrors": console_errors,
                "metrics": metrics,
                "screenshots": {"hero": hero_shot, "full": full_shot},
            }
            page.close()
        browser.close()
    return report


def main():
    parser = argparse.ArgumentParser(description="Audit a portfolio URL on desktop (1440px) and mobile (390px).")
    parser.add_argument("url", help="Live URL or local dev server URL (e.g. http://127.0.0.1:8000)")
    parser.add_argument("--out", default="./audit-shots", help="Directory to save desktop/mobile screenshots")
    args = parser.parse_args()

    result = run_audit(args.url, args.out)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
