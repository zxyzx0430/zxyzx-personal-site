#!/usr/bin/env python3
"""Deterministic Personal Portfolio Compiler (Single Source of Truth -> Full Site).

Given a `site.config.json` and the built-in 20-style registry (`references/styles-20.json`),
compiles a complete, zero-build, anti-AI-slop personal portfolio in < 1 second:
  - index.html (with JSON-LD Person schema + Open Graph / Twitter cards + semantic 5 sections)
  - style.css & app.js & content.js (all 20 real physical layouts + ?style=XX hot-switcher)
  - DESIGN.md (locked project design charter)
  - llms.txt & llms-full.txt (AI-readable plain-text manuals)
  - robots.txt & sitemap.xml
  - og-image.svg (and og-image.png when Pillow is available)

Usage:
  python3 scripts/build_site.py site.config.json --out ./dist
"""
import argparse
import html
import json
import os
import shutil
import sys
from datetime import date
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
STYLES_PATH = ROOT_DIR / "references" / "styles-20.json"
STARTER_DIR = ROOT_DIR / "assets" / "starter"


def load_styles() -> dict:
    with open(STYLES_PATH, "r", encoding="utf-8") as f:
        items = json.load(f)
    return {str(s["id"]).zfill(2): s for s in items}


def hex_to_rgb(h: str) -> tuple:
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))


def generate_design_md(cfg: dict, style: dict) -> str:
    accent = cfg.get("theme", {}).get("accentOverride") or style["accent"]
    radius = cfg.get("theme", {}).get("radiusOverride") or style["radius"]
    sites_md = "\n".join(
        f"- [{s['name']}]({s['url']}) — {s['note']}" for s in style.get("sites", [])
    )
    return f"""# DESIGN.md — {cfg.get('brand', 'Personal Portfolio')}

> 本文件由 `scripts/build_site.py` 根据 `site.config.json` 自动锁定。后续每次让 AI 修改页面前，必须先读取本文件并严格遵守所有变量与禁用红线。

## 1. 选定视觉骨架
- **风格编号与名称**：`{style['id']}` · {style['name']}（{style['en']}）
- **物理布局模式 (`data-renderer`)**：`{style['renderer']}`
- **色彩基调**：`{style['tone']}` · 气质：`{style['mood']}`
- **一句话定义**：{style['summary']}

## 2. 锁定视觉令牌（CSS Tokens）
- 背景色 (`--bg`)：`{style['bg']}`
- 卡片/容器面 (`--surface`)：`{style['surface']}`
- 主文字色 (`--ink`)：`{style['ink']}`
- 次级文字色 (`--muted`)：`{style['muted']}`
- 唯一强调色 (`--accent`)：`{accent}`（全屏面积占比不超过 5%）
- 细分割线 (`--border`)：`{style['border']}`
- 容器圆角 (`--radius`)：`{radius}`
- 按钮圆角 (`--btn-radius`)：`{style['btnRadius']}`
- 主字体风格：`{style['font']}`

## 3. 布局与间距规则
{style['layoutSpec']}

- 正文行距锁定 `1.75–1.9`，单行阅读宽度不超过 `68ch`。
- 桌面端验收宽度：`1440px`；手机端验收宽度：`390px`（0 横向溢出，所有按钮触控热区 `>= 44px`）。
- 禁止对 `body` 使用 `overflow-x: hidden`（统一使用 `overflow-x: clip` 保留 `position: sticky`）。

## 4. Deslop 反 AI 味红线（严禁触碰）
- **风格专属禁令**：{style['anti']}
- **全站通用禁令**：
  - 严禁紫蓝渐变背景、霓虹发光按钮与无意义 `backdrop-filter` 毛玻璃。
  - 严禁「卡片套卡片」或把首屏主标题塞进装饰盒子。
  - 严禁“赋能、重塑、一站式、全方位解决方案”等空洞 AI 套话。

## 5. 绑定参考网站（同风格验货基准）
{sites_md}
"""


def generate_llms_txt(cfg: dict, full: bool = False) -> str:
    brand = cfg.get("brand", "")
    site_url = cfg.get("siteUrl", "").rstrip("/")
    lines = [
        f"# {brand}",
        "",
        f"> {cfg.get('heroTitle', '')}",
        "",
        cfg.get("heroLead", ""),
        "",
        f"- 现状标签：{' / '.join(cfg.get('statusPills', []))}",
    ]
    if site_url:
        lines.append(f"- 主页地址：{site_url}")
    if cfg.get("contact", {}).get("email"):
        lines.append(f"- 联系邮箱：{cfg['contact']['email']}")
    lines.append("")
    lines.append("## 代表项目（Projects）")
    for p in cfg.get("projects", []):
        link_str = " | ".join(f"{l['label']}: {l['href']}" for l in p.get("links", []))
        lines.append(f"- **{p['title']}**：{p['desc']}")
        if p.get("metric"):
            lines.append(f"  - 结果：{p['metric']}")
        if link_str:
            lines.append(f"  - 链接：{link_str}")
        if full and p.get("caseStudy"):
            lines.append("  - 复盘拆解：")
            for step in p["caseStudy"]:
                lines.append(f"    - {step['step']}：{step['text']}")
    lines.append("")
    lines.append("## 文章与工具（Writing & Tools）")
    for e in cfg.get("essays", []):
        lines.append(f"- **{e['title']}**（{e.get('meta', '')}）：{e.get('summary', '')} [{e.get('href', '')}]")
    lines.append("")
    lines.append("## 联系方式（Contact）")
    for l in cfg.get("contact", {}).get("links", []):
        lines.append(f"- {l['label']}：{l['href']}")
    lines.append("")
    return "\n".join(lines)


def generate_og_svg(cfg: dict, style: dict) -> str:
    bg = style["bg"]
    surface = style["surface"]
    ink = style["ink"]
    muted = style["muted"]
    accent = cfg.get("theme", {}).get("accentOverride") or style["accent"]
    brand = html.escape(cfg.get("brand", "Personal Portfolio"))
    title = html.escape(cfg.get("heroTitle", "")[:34])
    eyebrow = html.escape(cfg.get("eyebrow", "PERSONAL PORTFOLIO"))
    pills = "  ·  ".join(html.escape(p) for p in cfg.get("statusPills", [])[:3])
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630">
  <rect width="1200" height="630" fill="{bg}"/>
  <rect x="48" y="48" width="1104" height="534" rx="20" fill="{surface}" stroke="{ink}" stroke-opacity="0.14" stroke-width="2"/>
  <rect x="96" y="108" width="64" height="8" rx="4" fill="{accent}"/>
  <text x="96" y="168" fill="{muted}" font-family="ui-monospace, Menlo, monospace" font-size="22" letter-spacing="3">{eyebrow}</text>
  <text x="96" y="270" fill="{ink}" font-family="-apple-system, PingFang SC, Noto Sans SC, sans-serif" font-size="56" font-weight="700">{brand}</text>
  <text x="96" y="352" fill="{ink}" fill-opacity="0.88" font-family="-apple-system, PingFang SC, Noto Sans SC, sans-serif" font-size="34" font-weight="500">{title}</text>
  <text x="96" y="518" fill="{muted}" font-family="-apple-system, PingFang SC, Noto Sans SC, sans-serif" font-size="24">{pills}</text>
  <text x="1104" y="518" text-anchor="end" fill="{accent}" font-family="ui-monospace, Menlo, monospace" font-size="22" font-weight="700">STYLE {style['id']} · {html.escape(style['en'])}</text>
</svg>
"""


def generate_og_png(out_path: Path, cfg: dict, style: dict) -> bool:
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        return False

    bg = hex_to_rgb(style["bg"])
    surface = hex_to_rgb(style["surface"])
    ink = hex_to_rgb(style["ink"])
    muted = hex_to_rgb(style["muted"])
    accent = hex_to_rgb(cfg.get("theme", {}).get("accentOverride") or style["accent"])

    img = Image.new("RGB", (1200, 630), bg)
    draw = ImageDraw.Draw(img)
    draw.rounded_rectangle([48, 48, 1152, 582], radius=22, fill=surface, outline=muted, width=2)
    draw.rounded_rectangle([96, 108, 176, 118], radius=5, fill=accent)

    font_candidates = [
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
        "/usr/share/fonts/truetype/noto/NotoSansCJK-Bold.ttc",
        "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "C:\\Windows\\Fonts\\msyhbd.ttc",
        "/System/Library/Fonts/PingFang.ttc",
    ]
    font_path = next((p for p in font_candidates if os.path.exists(p)), None)

    def get_font(sz: int):
        if font_path:
            try:
                return ImageFont.truetype(font_path, sz)
            except Exception:
                pass
        return ImageFont.load_default()

    draw.text((96, 142), cfg.get("eyebrow", "PERSONAL PORTFOLIO")[:48], fill=muted, font=get_font(22))
    draw.text((96, 200), cfg.get("brand", "Personal Portfolio")[:24], fill=ink, font=get_font(54))
    hero_t = cfg.get("heroTitle", "")
    f_hero = get_font(30)
    line1, line2 = "", ""
    for ch in hero_t:
        cand = line1 + ch
        if draw.textbbox((0, 0), cand, font=f_hero)[2] <= 980 and not line2:
            line1 = cand
        else:
            cand2 = line2 + ch
            if draw.textbbox((0, 0), cand2 + "…", font=f_hero)[2] <= 980:
                line2 = cand2
            else:
                line2 = line2.rstrip() + "…"
                break
    draw.text((96, 290), line1, fill=ink, font=f_hero)
    if line2:
        draw.text((96, 338), line2, fill=ink, font=f_hero)
    pills = "  ·  ".join(cfg.get("statusPills", [])[:3])
    draw.text((96, 496), pills[:38], fill=muted, font=get_font(21))
    badge_text = f"STYLE {style['id']} · {style['en']}"
    f_badge = get_font(19)
    bw = draw.textbbox((0, 0), badge_text, font=f_badge)[2]
    draw.text((1104 - bw, 498), badge_text, fill=accent, font=f_badge)
    img.save(out_path, format="PNG", optimize=True)
    return True


def build_index_html(cfg: dict, style: dict) -> str:
    brand = html.escape(cfg.get("brand", "个人主页"))
    desc = html.escape(cfg.get("heroTitle", "") + " — " + cfg.get("heroLead", ""))[:160]
    site_url = cfg.get("siteUrl", "").rstrip("/")
    og_img = (site_url + "/og-image.png") if site_url else "./og-image.png"

    person_ld = {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": cfg.get("brand", ""),
        "description": cfg.get("heroTitle", ""),
        "url": site_url or "https://example.com",
        "email": cfg.get("contact", {}).get("email", ""),
        "sameAs": [l["href"] for l in cfg.get("contact", {}).get("links", []) if l.get("href", "").startswith("http")],
    }
    ld_json = json.dumps(person_ld, ensure_ascii=False, indent=2)

    raw_html = (STARTER_DIR / "index.html").read_text(encoding="utf-8")
    raw_html = raw_html.replace("<title>个人主页 · Starter</title>", f"<title>{brand} · 个人主页</title>")
    raw_html = raw_html.replace(
        'content="去 AI 味个人作品集零构建起手骨架，支持 20 套独立视觉骨架热切换。"',
        f'content="{desc}"',
    )
    raw_html = raw_html.replace('content="个人主页"', f'content="{brand}"')
    raw_html = raw_html.replace('>你的名字</a>', f'>{brand}</a>')
    raw_html = raw_html.replace('content="去 AI 味个人作品集零构建起手骨架"', f'content="{desc}"')
    raw_html = raw_html.replace('content="./og-image.png"', f'content="{html.escape(og_img)}"')
    raw_html = raw_html.replace(
        'data-style="01" data-renderer="editorial"',
        f'data-style="{style["id"]}" data-renderer="{style["renderer"]}"',
    )
    favicon_svg = (
        f"data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'>"
        f"<rect width='64' height='64' rx='14' fill='{style['accent'].replace('#', '%23')}'/>"
        f"<text x='50%' y='54%' dominant-baseline='middle' text-anchor='middle' fill='white' font-size='32' font-family='sans-serif'>✦</text></svg>"
    )
    inject = (
        f'  <link rel="icon" href="{favicon_svg}" />\n'
        f'  <script type="application/ld+json">\n{ld_json}\n  </script>\n'
        "</head>"
    )
    return raw_html.replace("</head>", inject, 1)


def compile_site(config_path: Path, out_dir: Path) -> dict:
    with open(config_path, "r", encoding="utf-8") as f:
        cfg = json.load(f)

    styles = load_styles()
    style_id = str(cfg.get("theme", {}).get("styleId", "01")).zfill(2)
    style = styles.get(style_id, styles["01"])

    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "index.html").write_text(build_index_html(cfg, style), encoding="utf-8")
    shutil.copy2(STARTER_DIR / "style.css", out_dir / "style.css")
    shutil.copy2(STARTER_DIR / "app.js", out_dir / "app.js")

    content_js = (
        "// Auto-compiled from site.config.json by scripts/build_site.py\n"
        "window.SITE_DATA = " + json.dumps(cfg, ensure_ascii=False, indent=2) + ";\n"
    )
    (out_dir / "content.js").write_text(content_js, encoding="utf-8")
    (out_dir / "DESIGN.md").write_text(generate_design_md(cfg, style), encoding="utf-8")
    (out_dir / "llms.txt").write_text(generate_llms_txt(cfg, full=False), encoding="utf-8")
    (out_dir / "llms-full.txt").write_text(generate_llms_txt(cfg, full=True), encoding="utf-8")

    site_url = cfg.get("siteUrl", "https://example.com").rstrip("/")
    (out_dir / "_headers").write_text(
        "/*.txt\n  Content-Type: text/plain; charset=utf-8\n"
        "/*.md\n  Content-Type: text/markdown; charset=utf-8\n",
        encoding="utf-8",
    )
    (out_dir / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nSitemap: {site_url}/sitemap.xml\n",
        encoding="utf-8",
    )
    today = date.today().isoformat()
    (out_dir / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"  <url><loc>{site_url}/</loc><lastmod>{today}</lastmod></url>\n"
        f"  <url><loc>{site_url}/llms.txt</loc><lastmod>{today}</lastmod></url>\n"
        f"</urlset>\n",
        encoding="utf-8",
    )

    (out_dir / "og-image.svg").write_text(generate_og_svg(cfg, style), encoding="utf-8")
    png_ok = generate_og_png(out_dir / "og-image.png", cfg, style)

    return {
        "outDir": str(out_dir),
        "styleId": style["id"],
        "renderer": style["renderer"],
        "styleName": style["name"],
        "ogPngGenerated": png_ok,
        "files": sorted(p.name for p in out_dir.iterdir() if p.is_file()),
    }


def main():
    parser = argparse.ArgumentParser(description="Compile site.config.json into a complete anti-AI-slop personal site.")
    parser.add_argument("config", help="Path to site.config.json")
    parser.add_argument("--out", default="./dist", help="Output directory")
    args = parser.parse_args()
    result = compile_site(Path(args.config), Path(args.out))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
