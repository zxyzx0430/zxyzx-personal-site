#!/usr/bin/env python3
"""Deterministically builds the v6.0 Audience-First Interactive Style Picker
(index.html & assets/style-picker.html) from references/styles-20.json & assets/starter/*."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STYLES_JSON = ROOT / "references" / "styles-20.json"
STARTER_DIR = ROOT / "assets" / "starter"


def extract_body_inner(html_text: str) -> str:
    m = re.search(r"<body[^>]*>(.*?)</body>", html_text, re.S)
    if not m:
        return ""
    body = m.group(1)
    body = re.sub(r"<script[^>]*src=[^>]*></script>", "", body)
    return body.strip()


def build_html() -> str:
    styles = json.loads(STYLES_JSON.read_text(encoding="utf-8"))
    starter_css = (STARTER_DIR / "style.css").read_text(encoding="utf-8")
    starter_js = (STARTER_DIR / "app.js").read_text(encoding="utf-8")
    starter_body = extract_body_inner((STARTER_DIR / "index.html").read_text(encoding="utf-8"))

    styles_js = json.dumps(styles, ensure_ascii=False).replace("</script>", "<\\/script>")
    css_js = json.dumps(starter_css, ensure_ascii=False).replace("</script>", "<\\/script>")
    js_js = json.dumps(starter_js, ensure_ascii=False).replace("</script>", "<\\/script>")
    body_js = json.dumps(starter_body, ensure_ascii=False).replace("</script>", "<\\/script>")

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>去 AI 味个人网站选款器 · 6 大交互王炸 + 20 套骨架 + Agent 视角</title>
  <style>
    :root {{
      --bg: #F5F5F3;
      --card: #FFFFFF;
      --ink: #141517;
      --muted: #5F636B;
      --border: rgba(20, 21, 23, 0.11);
      --accent: #3B52E5;
      --sans: -apple-system, BlinkMacSystemFont, "PingFang SC", "Noto Sans SC", "Inter", sans-serif;
      --mono: ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, monospace;
    }}
    *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}
    html, body {{ overflow-x: clip; -webkit-text-size-adjust: 100%; }}
    body {{
      font-family: var(--sans);
      background: var(--bg);
      color: var(--ink);
      line-height: 1.55;
      -webkit-font-smoothing: antialiased;
      padding-bottom: 72px;
    }}
    a {{ color: inherit; text-decoration: none; }}
    button, input {{ font-family: inherit; }}

    /* Topbar */
    .topbar {{ position: sticky; top: 0; z-index: 40; background: #F5F5F3; border-bottom: 1px solid var(--border); }}
    .topbar-inner {{
      width: min(1200px, calc(100% - 26px));
      margin-inline: auto;
      padding: 10px 0;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      flex-wrap: wrap;
    }}
    .brand-group {{ display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }}
    .brand-title {{ font-weight: 800; font-size: 0.98rem; letter-spacing: -0.02em; }}
    .brand-badge {{ font-family: var(--mono); font-size: 0.7rem; padding: 3px 8px; border-radius: 999px; background: #141517; color: #FFFFFF; }}
    .mode-tabs {{ display: inline-flex; background: rgba(20, 21, 23, 0.06); padding: 3px; border-radius: 999px; gap: 3px; }}
    .mode-tab {{
      border: 0; background: transparent; color: var(--muted); font-size: 0.8rem; font-weight: 700;
      padding: 7px 13px; border-radius: 999px; cursor: pointer; min-height: 36px; white-space: nowrap;
    }}
    .mode-tab.active {{ background: #FFFFFF; color: var(--ink); box-shadow: 0 1px 4px rgba(0, 0, 0, 0.08); }}

    /* Demo Banner */
    .demo-banner {{ background: #141517; color: #F5F5F7; border-bottom: 1px solid rgba(255, 255, 255, 0.08); }}
    .demo-banner-inner {{
      width: min(1200px, calc(100% - 26px)); margin-inline: auto; padding: 9px 0;
      display: flex; align-items: center; gap: 8px; overflow-x: auto; scrollbar-width: none;
    }}
    .demo-banner-inner::-webkit-scrollbar {{ display: none; }}
    .demo-label {{ font-size: 0.74rem; color: #A1A1AA; white-space: nowrap; flex-shrink: 0; }}
    .demo-pill {{
      font-size: 0.74rem; font-weight: 600; padding: 5px 11px; border-radius: 999px;
      background: rgba(255, 255, 255, 0.1); color: #FFFFFF; white-space: nowrap; flex-shrink: 0;
      border: 1px solid rgba(255, 255, 255, 0.12);
    }}
    .demo-pill.gh {{ margin-left: auto; background: transparent; color: #93C5FD; border-color: rgba(147, 197, 253, 0.3); }}

    .main {{ width: min(1200px, calc(100% - 26px)); margin: 20px auto 0; }}
    .hidden {{ display: none !important; }}

    /* Hero Before/After Interactive Wipe Slider */
    .hero-compare {{
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 20px;
      padding: clamp(16px, 3vw, 28px);
      box-shadow: 0 10px 30px rgba(20, 21, 23, 0.05);
    }}
    .hc-head {{
      display: flex; align-items: flex-end; justify-content: space-between; gap: 12px; flex-wrap: wrap; margin-bottom: 16px;
    }}
    .hc-head h1 {{ font-size: clamp(1.25rem, 3.2vw, 1.85rem); letter-spacing: -0.03em; line-height: 1.22; }}
    .hc-head p {{ font-size: 0.86rem; color: var(--muted); margin-top: 4px; }}

    .wipe-stage {{
      position: relative;
      height: 230px;
      border-radius: 14px;
      overflow: hidden;
      border: 1.5px solid var(--ink);
      user-select: none;
      touch-action: pan-y;
    }}
    .wipe-layer {{
      position: absolute; inset: 0; padding: 18px; display: flex; flex-direction: column; justify-content: space-between;
    }}
    .wipe-after {{ background: #F6F6F4; color: #141517; }}
    .wipe-tag {{
      display: inline-flex; align-items: center; gap: 6px; font-family: var(--mono);
      font-size: 0.68rem; font-weight: 700; padding: 4px 9px; border-radius: 999px; width: fit-content;
    }}
    .wipe-after .wipe-tag {{ background: #141517; color: #FFFFFF; }}
    .wipe-after-grid {{ display: grid; grid-template-columns: 1.2fr 1fr; gap: 10px; margin-top: 10px; flex: 1; }}
    .wipe-card-clean {{
      background: #FFFFFF; border: 1px solid rgba(20, 21, 23, 0.14); border-top: 3px solid #141517;
      border-radius: 10px; padding: 12px; display: flex; flex-direction: column; justify-content: space-between;
    }}
    .wipe-card-clean strong {{ font-size: 0.94rem; }}
    .wipe-card-clean span {{ font-size: 0.74rem; color: #5F636B; }}
    .wipe-agent-pill {{
      font-family: var(--mono); font-size: 0.68rem; color: #0F766E; background: #F0FDFA;
      border: 1px solid rgba(15, 118, 110, 0.25); padding: 4px 8px; border-radius: 6px; width: fit-content;
    }}

    .wipe-before {{
      background: linear-gradient(135deg, #312E81 0%, #6D28D9 52%, #2563EB 100%);
      color: #FFFFFF;
      clip-path: inset(0 50% 0 0);
    }}
    .wipe-before .wipe-tag {{ background: rgba(255, 255, 255, 0.2); color: #FFFFFF; }}
    .wipe-slop-center {{ text-align: center; margin: auto; max-width: 320px; }}
    .wipe-slop-center h3 {{ font-size: 1.05rem; margin-bottom: 6px; }}
    .wipe-slop-center p {{ font-size: 0.76rem; opacity: 0.85; }}
    .wipe-slop-3 {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 6px; margin-top: 10px; }}
    .wipe-slop-3 div {{ background: rgba(255, 255, 255, 0.14); border-radius: 8px; padding: 8px 4px; font-size: 0.66rem; text-align: center; }}

    .wipe-divider {{
      position: absolute; top: 0; bottom: 0; left: 50%; width: 2px; background: #FFFFFF;
      box-shadow: 0 0 0 1px rgba(0, 0, 0, 0.4); pointer-events: none;
    }}
    .wipe-knob {{
      position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%);
      width: 36px; height: 36px; border-radius: 50%; background: #141517; color: #FFFFFF;
      border: 2px solid #FFFFFF; display: flex; align-items: center; justify-content: center;
      font-size: 0.78rem; font-weight: 800; pointer-events: none; box-shadow: 0 4px 14px rgba(0, 0, 0, 0.35);
    }}
    .wipe-range {{
      position: absolute; inset: 0; width: 100%; height: 100%; opacity: 0; cursor: ew-resize; margin: 0;
    }}

    /* 10-Second Live Personalization Bar */
    .live-try-bar {{
      margin-top: 14px;
      background: #FAFAF8;
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 12px;
      display: grid;
      grid-template-columns: 1fr 1.6fr auto;
      gap: 8px;
      align-items: center;
    }}
    .live-try-bar input {{
      min-height: 42px;
      padding: 0 12px;
      border-radius: 10px;
      border: 1px solid var(--border);
      background: #FFFFFF;
      font-size: 0.86rem;
      color: var(--ink);
    }}
    .live-try-hint {{
      font-size: 0.76rem;
      color: var(--accent);
      font-weight: 700;
      white-space: nowrap;
      padding: 0 6px;
    }}

    /* Section Headings */
    .sec-bar {{
      display: flex; align-items: baseline; justify-content: space-between; gap: 10px; flex-wrap: wrap;
      margin: 26px 0 12px;
    }}
    .sec-bar h2 {{ font-size: 1.15rem; letter-spacing: -0.02em; }}
    .sec-bar span {{ font-size: 0.8rem; color: var(--muted); }}

    /* Filter Chips */
    .filter-row {{ display: flex; gap: 8px; overflow-x: auto; padding-bottom: 8px; margin-bottom: 12px; scrollbar-width: none; }}
    .filter-row::-webkit-scrollbar {{ display: none; }}
    .filter-chip {{
      border: 1px solid var(--border); background: #FFFFFF; color: var(--muted);
      padding: 7px 14px; border-radius: 999px; font-size: 0.8rem; font-weight: 600;
      cursor: pointer; white-space: nowrap; min-height: 36px;
    }}
    .filter-chip.active {{ background: var(--ink); color: #FFFFFF; border-color: var(--ink); }}

    /* Style Cards Grid */
    .style-grid {{ display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14px; }}
    .s-card {{
      background: var(--card); border: 1px solid var(--border); border-radius: 16px;
      overflow: hidden; display: flex; flex-direction: column;
      transition: transform 0.16s ease, box-shadow 0.16s ease;
    }}
    .s-card:hover {{ transform: translateY(-2px); box-shadow: 0 10px 26px rgba(20, 21, 23, 0.08); }}
    .s-card.flagship {{ border: 1.5px solid #141517; }}

    .s-thumb-link {{ display: block; text-decoration: none; color: inherit; cursor: pointer; }}
.s-thumb-link:hover .s-thumb {{ filter: brightness(0.98); }}
.s-thumb-link:hover .s-thumb-cta {{ opacity: 1; transform: translateY(0); }}
.s-thumb-cta {{ position: absolute; right: 10px; bottom: 8px; background: rgba(17,17,17,0.84); color: #fff; font-family: var(--mono); font-size: 0.62rem; font-weight: 700; padding: 3px 8px; border-radius: 999px; opacity: 0.92; transition: transform 0.14s ease, opacity 0.14s ease; }}
.s-thumb {{ position: relative; 
      height: 148px; padding: 13px; display: flex; flex-direction: column; justify-content: space-between;
      border-bottom: 1px solid var(--border); overflow: hidden;
    }}
    .s-thumb-top {{ display: flex; align-items: center; justify-content: space-between; font-family: var(--mono); font-size: 0.66rem; font-weight: 700; opacity: 0.88; }}
    .s-thumb-wire {{ display: grid; gap: 6px; margin-top: 8px; flex: 1; }}
    .s-bar {{ height: 8px; border-radius: 2px; opacity: 0.85; }}
    .s-bar.sm {{ height: 5px; opacity: 0.48; width: 68%; }}

    .s-body {{ padding: 14px; display: flex; flex-direction: column; gap: 7px; flex: 1; }}
    .s-title-row {{ display: flex; align-items: center; justify-content: space-between; gap: 6px; }}
    .s-name {{ font-weight: 800; font-size: 0.96rem; }}
    .s-feat {{ font-family: var(--mono); font-size: 0.68rem; padding: 2px 7px; border-radius: 999px; background: rgba(59, 82, 229, 0.1); color: var(--accent); font-weight: 700; white-space: nowrap; }}
    .s-summary {{ font-size: 0.82rem; color: var(--muted); line-height: 1.5; }}
    .s-actions {{ margin-top: auto; padding-top: 8px; display: grid; grid-template-columns: 1fr 1fr; gap: 7px; }}
    .s-btn {{
      display: inline-flex; align-items: center; justify-content: center; min-height: 40px; padding: 0 10px;
      border-radius: 10px; font-size: 0.78rem; font-weight: 700; cursor: pointer;
      border: 1px solid var(--border); background: #FAFAF8; color: var(--ink); text-align: center;
    }}
    .s-btn.primary {{ background: var(--ink); color: #FFFFFF; border-color: var(--ink); }}
    .s-btn.prompt {{ grid-column: span 2; background: rgba(59, 82, 229, 0.08); color: var(--accent); border-color: rgba(59, 82, 229, 0.25); }}

    /* Wizard Card */
    .wiz-card {{
      max-width: 720px; margin: 12px auto 0; background: var(--card); border: 1px solid var(--border);
      border-radius: 18px; padding: clamp(18px, 4vw, 32px); box-shadow: 0 10px 30px rgba(20, 21, 23, 0.05);
    }}
    .wiz-progress-row {{ display: flex; align-items: center; gap: 12px; margin-bottom: 20px; }}
    .wiz-bar {{ flex: 1; height: 5px; border-radius: 999px; background: rgba(20, 21, 23, 0.08); overflow: hidden; }}
    .wiz-bar-fill {{ height: 100%; background: var(--ink); border-radius: 999px; transition: width 0.25s ease; }}
    .wiz-step-num {{ font-family: var(--mono); font-size: 0.78rem; color: var(--muted); font-weight: 700; }}
    .wiz-q {{ font-size: clamp(1.15rem, 3.2vw, 1.5rem); font-weight: 800; line-height: 1.3; }}
    .wiz-sub {{ margin-top: 6px; font-size: 0.88rem; color: var(--muted); }}
    .wiz-opts {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px; margin-top: 18px; }}
    .wiz-opt {{
      text-align: left; background: #FAFAF8; border: 1.5px solid var(--border); border-radius: 14px;
      padding: 13px 15px; min-height: 56px; cursor: pointer; display: flex; flex-direction: column; gap: 4px;
    }}
    .wiz-opt:hover {{ border-color: var(--ink); background: #FFFFFF; }}
    .wiz-opt-title {{ font-weight: 700; font-size: 0.92rem; }}
    .wiz-opt-desc {{ font-size: 0.78rem; color: var(--muted); }}
    .wiz-foot {{ margin-top: 20px; padding-top: 14px; border-top: 1px solid var(--border); display: flex; justify-content: space-between; gap: 10px; }}
    .btn-ghost {{ border: 1px solid var(--border); background: transparent; color: var(--ink); padding: 8px 14px; min-height: 38px; border-radius: 999px; font-size: 0.82rem; font-weight: 600; cursor: pointer; }}
    .btn-ghost:disabled {{ opacity: 0.38; cursor: not-allowed; }}

    /* Modal */
    .modal-bg {{ position: fixed; inset: 0; background: rgba(15, 16, 20, 0.56); z-index: 80; display: flex; align-items: center; justify-content: center; padding: 14px; }}
    .modal {{ width: min(700px, 100%); max-height: 90dvh; overflow-y: auto; background: #FFFFFF; border-radius: 18px; padding: 20px; display: flex; flex-direction: column; gap: 14px; }}
    .modal-head {{ display: flex; align-items: center; justify-content: space-between; gap: 10px; border-bottom: 1px solid var(--border); padding-bottom: 10px; }}
    .modal-close {{ min-width: 38px; min-height: 38px; border-radius: 999px; border: 1px solid var(--border); background: #F5F5F3; cursor: pointer; font-weight: 700; }}
    .ref-list {{ display: grid; gap: 8px; }}
    .ref-item {{ display: flex; justify-content: space-between; align-items: center; gap: 10px; padding: 10px 12px; border: 1px solid var(--border); border-radius: 10px; font-size: 0.82rem; }}
    .ref-item strong {{ display: block; }}
    .ref-item span {{ font-size: 0.76rem; color: var(--muted); }}
    .export-row {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; }}

    @media (max-width: 960px) {{ .style-grid {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }} }}
    @media (max-width: 640px) {{
      .topbar-inner {{ flex-direction: column; align-items: stretch; }}
      .mode-tabs {{ width: 100%; display: grid; grid-template-columns: 1fr 1fr; }}
      .live-try-bar {{ grid-template-columns: 1fr; }}
      .wipe-after-grid {{ grid-template-columns: 1fr; }}
      .wipe-stage {{ height: 250px; }}
      .wiz-opts, .style-grid, .export-row {{ grid-template-columns: 1fr; }}
    }}
  </style>
</head>
<body>
  <header class="topbar">
    <div class="topbar-inner">
      <div class="brand-group">
        <span class="brand-title">去 AI 味个人网站选款器</span>
        <span class="brand-badge">v6.0 · Agent 视角</span>
      </div>
      <div class="mode-tabs" role="tablist">
        <button type="button" class="mode-tab active" id="tabExplore">🔥 直接玩 20 套骨架</button>
        <button type="button" class="mode-tab" id="tabWizard">🧭 30 秒 4 题测风格</button>
      </div>
    </div>
  </header>

  <div class="demo-banner">
    <div class="demo-banner-inner">
      <span class="demo-label">在线真站（支持切 🤖 Agent 视角）：</span>
      <a class="demo-pill" href="./examples/ai-pm/?style=01">AI 产品经理 (#01) ↗</a>
      <a class="demo-pill" href="./examples/indie-dev/?style=19">博朗硬件面板 (#19) ↗</a>
      <a class="demo-pill" href="./examples/designer/?style=05">瑞士红黑网格 (#05) ↗</a>
      <a class="demo-pill gh" href="https://github.com/zxyzx0430/zxyzx-personal-site" target="_blank" rel="noopener noreferrer">GitHub 开源仓 ↗</a>
    </div>
  </div>

  <main class="main">
    <!-- Explore First View -->
    <section id="exploreSection">
      <div class="hero-compare">
        <div class="hc-head">
          <div>
            <h1>拖动滑块：干掉 AI 紫蓝丑模板，10 秒预览你的个人网站</h1>
            <p>左：直接问 AI 吐出的同质化紫蓝模板 · 右：去 AI 味独立骨架 + 自动编译 llms.txt（AI Agent 一秒读懂）</p>
          </div>
        </div>

        <div class="wipe-stage" id="wipeStage">
          <div class="wipe-layer wipe-after">
            <span class="wipe-tag">AFTER · 去 AI 味成品 · 100/100 Grade S</span>
            <div class="wipe-after-grid">
              <div class="wipe-card-clean">
                <div>
                  <strong id="previewBrand">你的名字</strong>
                  <div style="font-size:0.78rem;color:#5F636B;margin-top:4px" id="previewBio">把想法做成能直接点开的真实产品与复盘</div>
                </div>
                <span class="wipe-agent-pill">🤖 llms.txt 已就绪 · Agent 0.4s 读懂</span>
              </div>
              <div class="wipe-card-clean">
                <span style="font-family:var(--mono);font-size:0.68rem;color:#3B52E5;font-weight:700">PROJECT 01 · VERIFIED</span>
                <strong>真实可交互 Demo + 完整复盘抽屉</strong>
                <span>硬规则脚本验收 &lt; 90 分打回重写</span>
              </div>
            </div>
          </div>

          <div class="wipe-layer wipe-before" id="wipeBefore">
            <span class="wipe-tag">BEFORE · 常见 AI 紫蓝模板 · 82 分拦截</span>
            <div class="wipe-slop-center">
              <h3>✨ 赋能未来 · 打造行业闭环 ✨</h3>
              <p>我是全栈创新先锋，致力于用前沿 AI 引领数字化转型（Lorem Ipsum 占位符）</p>
              <div class="wipe-slop-3">
                <div>🚀 极致创新</div>
                <div>💡 底层逻辑</div>
                <div>🔥 全方位赋能</div>
              </div>
            </div>
            <span style="font-size:0.7rem;opacity:0.75;text-align:center">无真实指标 · 无 llms.txt · 一眼 AI 味</span>
          </div>

          <div class="wipe-divider" id="wipeDivider"></div>
          <div class="wipe-knob" id="wipeKnob">⇄</div>
          <input type="range" min="5" max="95" value="48" class="wipe-range" id="wipeRange" aria-label="拖动对比 AI 丑模板与去 AI 味成品" />
        </div>

        <div class="live-try-bar">
          <input id="liveName" type="text" placeholder="输入你的名字（如：林知微）" />
          <input id="liveBio" type="text" placeholder="输入一句话定位（如：做效率工具的独立开发者）" />
          <span class="live-try-hint">✨ 点下方任意「真站试穿」实时生效</span>
        </div>
      </div>

      <div class="sec-bar">
        <h2>🔥 精选 6 大王炸交互骨架</h2>
        <span>每套都有专属真实交互 + 底部一键切「🤖 Agent 视角」</span>
      </div>
      <div class="style-grid" id="flagshipGrid"></div>

      <div class="sec-bar">
        <h2>全部 20 套独立布局库（100 个实测高审美参考站）</h2>
        <span>按底色与气质筛选</span>
      </div>
      <div class="filter-row" id="filterRow">
        <button type="button" class="filter-chip active" data-tone="all">全部 20 套</button>
        <button type="button" class="filter-chip" data-tone="light">浅色清爽</button>
        <button type="button" class="filter-chip" data-tone="dark">深色极客</button>
        <button type="button" class="filter-chip" data-tone="tactile">复古 / 工业质感</button>
        <button type="button" class="filter-chip" data-tone="bold">撞色 / 先锋海报</button>
      </div>
      <div class="style-grid" id="galleryGrid"></div>
    </section>

    <!-- Wizard View -->
    <section id="wizardSection" class="hidden">
      <div class="wiz-card" id="wizCard">
        <div class="wiz-progress-row">
          <div class="wiz-bar"><div class="wiz-bar-fill" id="wizFill" style="width:25%"></div></div>
          <span class="wiz-step-num" id="wizNum">01 / 04</span>
        </div>
        <h2 class="wiz-q" id="wizQ"></h2>
        <p class="wiz-sub" id="wizSub"></p>
        <div class="wiz-opts" id="wizOpts"></div>
        <div class="wiz-foot">
          <button type="button" class="btn-ghost" id="prevStepBtn">← 上一步</button>
          <button type="button" class="btn-ghost" id="backExploreBtn">返回直接浏览 →</button>
        </div>
      </div>

      <div id="matchSection" class="hidden" style="margin-top:20px">
        <div class="sec-bar">
          <h2>为你匹配的前 6 套高审美骨架</h2>
          <button type="button" class="btn-ghost" id="restartWizBtn">重答 4 题</button>
        </div>
        <div class="style-grid" id="matchGrid"></div>
      </div>
    </section>
  </main>

  <!-- Detail & Export Modal -->
  <div class="modal-bg hidden" id="detailModal">
    <div class="modal" role="dialog" aria-modal="true">
      <div class="modal-head">
        <div>
          <strong id="mTitle" style="font-size:1.08rem"></strong>
          <div id="mSub" style="font-size:0.78rem;color:var(--muted)"></div>
        </div>
        <button type="button" class="modal-close" id="mClose">✕</button>
      </div>
      <p id="mSummary" style="font-size:0.86rem;color:var(--muted)"></p>
      <button type="button" class="s-btn primary" id="modalCopyPromptBtn" style="min-height:44px">📋 一键复制 AI 建站提示词（贴进 Antigravity / Cursor 直接生成）</button>
      <div class="export-row">
        <button type="button" class="s-btn" id="downloadHtmlBtn">下载单文件 index.html</button>
        <button type="button" class="s-btn" id="downloadConfigBtn">下载 site.config.json</button>
      </div>
      <div>
        <div style="font-weight:700;font-size:0.84rem;margin-bottom:8px">5 个真实高审美参考网站</div>
        <div class="ref-list" id="mRefs"></div>
      </div>
    </div>
  </div>

  <script>
    const STYLES = {styles_js};
    const STARTER_CSS_BUNDLE = {css_js};
    const STARTER_JS_BUNDLE = {js_js};
    const STARTER_BODY_BUNDLE = {body_js};

    const FLAGSHIP_META = {{
      '01': 'zxyzx同款建筑灰',
      '11': '实时时钟+热力图',
      '16': '真能打字命令行',
      '15': '复古桌面+文件夹',
      '19': '实体拨杆工业面板',
      '05': '瑞士红黑满格'
    }};
    const FLAGSHIP_IDS = ['01', '11', '16', '15', '19', '05'];

    const QUESTIONS = [
      {{ key: 'audience', q: '你的个人网站主要想给谁看？', sub: '决定首页信息密度与第一屏表达方式。', opts: [
        {{ v: 'pm', t: '产品 / 业务 / 合作方', d: '重点展示项目复盘、思考框架与清晰联系方式' }},
        {{ v: 'dev', t: '开发者 / 技术团队', d: '突出工程架构、开源项目、终端或精密参数质感' }},
        {{ v: 'designer', t: '设计 / 品牌 / 创意客户', d: '大留白画册、瑞士网格或强视觉海报表现力' }},
        {{ v: 'writer', t: '独立作者 / 研究者', d: '安静长阅读、数字花园笔记或学术档案排印' }}
      ]}},
      {{ key: 'tone', q: '你偏好哪种底色与质感？', sub: '全系锁定高对比度，零紫蓝渐变。', opts: [
        {{ v: 'light', t: '浅色纸面 / 建筑灰', d: '克制耐看，最适合简历与专业合作' }},
        {{ v: 'dark', t: '深色暗黑 / 极客夜色', d: '专注感强，突出代码、硬件或影像作品' }},
        {{ v: 'tactile', t: '复古桌面 / 博朗硬件', d: '实体触感、硬阴影窗口或工业铭牌刻度' }},
        {{ v: 'bold', t: '先锋海报 / 大胆撞色', d: '超高辨识度，三秒让人记住你' }}
      ]}},
      {{ key: 'layout', q: '你更喜欢哪种页面物理骨架？', sub: '决定整站结构而非配色皮肤。', opts: [
        {{ v: 'editorial', t: '杂志编辑 / 经典双栏', d: '清晰阅读节奏，图文并重' }},
        {{ v: 'bento', t: 'Bento 便当盒 / 模块拼图', d: '一屏多信息块，手机端也是拼图感' }},
        {{ v: 'sidebar', t: '固定侧栏 / 网格索引', d: '像专业软件或设计年鉴，检索极快' }},
        {{ v: 'minimal', t: '极致单栏 / 命令行 / 窗口', d: '去冗余装饰，靠排印或交互隐喻立住' }}
      ]}},
      {{ key: 'mood', q: '希望访客打开 5 秒后的第一感受？', sub: '用于最后一步精准排序。', opts: [
        {{ v: 'restrained', t: '克制、专业、靠谱', d: 'Apple / Linear / 建筑画册气质' }},
        {{ v: 'geek', t: '硬核、精密、极客', d: '终端、博朗工业、开源工程师气质' }},
        {{ v: 'warm', t: '温柔、松弛、有温度', d: '数字花园、纸书出版、独立书房' }},
        {{ v: 'expressive', t: '先锋、锐利、有记忆点', d: '瑞士红黑、巨字海报、新粗野撞色' }}
      ]}}
    ];

    let step = 0;
    const answers = {{}};
    let currentTone = 'all';
    let activeStyle = null;

    function esc(str) {{
      return String(str || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
    }}

    function getUserBrand() {{ return document.getElementById('liveName').value.trim() || '你的名字'; }}
    function getUserBio() {{ return document.getElementById('liveBio').value.trim() || '把想法做成能直接点开的真实产品与复盘'; }}

    function buildDemoUrl(styleId) {{
      const params = new URLSearchParams();
      params.set('style', styleId);
      const n = document.getElementById('liveName').value.trim();
      const b = document.getElementById('liveBio').value.trim();
      if (n) params.set('name', n);
      if (b) params.set('bio', b);
      return './examples/ai-pm/?' + params.toString();
    }}

    function buildAiPrompt(s) {{
      return `请用开源仓库 zxyzx0430/zxyzx-personal-site 的 v6.0 规范帮我搭建个人网站：\\n` +
        `- 我的名字：${{getUserBrand()}}\\n` +
        `- 一句话定位：${{getUserBio()}}\\n` +
        `- 锁定风格骨架：#${{s.id}} ${{s.name}}（data-renderer="${{s.renderer}}"）\\n` +
        `- 配色令牌：bg=${{s.bg}}, surface=${{s.surface}}, ink=${{s.ink}}, accent=${{s.accent}}, font=${{s.font}}\\n` +
        `- 严禁触碰红线：${{s.anti}}；禁止紫蓝渐变、禁止假数据占位、禁止空洞 AI 套话\\n` +
        `- 必须同步编译 llms.txt 与 llms-full.txt 适配 AI Agent 检索，并通过 scripts/deslop_audit.py >= 90 分验收。`;
    }}

    function copyText(text, btn, okLabel) {{
      const orig = btn.textContent;
      if (navigator.clipboard && navigator.clipboard.writeText) {{
        navigator.clipboard.writeText(text).then(() => {{
          btn.textContent = okLabel;
          setTimeout(() => {{ btn.textContent = orig; }}, 2200);
        }});
      }}
    }}

    const wipeRange = document.getElementById('wipeRange');
    function updateWipe(val) {{
      const pct = Number(val);
      document.getElementById('wipeBefore').style.clipPath = `inset(0 ${{100 - pct}}% 0 0)`;
      document.getElementById('wipeDivider').style.left = pct + '%';
      document.getElementById('wipeKnob').style.left = pct + '%';
    }}
    wipeRange.addEventListener('input', (e) => updateWipe(e.target.value));
    updateWipe(48);

    function syncLivePersonalization() {{
      document.getElementById('previewBrand').textContent = getUserBrand();
      document.getElementById('previewBio').textContent = getUserBio();
      document.querySelectorAll('a[data-demo-style]').forEach(a => {{
        a.href = buildDemoUrl(a.dataset.demoStyle);
      }});
    }}
    document.getElementById('liveName').addEventListener('input', syncLivePersonalization);
    document.getElementById('liveBio').addEventListener('input', syncLivePersonalization);

    const INTERACTIVE_META = {{
      '01': '⚡ 刊号配色切换 + 跑马灯暂停',
      '02': '⚡ 章节索引树 + 平滑锚点',
      '03': '⚡ 大字报 + 24px 基线网格',
      '04': '⚡ BibTeX 折叠 + 一键复制',
      '05': '⚡ 编号矩阵筛选 + 参考网格线',
      '06': '⚡ 宽银幕展陈 + 展厅灯光切',
      '07': '⚡ IDE 代码 Tab 切换与复制',
      '08': '⚡ 黑曜石极性反色开关',
      '09': '⚡ 场记板分镜 + 2.39:1 遮幅',
      '10': '⚡ 霓虹舞台灯光 + 互动打卡',
      '11': '⚡ 实时时钟 + 20 格打卡热力图',
      '12': '⚡ Edge 延迟遥测实时刷新',
      '13': '⚡ [[双链标签]] 即时过滤',
      '14': '⚡ 宣纸/棉纸/牛皮纸质感切',
      '15': '⚡ OS 文件夹 + 清空废纸篓',
      '16': '⚡ 真可打字 CLI 命令行',
      '17': '⚡ 3 句宣言大字海报换页',
      '18': '⚡ 3 套撞色实验 + 贴纸计数',
      '19': '⚡ 实体拨杆待机 + 旋钮增益',
      '20': '⚡ 交付/Agent 维度动态柱图'
    }};

    function thumbHtml(s) {{
      const r = s.renderer;
      let wire = '';
      if (r === 'editorial') {{
        wire = `<div style="background:#8D8E90;color:#fff;border-radius:8px;padding:8px;flex:1;display:flex;flex-direction:column;justify-content:space-between">
          <div style="font-family:var(--mono);font-size:0.56rem;opacity:0.9">ISSUE 01 · MARQUEE ⏸</div>
          <div style="display:flex;gap:5px"><span style="width:14px;height:14px;border-radius:50%;background:#455CE9"></span><span style="width:14px;height:14px;border-radius:50%;background:#1C1D20"></span><span style="width:14px;height:14px;border-radius:50%;background:#9A3412"></span></div>
        </div>`;
      }} else if (r === 'sidebar') {{
        wire = `<div style="display:grid;grid-template-columns:56px 1fr;gap:6px;flex:1">
          <div style="border-right:1.5px solid ${{s.border}};padding-right:5px;font-family:var(--mono);font-size:0.54rem;display:grid;gap:3px"><span style="color:${{s.accent}};font-weight:700">01 简介</span><span>02 作品</span><span>03 笔记</span></div>
          <div style="display:flex;flex-direction:column;justify-content:center;gap:5px"><div class="s-bar" style="background:${{s.ink}};width:82%"></div><div class="s-bar sm" style="background:${{s.muted}};width:65%"></div></div>
        </div>`;
      }} else if (r === 'puretype') {{
        wire = `<div style="border-top:1px solid ${{s.border}};border-bottom:1px solid ${{s.border}};padding:6px 0;flex:1;display:flex;flex-direction:column;justify-content:space-between;background-image:linear-gradient(to bottom,rgba(17,17,17,0.06) 1px,transparent 1px);background-size:100% 12px">
          <div style="font-weight:800;font-size:0.95rem;letter-spacing:-0.03em">Aa Pure Type</div>
          <div style="font-family:var(--mono);font-size:0.55rem;color:${{s.muted}}">[Aa 大字报] [⊞ 基线网格]</div>
        </div>`;
      }} else if (r === 'academic') {{
        wire = `<div style="border-left:3px solid ${{s.accent}};padding-left:8px;flex:1;display:flex;flex-direction:column;justify-content:space-between;font-family:Georgia,serif">
          <div style="font-size:0.72rem;font-weight:700">Abstract &amp; BibTeX</div>
          <div style="font-family:var(--mono);font-size:0.55rem;background:${{s.surface}};border:1px solid ${{s.border}};padding:3px 5px">@misc{{author2026}} 📋</div>
        </div>`;
      }} else if (r === 'swiss') {{
        wire = `<div style="display:grid;grid-template-columns:1fr 1fr;border:1.5px solid ${{s.ink}};flex:1">
          <div style="border-right:1.5px solid ${{s.ink}};padding:6px"><span style="background:${{s.accent}};color:#fff;font-size:0.56rem;padding:1px 4px;font-family:var(--mono)">01</span> <span style="font-family:var(--mono);font-size:0.56rem">02 03</span></div>
          <div style="padding:6px;font-family:var(--mono);font-size:0.56rem">⊞ 12-COL GRID</div>
        </div>`;
      }} else if (r === 'gallery') {{
        wire = `<div style="display:grid;grid-template-columns:1fr 1fr;gap:6px;flex:1">
          <div style="background:#ECEAE4;border:1px solid ${{s.border}};border-radius:4px;padding:6px;font-size:0.56rem;font-family:var(--mono)">FRAME 01</div>
          <div style="background:#FFFFFF;border:1px solid ${{s.border}};border-radius:4px;padding:6px;font-size:0.56rem;font-family:var(--mono)">LIGHT ☀</div>
        </div>`;
      }} else if (r === 'darksplit') {{
        wire = `<div style="background:#07101E;border:1px solid ${{s.border}};border-radius:6px;padding:6px;flex:1;font-family:var(--mono);font-size:0.56rem;color:${{s.accent}}">
          <div style="display:flex;gap:6px;border-bottom:1px solid ${{s.border}};padding-bottom:3px;margin-bottom:4px"><span>profile.ts</span><span style="opacity:0.55">stack.json</span></div>
          <div>export const me = true;</div>
        </div>`;
      }} else if (r === 'monolith') {{
        wire = `<div style="border:1px solid rgba(255,255,255,0.22);padding:8px;flex:1;display:flex;align-items:center;justify-content:space-between;font-family:var(--mono);font-size:0.62rem">
          <span>MONOLITH</span><span style="background:#fff;color:#000;padding:2px 6px;font-weight:700">◐ INVERT</span>
        </div>`;
      }} else if (r === 'cinematic') {{
        wire = `<div style="background:#050608;border-top:6px solid #000;border-bottom:6px solid #000;padding:6px;flex:1;display:flex;flex-direction:column;justify-content:space-between;font-family:var(--mono);font-size:0.56rem">
          <span>🎬 SCENE 01 · 2.39:1</span><span style="color:${{s.accent}}">DIRECTOR CUT ▶</span>
        </div>`;
      }} else if (r === 'stage') {{
        wire = `<div style="border:1.5px solid #CCF381;border-radius:10px;padding:7px;flex:1;display:flex;flex-direction:column;justify-content:space-between">
          <div style="color:#CCF381;font-weight:800;font-size:0.74rem">STAGE LIGHT ⚡</div>
          <div style="display:flex;gap:5px"><span style="width:12px;height:12px;border-radius:50%;background:#CCF381"></span><span style="width:12px;height:12px;border-radius:50%;background:#38BDF8"></span><span style="width:12px;height:12px;border-radius:50%;background:#FBBF24"></span></div>
        </div>`;
      }} else if (r === 'bento') {{
        wire = `<div style="display:grid;grid-template-columns:1.1fr 1fr;gap:6px;flex:1">
          <div style="background:${{s.surface}};border:1px solid ${{s.border}};border-radius:10px;padding:7px;font-family:var(--mono);font-size:0.64rem">16:55:08<div class="s-bar sm" style="background:${{s.accent}};margin-top:6px"></div></div>
          <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:3px;background:${{s.surface}};border:1px solid ${{s.border}};border-radius:10px;padding:6px"><span style="background:${{s.accent}};border-radius:2px"></span><span style="background:${{s.accent}};opacity:0.4;border-radius:2px"></span><span style="background:${{s.accent}};opacity:0.8;border-radius:2px"></span><span style="background:${{s.accent}};border-radius:2px"></span></div>
        </div>`;
      }} else if (r === 'darkbento') {{
        wire = `<div style="display:grid;grid-template-columns:1fr 1fr;gap:6px;flex:1">
          <div style="background:${{s.surface}};border:1px solid ${{s.border}};border-radius:10px;padding:6px;font-family:var(--mono);font-size:0.58rem">PING<div style="color:${{s.accent}};font-weight:700;font-size:0.78rem">18 ms</div></div>
          <div style="background:${{s.surface}};border:1px solid ${{s.border}};border-radius:10px;padding:6px;font-family:var(--mono);font-size:0.58rem">UPTIME<div style="font-weight:700;font-size:0.76rem">99.98%</div></div>
        </div>`;
      }} else if (r === 'garden') {{
        wire = `<div style="border:1.5px dashed ${{s.accent}};border-radius:10px;padding:7px;flex:1;display:flex;flex-direction:column;justify-content:space-between;font-family:Georgia,serif;font-size:0.6rem">
          <div>🌱 [[AI Agent]] · [[产品]]</div>
          <div style="color:${{s.accent}};font-family:var(--mono);font-size:0.55rem">CLICK TAG TO FILTER</div>
        </div>`;
      }} else if (r === 'studio') {{
        wire = `<div style="background:#FFFFFF;border:1px solid ${{s.border}};border-top:4px solid ${{s.accent}};border-radius:8px;padding:7px;flex:1;display:flex;flex-direction:column;justify-content:space-between">
          <div style="font-family:Georgia,serif;font-style:italic;font-size:0.72rem">Paper Swatch Studio</div>
          <div style="display:flex;gap:5px"><span style="width:14px;height:10px;border:1px solid #999;background:#FCF8F2"></span><span style="width:14px;height:10px;border:1px solid #999;background:#F5EDE0"></span><span style="width:14px;height:10px;border:1px solid #999;background:#EFE4D4"></span></div>
        </div>`;
      }} else if (r === 'retroos') {{
        wire = `<div style="border:2px solid ${{s.ink}};background:${{s.surface}};box-shadow:3px 3px 0 ${{s.ink}};padding:6px;flex:1;display:flex;flex-direction:column;gap:4px">
          <div style="font-family:var(--mono);font-size:0.56rem;border-bottom:1.5px solid ${{s.ink}};padding-bottom:2px">● ● ● PORTFOLIO.APP</div>
          <div style="font-family:var(--mono);font-size:0.58rem">📁 Work &nbsp; 🤖 llms &nbsp; 🗑️</div>
        </div>`;
      }} else if (r === 'terminal') {{
        wire = `<div style="border:1px dashed ${{s.accent}};background:#050806;padding:8px;font-family:var(--mono);font-size:0.62rem;color:${{s.accent}};flex:1">
          $ help<br/>&gt; about | projects | llms _
        </div>`;
      }} else if (r === 'poster') {{
        wire = `<div style="background:${{s.accent}};color:#fff;padding:8px;font-weight:900;font-size:0.96rem;line-height:1;flex:1;display:flex;flex-direction:column;justify-content:space-between">
          <span style="font-family:var(--mono);font-size:0.54rem">EDITION 01/03</span><span>MANIFEST 17</span>
        </div>`;
      }} else if (r === 'popcolor') {{
        wire = `<div style="background:#FFFFFF;border:2px solid #141414;box-shadow:4px 4px 0 #D9381E;border-radius:8px;padding:7px;flex:1;display:flex;flex-direction:column;justify-content:space-between">
          <div><span style="background:#FFE500;border:1.5px solid #141414;font-size:0.56rem;font-weight:800;padding:1px 6px">POP #18</span></div>
          <div style="font-family:var(--mono);font-size:0.56rem">🎨 3 套撞色 · 🔥 +1</div>
        </div>`;
      }} else if (r === 'hardware') {{
        wire = `<div style="border:1.5px solid ${{s.ink}};background:${{s.surface}};padding:7px;flex:1;display:flex;flex-direction:column;justify-content:space-between">
          <div style="display:flex;align-items:center;gap:6px"><span style="width:9px;height:9px;border-radius:50%;background:${{s.accent}};display:inline-block"></span><span style="font-family:var(--mono);font-size:0.58rem">POWER: ON · GAIN 03</span></div>
          <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:4px"><div style="height:14px;border:1px solid ${{s.ink}};background:${{s.bg}}"></div><div style="height:14px;border:1px solid ${{s.ink}};background:${{s.bg}}"></div><div style="height:14px;border:1px solid ${{s.ink}};background:${{s.bg}}"></div></div>
        </div>`;
      }} else {{
        wire = `<div style="border-left:3px solid ${{s.accent}};padding-left:8px;flex:1;display:flex;flex-direction:column;justify-content:center;gap:5px">
          <div style="height:7px;width:92%;background:${{s.accent}};border-radius:999px"></div>
          <div style="height:7px;width:74%;background:${{s.ink}};opacity:0.45;border-radius:999px"></div>
          <div style="font-family:var(--mono);font-size:0.54rem;color:${{s.muted}}">KPI 交付 / AGENT 切换</div>
        </div>`;
      }}
      return `<a class="s-thumb-link" data-demo-style="${{s.id}}" href="${{buildDemoUrl(s.id)}}" aria-label="点进试穿 #${{s.id}} ${{esc(s.name)}}">
        <div class="s-thumb" style="background:${{s.bg}};color:${{s.ink}}">
          <div class="s-thumb-top"><span>#${{s.id}} ${{s.en}}</span><span>${{s.renderer}}</span></div>
          <div class="s-thumb-wire">${{wire}}</div>
          <span class="s-thumb-cta">点进交互试穿 ↗</span>
        </div>
      </a>`;
    }}

    function renderStyleCard(s, isFlagship) {{
      const feat = `<span class="s-feat">${{INTERACTIVE_META[s.id] || ('#' + s.id)}}</span>`;
      return `<article class="s-card ${{isFlagship ? 'flagship' : ''}}">
        ${{thumbHtml(s)}}
        <div class="s-body">
          <div class="s-title-row">
            <span class="s-name">#${{s.id}} ${{esc(s.name)}}</span>
          </div>
          <div style="margin-bottom:2px">${{feat}}</div>
          <p class="s-summary">${{esc(s.summary)}}</p>
          <div class="s-actions">
            <a class="s-btn primary" data-demo-style="${{s.id}}" href="${{buildDemoUrl(s.id)}}">真站试穿 ↗</a>
            <button type="button" class="s-btn" data-detail="${{s.id}}">参考站 / 导出</button>
            <button type="button" class="s-btn prompt" data-copy-prompt="${{s.id}}">📋 复制 AI 建站指令</button>
          </div>
        </div>
      </article>`;
    }}

    function renderFlagships() {{
      const list = FLAGSHIP_IDS.map(id => STYLES.find(s => s.id === id)).filter(Boolean);
      document.getElementById('flagshipGrid').innerHTML = list.map(s => renderStyleCard(s, true)).join('');
    }}

    function renderGallery() {{
      const list = currentTone === 'all' ? STYLES : STYLES.filter(s => s.tone === currentTone);
      document.getElementById('galleryGrid').innerHTML = list.map(s => renderStyleCard(s, false)).join('');
    }}

    function renderWizard() {{
      const q = QUESTIONS[step];
      document.getElementById('wizFill').style.width = ((step + 1) / QUESTIONS.length * 100) + '%';
      document.getElementById('wizNum').textContent = '0' + (step + 1) + ' / 0' + QUESTIONS.length;
      document.getElementById('wizQ').textContent = q.q;
      document.getElementById('wizSub').textContent = q.sub;
      document.getElementById('prevStepBtn').disabled = step === 0;
      document.getElementById('wizOpts').innerHTML = q.opts.map(o => `
        <button type="button" class="wiz-opt" data-v="${{o.v}}">
          <span class="wiz-opt-title">${{esc(o.t)}}</span>
          <span class="wiz-opt-desc">${{esc(o.d)}}</span>
        </button>
      `).join('');
    }}

    function showMatches() {{
      const scored = STYLES.map(s => {{
        let score = 0;
        if (s.tone === answers.tone) score += 5;
        if (s.layout === answers.layout) score += 4;
        if (s.mood === answers.mood) score += 3;
        if (Array.isArray(s.audience) && s.audience.includes(answers.audience)) score += 3;
        return {{ s, score }};
      }}).sort((a, b) => b.score - a.score).slice(0, 6);
      document.getElementById('wizCard').classList.add('hidden');
      document.getElementById('matchSection').classList.remove('hidden');
      document.getElementById('matchGrid').innerHTML = scored.map(x => renderStyleCard(x.s, FLAGSHIP_IDS.includes(x.s.id))).join('');
    }}

    function switchMode(mode) {{
      const isExplore = mode === 'explore';
      document.getElementById('tabExplore').classList.toggle('active', isExplore);
      document.getElementById('tabWizard').classList.toggle('active', !isExplore);
      document.getElementById('exploreSection').classList.toggle('hidden', !isExplore);
      document.getElementById('wizardSection').classList.toggle('hidden', isExplore);
    }}

    function openDetail(id) {{
      activeStyle = STYLES.find(s => s.id === id);
      if (!activeStyle) return;
      document.getElementById('mTitle').textContent = '#' + activeStyle.id + ' ' + activeStyle.name;
      document.getElementById('mSub').textContent = activeStyle.en + ' · 骨架：' + activeStyle.renderer;
      document.getElementById('mSummary').textContent = activeStyle.summary + '（反 AI 味红线：' + activeStyle.anti + '）';
      document.getElementById('mRefs').innerHTML = (activeStyle.sites || []).map(site => `
        <a class="ref-item" href="${{esc(site.url)}}" target="_blank" rel="noopener noreferrer">
          <div><strong>${{esc(site.name)}}</strong><span>${{esc(site.note)}}</span></div>
          <span>↗</span>
        </a>
      `).join('');
      document.getElementById('detailModal').classList.remove('hidden');
    }}

    document.getElementById('tabExplore').addEventListener('click', () => switchMode('explore'));
    document.getElementById('tabWizard').addEventListener('click', () => switchMode('wizard'));
    document.getElementById('backExploreBtn').addEventListener('click', () => switchMode('explore'));

    document.getElementById('wizOpts').addEventListener('click', (e) => {{
      const btn = e.target.closest('.wiz-opt');
      if (!btn) return;
      answers[QUESTIONS[step].key] = btn.dataset.v;
      if (step < QUESTIONS.length - 1) {{ step++; renderWizard(); }} else {{ showMatches(); }}
    }});
    document.getElementById('prevStepBtn').addEventListener('click', () => {{ if (step > 0) {{ step--; renderWizard(); }} }});
    document.getElementById('restartWizBtn').addEventListener('click', () => {{
      step = 0;
      document.getElementById('matchSection').classList.add('hidden');
      document.getElementById('wizCard').classList.remove('hidden');
      renderWizard();
    }});

    document.getElementById('filterRow').addEventListener('click', (e) => {{
      const chip = e.target.closest('.filter-chip');
      if (!chip) return;
      currentTone = chip.dataset.tone;
      document.querySelectorAll('.filter-chip').forEach(c => c.classList.toggle('active', c === chip));
      renderGallery();
    }});

    document.body.addEventListener('click', (e) => {{
      const detailBtn = e.target.closest('[data-detail]');
      if (detailBtn) {{ openDetail(detailBtn.dataset.detail); return; }}
      const copyBtn = e.target.closest('[data-copy-prompt]');
      if (copyBtn) {{
        const s = STYLES.find(x => x.id === copyBtn.dataset.copyPrompt);
        if (s) copyText(buildAiPrompt(s), copyBtn, '已复制！贴给 Antigravity / Cursor ✓');
      }}
    }});

    document.getElementById('modalCopyPromptBtn').addEventListener('click', (e) => {{
      if (activeStyle) copyText(buildAiPrompt(activeStyle), e.currentTarget, '已复制！直接贴给 Antigravity / Cursor ✓');
    }});
    document.getElementById('mClose').addEventListener('click', () => document.getElementById('detailModal').classList.add('hidden'));
    document.getElementById('detailModal').addEventListener('click', (e) => {{ if (e.target.id === 'detailModal') document.getElementById('detailModal').classList.add('hidden'); }});

    document.getElementById('downloadHtmlBtn').addEventListener('click', () => {{
      if (!activeStyle) return;
      const brand = getUserBrand();
      const tagline = getUserBio();
      const siteData = {{
        theme: {{ styleId: activeStyle.id }},
        brand, eyebrow: 'PERSONAL PORTFOLIO', heroTitle: tagline,
        heroLead: '2–3 句话写清你的背景、代表作方向，以及你希望通过这个网站连接什么样的人。',
        statusPills: ['坐标城市', '核心方向', '持续构建中'],
        projects: [{{ id: 'proj-1', index: 'PROJECT 01', title: '把这里替换成你的第一个代表项目', desc: '用一句大白话说明它解决什么真实痛点、做了什么关键取舍。', metric: '可验证结果（例如：周活 1,200 / 耗时降至 15 秒）', tags: ['核心方向 1', '核心方向 2'], image: '', imageAlt: '项目预览', links: [{{ label: '在线体验 ↗', href: '#contact' }}], caseStudy: [{{ step: '01 · 背景缺口', text: '现有方案哪里不好用？' }}, {{ step: '02 · 核心取舍', text: '你做了哪 2 个最关键的取舍？' }}] }}],
        essays: [{{ title: '你的第一篇复盘或开源小工具', meta: '文章 / 工具', date: '2026-12', summary: '一句话概括它解决什么具体问题。', href: '#contact' }}],
        contact: {{ heading: '欢迎直接联系我', note: '点击一键复制邮箱。', email: 'hello@your-domain.com', links: [{{ label: 'GitHub ↗', href: 'https://github.com/' }}] }}
      }};
      const safeJson = JSON.stringify(siteData, null, 2).replace(/<\\/script>/gi, '<\\\\/script>');
      const standalone = '<!DOCTYPE html>\\n<html lang="zh-CN">\\n<head>\\n<meta charset="UTF-8">\\n<meta name="viewport" content="width=device-width,initial-scale=1.0">\\n<title>' + esc(brand) + ' · 个人主页</title>\\n<style>' + STARTER_CSS_BUNDLE + '</style>\\n</head>\\n<body data-style="' + activeStyle.id + '" data-renderer="' + activeStyle.renderer + '">\\n' + STARTER_BODY_BUNDLE + '\\n<script>window.SITE_DATA = ' + safeJson + ';<' + '/script>\\n<script>' + STARTER_JS_BUNDLE + '<' + '/script>\\n</body>\\n</html>';
      const blob = new Blob([standalone], {{ type: 'text/html;charset=utf-8' }});
      const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = 'index.html'; a.click(); URL.revokeObjectURL(a.href);
    }});

    document.getElementById('downloadConfigBtn').addEventListener('click', () => {{
      if (!activeStyle) return;
      const cfg = {{
        siteUrl: 'https://example.com',
        theme: {{ styleId: activeStyle.id }},
        brand: getUserBrand(), eyebrow: 'PERSONAL PORTFOLIO', heroTitle: getUserBio(),
        heroLead: '2–3 句话写清你的背景、代表作方向。',
        statusPills: ['坐标城市', '核心方向', '持续构建中'],
        projects: [{{ id: 'project-1', index: 'PROJECT 01', title: '你的第一个代表项目', desc: '一句话说明它解决什么真实痛点。', metric: '可验证结果', tags: ['标签 1', '标签 2'], image: '', imageAlt: '项目预览', links: [{{ label: '在线体验 ↗', href: 'https://example.com' }}], caseStudy: [{{ step: '01 · 背景缺口', text: '现有方案哪里不好用？' }}] }}],
        essays: [{{ title: '你的第一篇复盘', meta: '文章', date: '2026-12', summary: '一句话概括。', href: '#contact' }}],
        contact: {{ heading: '欢迎直接联系我', note: '点击一键复制邮箱。', email: 'you@example.com', links: [{{ label: 'GitHub ↗', href: 'https://github.com/' }}] }}
      }};
      const blob = new Blob([JSON.stringify(cfg, null, 2)], {{ type: 'application/json;charset=utf-8' }});
      const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = 'site.config.json'; a.click(); URL.revokeObjectURL(a.href);
    }});

    renderFlagships();
    renderGallery();
    renderWizard();
  </script>
</body>
</html>
"""


def main():
    out = build_html()
    (ROOT / "index.html").write_text(out, encoding="utf-8")
    (ROOT / "assets" / "style-picker.html").write_text(out, encoding="utf-8")
    print(f"Generated v6.1 index.html & assets/style-picker.html ({len(out)} bytes)")


if __name__ == "__main__":
    main()
