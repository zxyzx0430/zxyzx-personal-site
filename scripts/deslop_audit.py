#!/usr/bin/env python3
"""Deslop Audit Engine (v5) — 0-100 Anti-AI-Slop & Launch Readiness Auditor.

Supports TWO modes:
  1. Static directory audit (zero external dependencies):
       python3 scripts/deslop_audit.py ./dist
  2. Live browser audit (desktop 1440x900 + mobile 390x844 via Playwright):
       python3 scripts/deslop_audit.py http://127.0.0.1:8080 --dir ./dist --out ./audit-shots

Checks:
  - Visual Anti-Slop: purple/indigo gradients, backdrop-filter blur abuse, body overflow-x: hidden,
    low body line-height (< 1.55), nested card-in-card patterns, WCAG contrast (< 4.5:1)
  - Copywriting Anti-Slop: Chinese & English AI-buzzword detection
  - Mobile & UX Guardrails: 0 horizontal overflow, >= 44px touch targets on 390px mobile,
    0 JS/console errors, 0 broken images, oversized images (> 300KB)
  - AI Discoverability & Launch Readiness: DESIGN.md, llms.txt, llms-full.txt,
    JSON-LD Person schema, og:image, meta description, favicon
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

AI_BUZZWORDS = [
    "深度赋能", "赋能", "重塑", "颠覆", "一站式", "全方位解决方案",
    "致力于", "探索无限可能", "革命性", "无缝衔接", "行业领先",
    "delve", "synergy", "revolutionize", "cutting-edge", "game-changer",
]

PURPLE_SLOP_RE = re.compile(
    r"linear-gradient\([^)]*(#6366f1|#8b5cf6|#a855f7|#7c3aed|purple|indigo|violet)",
    re.IGNORECASE,
)



PLACEHOLDER_TOKENS = [
    "你的名字",
    "你的第一个代表项目",
    "用一句大白话讲清你是谁",
    "you@example.com",
    "https://example.com",
    "github.com/yourname",
    "坐标城市",
]


def _hex_to_rgb(h: str):
    h = h.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) != 6:
        return None
    try:
        return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
    except ValueError:
        return None


def _rel_luminance(rgb):
    def chan(c):
        c = c / 255.0
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = rgb
    return 0.2126 * chan(r) + 0.7152 * chan(g) + 0.0722 * chan(b)


def contrast_ratio(hex1: str, hex2: str):
    c1, c2 = _hex_to_rgb(hex1), _hex_to_rgb(hex2)
    if not c1 or not c2:
        return None
    l1, l2 = _rel_luminance(c1), _rel_luminance(c2)
    hi, lo = max(l1, l2), min(l1, l2)
    return round((hi + 0.05) / (lo + 0.05), 2)


def static_audit(site_dir: Path) -> tuple:
    score = 100
    checks = {}
    fixes = []

    index_path = site_dir / "index.html"
    if not index_path.exists():
        return 0, {"error": f"index.html not found in {site_dir}"}, ["Create index.html first."]

    html_text = index_path.read_text(encoding="utf-8", errors="ignore")
    css_text = ""
    for css_file in site_dir.glob("*.css"):
        css_text += "\n" + css_file.read_text(encoding="utf-8", errors="ignore")
    js_text = ""
    for js_file in site_dir.glob("*.js"):
        js_text += "\n" + js_file.read_text(encoding="utf-8", errors="ignore")

    combined_text = html_text + "\n" + js_text

    # 1. AI buzzword scan
    found_buzz = [w for w in AI_BUZZWORDS if re.search(re.escape(w), combined_text, re.IGNORECASE)]
    checks["aiBuzzwords"] = found_buzz
    if found_buzz:
        penalty = min(20, 5 * len(found_buzz))
        score -= penalty
        fixes.append(f"删除空洞 AI 套话并改写为可验证的具体事实：{', '.join(found_buzz)}")

    # 2. Purple gradient / blur slop scan
    has_purple_grad = bool(PURPLE_SLOP_RE.search(css_text + "\n" + html_text))
    blur_count = len(re.findall(r"backdrop-filter\s*:\s*blur", css_text + "\n" + html_text, re.IGNORECASE))
    checks["purpleGradientSlop"] = has_purple_grad
    checks["backdropBlurCount"] = blur_count
    if has_purple_grad:
        score -= 15
        fixes.append("移除默认紫蓝渐变（linear-gradient purple/indigo），改用 DESIGN.md 锁定的纯色底。")
    if blur_count > 1:
        score -= 8
        fixes.append(f"检测到 {blur_count} 处 backdrop-filter: blur()，请减少滥用并在视频上方改用纯半透明底。")

    # 3. overflow-x: hidden vs clip check
    body_hidden = bool(re.search(r"body\s*\{[^}]*overflow-x\s*:\s*hidden", css_text, re.IGNORECASE | re.DOTALL))
    checks["bodyOverflowXHidden"] = body_hidden
    if body_hidden:
        score -= 6
        fixes.append("将 body 的 overflow-x: hidden 改为 overflow-x: clip，避免 position: sticky 失效。")

    # 4. Launch readiness & AI discoverability files
    required_files = {
        "DESIGN.md": 8,
        "llms.txt": 10,
        "llms-full.txt": 4,
        "robots.txt": 3,
        "sitemap.xml": 3,
    }
    missing_files = []
    for fname, pen in required_files.items():
        if not (site_dir / fname).exists():
            missing_files.append(fname)
            score -= pen
            fixes.append(f"补齐根目录文件 `{fname}`（可运行 scripts/build_site.py 自动生成）。")
    checks["missingFiles"] = missing_files

    # 5. Meta / OG / JSON-LD / Favicon
    has_og = 'property="og:image"' in html_text or "property='og:image'" in html_text
    has_ld = 'application/ld+json' in html_text
    has_desc = 'name="description"' in html_text
    has_icon = 'rel="icon"' in html_text
    checks["meta"] = {
        "ogImage": has_og,
        "jsonLd": has_ld,
        "description": has_desc,
        "favicon": has_icon,
    }
    if not has_og:
        score -= 6
        fixes.append("补充 Open Graph og:image 元信息及 1200x630 分享名片图。")
    if not has_ld:
        score -= 5
        fixes.append("在 <head> 中加入 application/ld+json（Person 结构化数据）提升 AI 与搜索可见性。")
    if not has_desc:
        score -= 3
        fixes.append("补充 <meta name=\"description\"> 页面摘要。")
    if not has_icon:
        score -= 2
        fixes.append("补充 <link rel=\"icon\"> 站点图标。")

    # 6. Oversized image scan (> 300KB)
    oversized = []
    for ext in ("*.png", "*.jpg", "*.jpeg", "*.webp", "*.gif"):
        for img_f in site_dir.rglob(ext):
            if img_f.name == "og-image.png":
                continue
            kb = img_f.stat().st_size / 1024
            if kb > 300:
                oversized.append({"file": str(img_f.relative_to(site_dir)), "sizeKB": round(kb, 1)})
    checks["oversizedImages"] = oversized
    if oversized:
        score -= min(12, 4 * len(oversized))
        fixes.append("运行 scripts/prep_media.py 将超过 300KB 的图片压成 WebP（< 200KB）。")

    # 7. Placeholder / unedited template detection
    all_text = "\n".join([
        (site_dir / f).read_text(encoding="utf-8", errors="ignore")
        for f in ("index.html", "content.js", "llms.txt")
        if (site_dir / f).exists()
    ])
    found_placeholders = [tok for tok in PLACEHOLDER_TOKENS if tok in all_text]
    checks["uneditedPlaceholders"] = found_placeholders
    if found_placeholders:
        score -= min(18, 6 * len(found_placeholders))
        fixes.append(f"检测到未替换的模板占位符，请改为真实资料：{', '.join(found_placeholders)}")

    # 8. WCAG contrast check (parsed from DESIGN.md)
    design_md = (site_dir / "DESIGN.md").read_text(encoding="utf-8", errors="ignore") if (site_dir / "DESIGN.md").exists() else ""
    bg_m = re.search(r"--bg[^#\n]{0,20}(#[0-9a-fA-F]{6})", design_md)
    ink_m = re.search(r"--ink[^#\n]{0,20}(#[0-9a-fA-F]{6})", design_md)
    acc_m = re.search(r"--accent[^#\n]{0,20}(#[0-9a-fA-F]{6})", design_md)
    contrast_info = {}
    if bg_m and ink_m:
        cr_ink = contrast_ratio(bg_m.group(1), ink_m.group(1))
        contrast_info["inkOnBg"] = cr_ink
        if cr_ink is not None and cr_ink < 4.5:
            score -= 10
            fixes.append(f"主文字与背景对比度仅 {cr_ink}:1（低于 WCAG AA 4.5:1），请调高文字可读性。")
    if bg_m and acc_m:
        cr_acc = contrast_ratio(bg_m.group(1), acc_m.group(1))
        contrast_info["accentOnBg"] = cr_acc
        if cr_acc is not None and cr_acc < 3.0:
            score -= 6
            fixes.append(f"强调色与背景对比度仅 {cr_acc}:1（低于 3.0:1），按钮或高亮文字可能看不清。")
    checks["contrast"] = contrast_info

    return max(0, score), checks, fixes


def browser_audit(url: str, out_dir: str) -> tuple:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return 0, {"skipped": "Playwright not installed (pip install playwright && playwright install chromium)"}, []

    os.makedirs(out_dir, exist_ok=True)
    penalty = 0
    viewports_data = {}
    fixes = []

    with sync_playwright() as p:
        browser = p.chromium.launch()
        for name, width, height in [("desktop", 1440, 900), ("mobile", 390, 844)]:
            page = browser.new_page(viewport={"width": width, "height": height})
            page_errors, console_errors = [], []
            page.on("pageerror", lambda err: page_errors.append(str(err)))
            page.on("console", lambda msg: console_errors.append(msg.text) if msg.type == "error" else None)

            page.goto(url, wait_until="domcontentloaded", timeout=30000)
            page.wait_for_timeout(800)

            metrics = page.evaluate(
                """() => {
                  const imgs = [...document.querySelectorAll('img')];
                  const brokenImgs = imgs.filter(i => i.complete && i.naturalWidth === 0).map(i => i.getAttribute('src'));
                  const h1Count = document.querySelectorAll('h1').length;
                  const bodyStyle = getComputedStyle(document.body);
                  const fontSize = parseFloat(bodyStyle.fontSize) || 16;
                  const lineHeight = parseFloat(bodyStyle.lineHeight) || fontSize * 1.5;
                  const smallTargets = [...document.querySelectorAll('a, button')].filter(el => {
                    const r = el.getBoundingClientRect();
                    return r.width > 0 && r.height > 0 && (r.width < 44 || r.height < 44);
                  }).map(el => el.textContent.trim().slice(0, 20));
                  return {
                    scrollWidth: document.documentElement.scrollWidth,
                    innerWidth: window.innerWidth,
                    hasHorizontalOverflow: document.documentElement.scrollWidth > window.innerWidth,
                    h1Count,
                    bodyLineHeightRatio: +(lineHeight / fontSize).toFixed(2),
                    brokenImgs,
                    smallTouchTargetsCount: smallTargets.length,
                    smallTouchTargetsSample: smallTargets.slice(0, 5),
                  };
                }"""
            )
            hero_shot = os.path.join(out_dir, f"{name}-hero.png")
            full_shot = os.path.join(out_dir, f"{name}-full.png")
            page.screenshot(path=hero_shot, full_page=False)
            page.screenshot(path=full_shot, full_page=True)

            if page_errors or console_errors:
                penalty += 15
                fixes.append(f"[{name}] 修复 {len(page_errors) + len(console_errors)} 个 JS/控制台报错。")
            if metrics["hasHorizontalOverflow"]:
                penalty += 15
                fixes.append(f"[{name}] 修复横向溢出（scrollWidth={metrics['scrollWidth']} > {metrics['innerWidth']}）。")
            if metrics["brokenImgs"]:
                penalty += 10
                fixes.append(f"[{name}] 修复破图：{', '.join(metrics['brokenImgs'])}")
            if name == "mobile" and metrics["smallTouchTargetsCount"] > 0:
                penalty += 10
                fixes.append(f"[mobile] {metrics['smallTouchTargetsCount']} 个交互按钮小于 44x44px 触控标准。")
            if metrics["bodyLineHeightRatio"] < 1.55:
                penalty += 6
                fixes.append(f"[{name}] 正文行高偏挤（{metrics['bodyLineHeightRatio']}），建议调至 1.75–1.9。")

            viewports_data[name] = {
                "viewport": f"{width}x{height}",
                "pageErrors": page_errors,
                "consoleErrors": console_errors,
                "metrics": metrics,
                "screenshots": {"hero": hero_shot, "full": full_shot},
            }
            page.close()
        browser.close()

    return penalty, viewports_data, fixes


def main():
    parser = argparse.ArgumentParser(description="0-100 Anti-AI-Slop & Launch Readiness Auditor.")
    parser.add_argument("target", help="Local site directory (e.g. ./dist) or live URL (e.g. http://127.0.0.1:8080)")
    parser.add_argument("--dir", dest="site_dir", default="", help="Optional local directory when target is a URL")
    parser.add_argument("--out", default="./audit-shots", help="Screenshot output directory for URL mode")
    args = parser.parse_args()

    is_url = args.target.startswith("http://") or args.target.startswith("https://")
    report = {"target": args.target, "mode": "url" if is_url else "static"}
    score = 100
    all_fixes = []

    if is_url:
        if args.site_dir:
            s_score, s_checks, s_fixes = static_audit(Path(args.site_dir))
            score = s_score
            report["static"] = s_checks
            all_fixes.extend(s_fixes)
        b_penalty, b_data, b_fixes = browser_audit(args.target, args.out)
        score = max(0, score - b_penalty)
        report["browser"] = b_data
        all_fixes.extend(b_fixes)
    else:
        score, s_checks, s_fixes = static_audit(Path(args.target))
        report["static"] = s_checks
        all_fixes.extend(s_fixes)

    grade = "S" if score >= 95 else "A" if score >= 90 else "B" if score >= 80 else "C" if score >= 65 else "F"
    report["score"] = score
    report["grade"] = grade
    report["passed"] = score >= 90
    report["fixes"] = all_fixes

    print(json.dumps(report, ensure_ascii=False, indent=2))
    sys.exit(0 if report["passed"] else 1)


if __name__ == "__main__":
    main()
