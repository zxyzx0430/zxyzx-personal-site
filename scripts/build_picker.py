#!/usr/bin/env python3
"""Deterministically builds the interactive Style Picker (index.html & assets/style-picker.html)
from references/styles-20.json and assets/starter/* so the picker and starter never drift."""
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
  <title>个人网站风格选款器 · 20 套独立骨架 × 100 个实测代表网站</title>
  <style>
    :root {{
      --bg: #F5F5F3;
      --card: #FFFFFF;
      --ink: #18191C;
      --muted: #5F636B;
      --border: rgba(24, 25, 28, 0.11);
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
      padding-bottom: 64px;
    }}
    a {{ color: inherit; text-decoration: none; }}
    button, input, select {{ font-family: inherit; }}

    /* Topbar */
    .topbar {{
      position: sticky; top: 0; z-index: 30;
      background: #F5F5F3;
      border-bottom: 1px solid var(--border);
    }}
    .topbar-inner {{
      width: min(1200px, calc(100% - 28px));
      margin-inline: auto;
      padding: 12px 0;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      flex-wrap: wrap;
    }}
    .brand-group {{
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }}
    .brand-title {{
      font-weight: 800;
      font-size: 1rem;
      letter-spacing: -0.02em;
    }}
    .brand-badge {{
      font-family: var(--mono);
      font-size: 0.72rem;
      padding: 3px 8px;
      border-radius: 999px;
      background: rgba(24, 25, 28, 0.06);
      color: var(--muted);
    }}
    .mode-tabs {{
      display: inline-flex;
      background: rgba(24, 25, 28, 0.06);
      padding: 3px;
      border-radius: 999px;
      gap: 4px;
    }}
    .mode-tab {{
      border: 0;
      background: transparent;
      color: var(--muted);
      font-size: 0.82rem;
      font-weight: 600;
      padding: 8px 14px;
      border-radius: 999px;
      cursor: pointer;
      min-height: 36px;
      white-space: nowrap;
    }}
    .mode-tab.active {{
      background: #FFFFFF;
      color: var(--ink);
      box-shadow: 0 1px 4px rgba(0, 0, 0, 0.08);
    }}

    /* Demo Banner (Mobile Horizontal Scroll, Never Overflows Page) */
    .demo-banner {{
      background: #141517;
      color: #F5F5F7;
      border-bottom: 1px solid rgba(255, 255, 255, 0.08);
    }}
    .demo-banner-inner {{
      width: min(1200px, calc(100% - 28px));
      margin-inline: auto;
      padding: 10px 0;
      display: flex;
      align-items: center;
      gap: 8px;
      overflow-x: auto;
      scrollbar-width: none;
    }}
    .demo-banner-inner::-webkit-scrollbar {{ display: none; }}
    .demo-label {{
      font-size: 0.76rem;
      color: #A1A1AA;
      white-space: nowrap;
      flex-shrink: 0;
    }}
    .demo-pill {{
      font-size: 0.76rem;
      font-weight: 600;
      padding: 6px 12px;
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.1);
      color: #FFFFFF;
      white-space: nowrap;
      flex-shrink: 0;
      border: 1px solid rgba(255, 255, 255, 0.12);
    }}
    .demo-pill:hover {{ background: rgba(255, 255, 255, 0.18); }}
    .demo-pill.gh {{ margin-left: auto; background: transparent; color: #93C5FD; border-color: rgba(147, 197, 253, 0.3); }}

    /* Main Container */
    .main {{
      width: min(1200px, calc(100% - 28px));
      margin: 24px auto 0;
    }}
    .hidden {{ display: none !important; }}

    /* Wizard Card */
    .wiz-card {{
      max-width: 720px;
      margin: 8px auto 0;
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 18px;
      padding: clamp(20px, 4vw, 34px);
      box-shadow: 0 10px 30px rgba(24, 25, 28, 0.05);
    }}
    .wiz-progress-row {{
      display: flex;
      align-items: center;
      gap: 12px;
      margin-bottom: 22px;
    }}
    .wiz-bar {{
      flex: 1;
      height: 5px;
      border-radius: 999px;
      background: rgba(24, 25, 28, 0.08);
      overflow: hidden;
    }}
    .wiz-bar-fill {{
      height: 100%;
      background: var(--ink);
      border-radius: 999px;
      transition: width 0.25s ease;
    }}
    .wiz-step-num {{
      font-family: var(--mono);
      font-size: 0.78rem;
      color: var(--muted);
      font-weight: 700;
    }}
    .wiz-q {{
      font-size: clamp(1.2rem, 3.2vw, 1.55rem);
      font-weight: 800;
      letter-spacing: -0.02em;
      line-height: 1.3;
    }}
    .wiz-sub {{
      margin-top: 6px;
      font-size: 0.9rem;
      color: var(--muted);
    }}
    .wiz-opts {{
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 10px;
      margin-top: 20px;
    }}
    .wiz-opt {{
      text-align: left;
      background: #FAFAF8;
      border: 1.5px solid var(--border);
      border-radius: 14px;
      padding: 14px 16px;
      min-height: 58px;
      cursor: pointer;
      transition: border-color 0.16s ease, background-color 0.16s ease, transform 0.14s ease;
      display: flex;
      flex-direction: column;
      gap: 4px;
    }}
    .wiz-opt:hover {{ border-color: var(--ink); background: #FFFFFF; transform: translateY(-1px); }}
    .wiz-opt.selected {{ border-color: var(--accent); background: rgba(59, 82, 229, 0.06); }}
    .wiz-opt-title {{ font-weight: 700; font-size: 0.94rem; color: var(--ink); }}
    .wiz-opt-desc {{ font-size: 0.8rem; color: var(--muted); line-height: 1.45; }}

    .wiz-foot {{
      margin-top: 22px;
      padding-top: 16px;
      border-top: 1px solid var(--border);
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      flex-wrap: wrap;
    }}
    .btn-ghost {{
      border: 1px solid var(--border);
      background: transparent;
      color: var(--ink);
      padding: 8px 14px;
      min-height: 40px;
      border-radius: 999px;
      font-size: 0.84rem;
      font-weight: 600;
      cursor: pointer;
    }}
    .btn-ghost:disabled {{ opacity: 0.38; cursor: not-allowed; }}
    .link-skip {{
      border: 0;
      background: transparent;
      color: var(--muted);
      font-size: 0.84rem;
      text-decoration: underline;
      cursor: pointer;
      min-height: 40px;
    }}

    /* Match Results Banner */
    .match-head {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      flex-wrap: wrap;
      margin-bottom: 16px;
    }}
    .match-head h2 {{ font-size: 1.25rem; letter-spacing: -0.02em; }}

    /* Filter Bar */
    .filter-row {{
      display: flex;
      gap: 8px;
      overflow-x: auto;
      padding-bottom: 8px;
      margin-bottom: 16px;
      scrollbar-width: none;
    }}
    .filter-row::-webkit-scrollbar {{ display: none; }}
    .filter-chip {{
      border: 1px solid var(--border);
      background: #FFFFFF;
      color: var(--muted);
      padding: 7px 14px;
      border-radius: 999px;
      font-size: 0.82rem;
      font-weight: 600;
      cursor: pointer;
      white-space: nowrap;
      min-height: 38px;
    }}
    .filter-chip.active {{ background: var(--ink); color: #FFFFFF; border-color: var(--ink); }}

    /* 20-Style Grid */
    .style-grid {{
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 16px;
    }}
    .s-card {{
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 16px;
      overflow: hidden;
      display: flex;
      flex-direction: column;
      transition: transform 0.18s ease, box-shadow 0.18s ease;
    }}
    .s-card:hover {{ transform: translateY(-2px); box-shadow: 0 12px 28px rgba(24, 25, 28, 0.08); }}

    /* Mini Structural Thumbnail (True Visual Fingerprint of Each Skeleton) */
    .s-thumb {{
      height: 152px;
      padding: 14px;
      position: relative;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      border-bottom: 1px solid var(--border);
      overflow: hidden;
    }}
    .s-thumb-top {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-family: var(--mono);
      font-size: 0.68rem;
      font-weight: 700;
      opacity: 0.85;
    }}
    .s-thumb-wire {{
      display: grid;
      gap: 6px;
      margin-top: 8px;
      flex: 1;
    }}
    .s-bar {{ height: 8px; border-radius: 2px; opacity: 0.85; }}
    .s-bar.sm {{ height: 5px; opacity: 0.45; width: 68%; }}
    .s-box {{ border-radius: 4px; padding: 6px; font-family: var(--mono); font-size: 0.62rem; }}

    .s-body {{
      padding: 16px;
      display: flex;
      flex-direction: column;
      gap: 8px;
      flex: 1;
    }}
    .s-title-row {{
      display: flex;
      align-items: baseline;
      justify-content: space-between;
      gap: 8px;
    }}
    .s-name {{ font-weight: 800; font-size: 1rem; }}
    .s-id {{ font-family: var(--mono); font-size: 0.74rem; color: var(--muted); }}
    .s-summary {{ font-size: 0.84rem; color: var(--muted); line-height: 1.55; }}
    .s-reasons {{ display: flex; flex-wrap: wrap; gap: 6px; }}
    .s-reason {{
      font-size: 0.72rem;
      padding: 2px 8px;
      border-radius: 999px;
      background: rgba(59, 82, 229, 0.08);
      color: var(--accent);
      font-weight: 600;
    }}
    .s-actions {{
      margin-top: auto;
      padding-top: 10px;
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px;
    }}
    .s-btn {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      min-height: 40px;
      padding: 0 10px;
      border-radius: 10px;
      font-size: 0.8rem;
      font-weight: 700;
      cursor: pointer;
      border: 1px solid var(--border);
      background: #FAFAF8;
      color: var(--ink);
      text-align: center;
    }}
    .s-btn.primary {{ background: var(--ink); color: #FFFFFF; border-color: var(--ink); }}

    /* Modal for Detail & Export */
    .modal-bg {{
      position: fixed;
      inset: 0;
      background: rgba(15, 16, 20, 0.56);
      z-index: 80;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 14px;
    }}
    .modal {{
      width: min(720px, 100%);
      max-height: 90dvh;
      overflow-y: auto;
      background: #FFFFFF;
      border-radius: 18px;
      padding: 22px;
      display: flex;
      flex-direction: column;
      gap: 16px;
    }}
    .modal-head {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      border-bottom: 1px solid var(--border);
      padding-bottom: 12px;
    }}
    .modal-close {{
      min-width: 40px;
      min-height: 40px;
      border-radius: 999px;
      border: 1px solid var(--border);
      background: #F5F5F3;
      cursor: pointer;
      font-weight: 700;
    }}
    .ref-list {{
      display: grid;
      gap: 8px;
    }}
    .ref-item {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
      padding: 10px 12px;
      border: 1px solid var(--border);
      border-radius: 10px;
      font-size: 0.84rem;
    }}
    .ref-item strong {{ display: block; }}
    .ref-item span {{ font-size: 0.78rem; color: var(--muted); }}
    .export-row {{
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 10px;
    }}
    .field {{
      display: flex;
      flex-direction: column;
      gap: 4px;
      font-size: 0.8rem;
      color: var(--muted);
    }}
    .field input {{
      min-height: 40px;
      padding: 0 12px;
      border-radius: 10px;
      border: 1px solid var(--border);
      font-size: 0.88rem;
      color: var(--ink);
    }}

    @media (max-width: 960px) {{
      .style-grid {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
    }}
    @media (max-width: 640px) {{
      .topbar-inner {{ flex-direction: column; align-items: stretch; gap: 10px; }}
      .mode-tabs {{ width: 100%; display: grid; grid-template-columns: 1fr 1fr; }}
      .wiz-opts {{ grid-template-columns: 1fr; }}
      .style-grid {{ grid-template-columns: 1fr; }}
      .export-row {{ grid-template-columns: 1fr; }}
    }}
  </style>
</head>
<body>
  <header class="topbar">
    <div class="topbar-inner">
      <div class="brand-group">
        <span class="brand-title">个人网站风格选款器</span>
        <span class="brand-badge">20 套独立骨架 × 100 个实测站</span>
      </div>
      <div class="mode-tabs" role="tablist">
        <button type="button" class="mode-tab active" id="tabWizard">① 4 题向导定制</button>
        <button type="button" class="mode-tab" id="tabGallery">② 浏览全部 20 套</button>
      </div>
    </div>
  </header>

  <div class="demo-banner">
    <div class="demo-banner-inner">
      <span class="demo-label">在线真站试穿：</span>
      <a class="demo-pill" href="./examples/ai-pm/">AI 产品经理 (#01) ↗</a>
      <a class="demo-pill" href="./examples/indie-dev/">独立开发者 (#19) ↗</a>
      <a class="demo-pill" href="./examples/designer/">品牌设计师 (#05) ↗</a>
      <a class="demo-pill gh" href="https://github.com/zxyzx0430/zxyzx-personal-site" target="_blank" rel="noopener noreferrer">GitHub 开源仓 ↗</a>
    </div>
  </div>

  <main class="main">
    <!-- Wizard View -->
    <section id="wizardSection">
      <div class="wiz-card" id="wizCard">
        <div class="wiz-progress-row">
          <div class="wiz-bar"><div class="wiz-bar-fill" id="wizFill" style="width:25%"></div></div>
          <span class="wiz-step-num" id="wizNum">01 / 04</span>
        </div>
        <h1 class="wiz-q" id="wizQ"></h1>
        <p class="wiz-sub" id="wizSub"></p>
        <div class="wiz-opts" id="wizOpts"></div>
        <div class="wiz-foot">
          <button type="button" class="btn-ghost" id="prevStepBtn">← 上一步</button>
          <button type="button" class="link-skip" id="skipBtn">跳过问卷，直接浏览全部 20 套 →</button>
        </div>
      </div>

      <div id="matchSection" class="hidden" style="margin-top:24px">
        <div class="match-head">
          <h2>为你匹配的前 6 套高审美骨架</h2>
          <div style="display:flex;gap:8px;flex-wrap:wrap">
            <button type="button" class="btn-ghost" id="restartWizBtn">重答 4 题</button>
            <button type="button" class="btn-ghost" id="showAllFromMatchBtn">查看全部 20 套</button>
          </div>
        </div>
        <div class="style-grid" id="matchGrid"></div>
      </div>
    </section>

    <!-- Gallery View -->
    <section id="gallerySection" class="hidden">
      <div class="filter-row" id="filterRow">
        <button type="button" class="filter-chip active" data-tone="all">全部 20 套</button>
        <button type="button" class="filter-chip" data-tone="light">浅色清爽</button>
        <button type="button" class="filter-chip" data-tone="dark">深色极客</button>
        <button type="button" class="filter-chip" data-tone="tactile">复古 / 工业质感</button>
        <button type="button" class="filter-chip" data-tone="bold">撞色 / 先锋海报</button>
      </div>
      <div class="style-grid" id="galleryGrid"></div>
    </section>
  </main>

  <!-- Detail & Export Modal -->
  <div class="modal-bg hidden" id="detailModal">
    <div class="modal" role="dialog" aria-modal="true">
      <div class="modal-head">
        <div>
          <strong id="mTitle" style="font-size:1.1rem"></strong>
          <div id="mSub" style="font-size:0.8rem;color:var(--muted)"></div>
        </div>
        <button type="button" class="modal-close" id="mClose">✕</button>
      </div>
      <p id="mSummary" style="font-size:0.9rem;color:var(--muted)"></p>
      <div class="export-row">
        <label class="field">你的名字 / 品牌<input id="cName" type="text" value="你的名字" /></label>
        <label class="field">一句话定位<input id="cTagline" type="text" value="用一句大白话讲清你是谁、做过什么代表作" /></label>
      </div>
      <div class="export-row">
        <button type="button" class="s-btn primary" id="downloadHtmlBtn">下载单文件 index.html</button>
        <button type="button" class="s-btn" id="downloadConfigBtn">下载 site.config.json</button>
      </div>
      <div>
        <div style="font-weight:700;font-size:0.86rem;margin-bottom:8px">5 个真实高审美参考网站</div>
        <div class="ref-list" id="mRefs"></div>
      </div>
    </div>
  </div>

  <script>
    const STYLES = {styles_js};
    const STARTER_CSS_BUNDLE = {css_js};
    const STARTER_JS_BUNDLE = {js_js};
    const STARTER_BODY_BUNDLE = {body_js};

    const QUESTIONS = [
      {{
        key: 'audience',
        q: '你的个人网站主要想给谁看？',
        sub: '决定首页信息密度、导航结构和第一屏表达方式。',
        opts: [
          {{ v: 'pm', t: '产品 / 业务 / 合作方', d: '重点展示项目复盘、思考框架与清晰联系方式' }},
          {{ v: 'dev', t: '开发者 / 技术团队', d: '突出工程架构、开源项目、终端或精密参数质感' }},
          {{ v: 'designer', t: '设计 / 品牌 / 创意客户', d: '大留白画册、瑞士网格或强视觉海报表现力' }},
          {{ v: 'writer', t: '独立作者 / 研究者', d: '安静长阅读、数字花园笔记或学术档案排印' }}
        ]
      }},
      {{
        key: 'tone',
        q: '你偏好哪种底色与质感？',
        sub: '所有配色均已锁定 WCAG 对比度，零紫蓝渐变。',
        opts: [
          {{ v: 'light', t: '浅色纸面 / 建筑灰', d: '克制耐看，最适合简历与专业合作' }},
          {{ v: 'dark', t: '深色暗黑 / 极客夜色', d: '专注感强，突出代码、硬件或影像作品' }},
          {{ v: 'tactile', t: '复古桌面 / 博朗硬件', d: '实体触感、硬阴影窗口或工业铭牌刻度' }},
          {{ v: 'bold', t: '先锋海报 / 大胆撞色', d: '超高辨识度，三秒让人记住你' }}
        ]
      }},
      {{
        key: 'layout',
        q: '你更喜欢哪种页面物理骨架？',
        sub: '不是换颜色，是整个首屏与内容区的排布逻辑。',
        opts: [
          {{ v: 'editorial', t: '杂志编辑 / 经典双栏', d: '清晰阅读节奏，图文并重' }},
          {{ v: 'bento', t: 'Bento 便当盒 / 模块拼图', d: '一屏多信息块，手机端也是拼图感' }},
          {{ v: 'sidebar', t: '固定侧栏 / 网格索引', d: '像专业软件或设计年鉴，检索极快' }},
          {{ v: 'minimal', t: '极致单栏 / 命令行 / 窗口', d: '去冗余装饰，靠排印或交互隐喻立住' }}
        ]
      }},
      {{
        key: 'mood',
        q: '希望访客打开 5 秒后的第一感受？',
        sub: '帮你做最后一步精排排序。',
        opts: [
          {{ v: 'restrained', t: '克制、专业、靠谱', d: 'Apple / Linear / 建筑画册气质' }},
          {{ v: 'geek', t: '硬核、精密、极客', d: '终端、博朗工业、开源工程师气质' }},
          {{ v: 'warm', t: '温柔、松弛、有温度', d: '数字花园、纸书出版、独立书房' }},
          {{ v: 'expressive', t: '先锋、锐利、有记忆点', d: '瑞士红黑、巨字海报、新粗野撞色' }}
        ]
      }}
    ];

    let step = 0;
    const answers = {{}};
    let currentTone = 'all';
    let activeStyle = null;

    function esc(str) {{
      return String(str || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
    }}

    function thumbHtml(s) {{
      const r = s.renderer;
      let wire = '';
      if (r === 'retroos') {{
        wire = `<div style="border:2px solid ${{s.ink}};background:${{s.surface}};box-shadow:3px 3px 0 ${{s.ink}};padding:6px;flex:1;display:flex;flex-direction:column;gap:4px">
          <div style="font-family:var(--mono);font-size:0.6rem;border-bottom:1.5px solid ${{s.ink}};padding-bottom:2px">● ● ● PORTFOLIO.APP</div>
          <div class="s-bar" style="background:${{s.ink}};width:65%"></div>
          <div class="s-bar sm" style="background:${{s.muted}}"></div>
        </div>`;
      }} else if (r === 'terminal') {{
        wire = `<div style="border:1px dashed ${{s.accent}};padding:8px;font-family:var(--mono);font-size:0.66rem;color:${{s.accent}};flex:1">
          $ whoami<br/>&gt; portfolio_v5 _<br/><span style="opacity:0.65">drwxr-xr-x ./projects</span>
        </div>`;
      }} else if (r === 'bento' || r === 'darkbento') {{
        wire = `<div style="display:grid;grid-template-columns:1.2fr 1fr;gap:6px;flex:1">
          <div style="background:${{s.surface}};border:1px solid ${{s.border}};border-radius:10px;padding:8px"><div class="s-bar" style="background:${{s.ink}};width:75%"></div></div>
          <div style="display:grid;gap:6px">
            <div style="background:${{s.accent}};border-radius:10px;opacity:0.9"></div>
            <div style="background:${{s.surface}};border:1px solid ${{s.border}};border-radius:10px"></div>
          </div>
        </div>`;
      }} else if (r === 'swiss') {{
        wire = `<div style="display:grid;grid-template-columns:1fr 1fr;border:1.5px solid ${{s.ink}};flex:1">
          <div style="border-right:1.5px solid ${{s.ink}};padding:6px"><span style="background:${{s.accent}};color:#fff;font-size:0.58rem;padding:1px 4px;font-family:var(--mono)">01</span></div>
          <div style="padding:6px"><div class="s-bar" style="background:${{s.ink}};width:80%"></div></div>
        </div>`;
      }} else if (r === 'hardware') {{
        wire = `<div style="border:1.5px solid ${{s.ink}};background:${{s.surface}};padding:8px;flex:1;display:flex;flex-direction:column;justify-content:space-between">
          <div style="display:flex;align-items:center;gap:6px"><span style="width:9px;height:9px;border-radius:50%;background:${{s.accent}};display:inline-block"></span><span style="font-family:var(--mono);font-size:0.62rem">UNIT // BRAUN</span></div>
          <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:4px"><div style="height:16px;border:1px solid ${{s.ink}};background:${{s.bg}}"></div><div style="height:16px;border:1px solid ${{s.ink}};background:${{s.bg}}"></div><div style="height:16px;border:1px solid ${{s.ink}};background:${{s.bg}}"></div></div>
        </div>`;
      }} else if (r === 'poster') {{
        wire = `<div style="background:${{s.accent}};color:#fff;padding:8px;font-weight:900;font-size:1.1rem;line-height:1;letter-spacing:-0.04em;flex:1;display:flex;align-items:flex-end">MANIFEST 17</div>`;
      }} else if (r === 'popcolor') {{
        wire = `<div style="background:#FFFFFF;border:2px solid #141414;box-shadow:4px 4px 0 #D9381E;border-radius:8px;padding:8px;flex:1">
          <span style="background:#FFE500;border:1.5px solid #141414;font-size:0.6rem;font-weight:800;padding:1px 6px">POP #18</span>
          <div class="s-bar" style="background:#141414;width:72%;margin-top:8px"></div>
        </div>`;
      }} else if (r === 'sidebar' || r === 'darksplit') {{
        wire = `<div style="display:grid;grid-template-columns:46px 1fr;gap:8px;flex:1">
          <div style="border-right:1px solid ${{s.border}};display:flex;flex-direction:column;gap:5px;padding-right:6px"><div class="s-bar" style="background:${{s.accent}};width:100%"></div><div class="s-bar sm" style="background:${{s.muted}};width:80%"></div></div>
          <div style="border-left:3px solid ${{s.accent}};padding-left:8px;display:flex;flex-direction:column;gap:5px"><div class="s-bar" style="background:${{s.ink}};width:75%"></div><div class="s-bar sm" style="background:${{s.muted}}"></div></div>
        </div>`;
      }} else {{
        wire = `<div style="display:flex;flex-direction:column;gap:6px;flex:1;justify-content:center">
          <div class="s-bar" style="background:${{s.ink}};width:72%;height:10px"></div>
          <div class="s-bar sm" style="background:${{s.muted}};width:90%"></div>
          <div style="display:flex;gap:6px;margin-top:4px"><span style="width:36px;height:12px;border-radius:${{s.btnRadius}};background:${{s.accent}}"></span><span style="width:36px;height:12px;border-radius:${{s.btnRadius}};border:1px solid ${{s.border}}"></span></div>
        </div>`;
      }}
      return `<div class="s-thumb" style="background:${{s.bg}};color:${{s.ink}}">
        <div class="s-thumb-top"><span>#${{s.id}} ${{s.en}}</span><span>${{s.renderer}}</span></div>
        <div class="s-thumb-wire">${{wire}}</div>
      </div>`;
    }}

    function renderStyleCard(s, reasons) {{
      const reasonTags = (reasons || []).map(r => `<span class="s-reason">${{esc(r)}}</span>`).join('');
      return `<article class="s-card">
        ${{thumbHtml(s)}}
        <div class="s-body">
          <div class="s-title-row">
            <span class="s-name">${{esc(s.name)}}</span>
            <span class="s-id">#${{s.id}}</span>
          </div>
          <p class="s-summary">${{esc(s.summary)}}</p>
          ${{reasonTags ? `<div class="s-reasons">${{reasonTags}}</div>` : ''}}
          <div class="s-actions">
            <a class="s-btn primary" href="./examples/ai-pm/?style=${{s.id}}">真站试穿 ↗</a>
            <button type="button" class="s-btn" data-detail="${{s.id}}">参考站 / 导出</button>
          </div>
        </div>
      </article>`;
    }}

    function renderWizard() {{
      const q = QUESTIONS[step];
      document.getElementById('wizFill').style.width = ((step + 1) / QUESTIONS.length * 100) + '%';
      document.getElementById('wizNum').textContent = '0' + (step + 1) + ' / 0' + QUESTIONS.length;
      document.getElementById('wizQ').textContent = q.q;
      document.getElementById('wizSub').textContent = q.sub;
      document.getElementById('prevStepBtn').disabled = step === 0;
      document.getElementById('wizOpts').innerHTML = q.opts.map(o => `
        <button type="button" class="wiz-opt ${{answers[q.key] === o.v ? 'selected' : ''}}" data-v="${{o.v}}">
          <span class="wiz-opt-title">${{esc(o.t)}}</span>
          <span class="wiz-opt-desc">${{esc(o.d)}}</span>
        </button>
      `).join('');
    }}

    function showMatches() {{
      const scored = STYLES.map(s => {{
        let score = 0;
        const reasons = [];
        if (s.tone === answers.tone) {{ score += 5; reasons.push('匹配底色'); }}
        if (s.layout === answers.layout) {{ score += 4; reasons.push('匹配骨架'); }}
        if (s.mood === answers.mood) {{ score += 3; reasons.push('匹配气质'); }}
        if (Array.isArray(s.audience) && s.audience.includes(answers.audience)) {{ score += 3; reasons.push('适配受众'); }}
        return {{ s, score, reasons }};
      }}).sort((a, b) => b.score - a.score).slice(0, 6);

      document.getElementById('wizCard').classList.add('hidden');
      document.getElementById('matchSection').classList.remove('hidden');
      document.getElementById('matchGrid').innerHTML = scored.map(x => renderStyleCard(x.s, x.reasons)).join('');
    }}

    function renderGallery() {{
      const list = currentTone === 'all' ? STYLES : STYLES.filter(s => s.tone === currentTone);
      document.getElementById('galleryGrid').innerHTML = list.map(s => renderStyleCard(s, [])).join('');
    }}

    function switchMode(mode) {{
      const isWiz = mode === 'wizard';
      document.getElementById('tabWizard').classList.toggle('active', isWiz);
      document.getElementById('tabGallery').classList.toggle('active', !isWiz);
      document.getElementById('wizardSection').classList.toggle('hidden', !isWiz);
      document.getElementById('gallerySection').classList.toggle('hidden', isWiz);
      if (!isWiz) renderGallery();
    }}

    function openDetail(id) {{
      activeStyle = STYLES.find(s => s.id === id);
      if (!activeStyle) return;
      document.getElementById('mTitle').textContent = '#' + activeStyle.id + ' ' + activeStyle.name;
      document.getElementById('mSub').textContent = activeStyle.en + ' · 物理骨架：' + activeStyle.renderer;
      document.getElementById('mSummary').textContent = activeStyle.summary + '（反 AI 味红线：' + activeStyle.anti + '）';
      document.getElementById('mRefs').innerHTML = (activeStyle.sites || []).map(site => `
        <a class="ref-item" href="${{esc(site.url)}}" target="_blank" rel="noopener noreferrer">
          <div><strong>${{esc(site.name)}}</strong><span>${{esc(site.note)}}</span></div>
          <span>↗</span>
        </a>
      `).join('');
      document.getElementById('detailModal').classList.remove('hidden');
    }}

    document.getElementById('wizOpts').addEventListener('click', (e) => {{
      const btn = e.target.closest('.wiz-opt');
      if (!btn) return;
      answers[QUESTIONS[step].key] = btn.dataset.v;
      if (step < QUESTIONS.length - 1) {{
        step++;
        renderWizard();
      }} else {{
        showMatches();
      }}
    }});

    document.getElementById('prevStepBtn').addEventListener('click', () => {{
      if (step > 0) {{ step--; renderWizard(); }}
    }});

    document.getElementById('skipBtn').addEventListener('click', () => switchMode('gallery'));
    document.getElementById('tabWizard').addEventListener('click', () => switchMode('wizard'));
    document.getElementById('tabGallery').addEventListener('click', () => switchMode('gallery'));
    document.getElementById('showAllFromMatchBtn').addEventListener('click', () => switchMode('gallery'));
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
      const btn = e.target.closest('[data-detail]');
      if (btn) openDetail(btn.dataset.detail);
    }});

    document.getElementById('mClose').addEventListener('click', () => {{
      document.getElementById('detailModal').classList.add('hidden');
    }});
    document.getElementById('detailModal').addEventListener('click', (e) => {{
      if (e.target.id === 'detailModal') document.getElementById('detailModal').classList.add('hidden');
    }});

    document.getElementById('downloadHtmlBtn').addEventListener('click', () => {{
      if (!activeStyle) return;
      const brand = document.getElementById('cName').value.trim() || '你的名字';
      const tagline = document.getElementById('cTagline').value.trim() || '用一句大白话讲清你是谁、做过什么代表作';
      const siteData = {{
        theme: {{ styleId: activeStyle.id }},
        brand, eyebrow: 'PERSONAL PORTFOLIO', heroTitle: tagline,
        heroLead: '2–3 句话写清你的背景、代表作方向，以及你希望通过这个网站连接什么样的人。',
        statusPills: ['坐标城市', '核心方向', '当前正在推进的项目'],
        projects: [{{ id: 'proj-1', index: 'PROJECT 01', title: '把这里替换成你的第一个代表项目', desc: '用一句大白话说明它解决什么真实痛点、做了什么关键取舍。', metric: '可验证结果（例如：周活 1,200 / 耗时从 20 分钟降至 15 秒）', tags: ['核心方向 1', '核心方向 2'], image: '', imageAlt: '项目截图', links: [{{ label: '在线体验 ↗', href: '#contact' }}], caseStudy: [{{ step: '01 · 背景缺口', text: '现有方案哪里不好用？' }}, {{ step: '02 · 核心取舍', text: '你做了哪 2 个最关键的取舍？' }}] }}],
        essays: [{{ title: '你的第一篇复盘或开源小工具', meta: '文章 / 工具', date: '2026-12', summary: '一句话概括它能帮读者解决什么具体问题。', href: '#contact' }}],
        contact: {{ heading: '欢迎直接联系我', note: '把下面邮箱替换成你的真实邮箱，访客点击即可一键复制。', email: 'hello@your-domain.com', links: [{{ label: 'GitHub ↗', href: 'https://github.com/' }}] }}
      }};
      const safeJson = JSON.stringify(siteData, null, 2).replace(/<\\/script>/gi, '<\\\\/script>');
      const standalone = '<!DOCTYPE html>\\n<html lang="zh-CN">\\n<head>\\n<meta charset="UTF-8">\\n<meta name="viewport" content="width=device-width,initial-scale=1.0">\\n<title>' + esc(brand) + ' · 个人主页</title>\\n<style>' + STARTER_CSS_BUNDLE + '</style>\\n</head>\\n<body data-style="' + activeStyle.id + '" data-renderer="' + activeStyle.renderer + '">\\n' + STARTER_BODY_BUNDLE + '\\n<script>window.SITE_DATA = ' + safeJson + ';<' + '/script>\\n<script>' + STARTER_JS_BUNDLE + '<' + '/script>\\n</body>\\n</html>';
      const blob = new Blob([standalone], {{ type: 'text/html;charset=utf-8' }});
      const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = 'index.html'; a.click(); URL.revokeObjectURL(a.href);
    }});

    document.getElementById('downloadConfigBtn').addEventListener('click', () => {{
      if (!activeStyle) return;
      const brand = document.getElementById('cName').value.trim() || '你的名字';
      const tagline = document.getElementById('cTagline').value.trim() || '用一句大白话讲清你是谁、做过什么代表作';
      const cfg = {{
        siteUrl: 'https://example.com',
        theme: {{ styleId: activeStyle.id }},
        brand, eyebrow: 'PERSONAL PORTFOLIO', heroTitle: tagline,
        heroLead: '2–3 句话写清你的背景、代表作方向，以及你希望通过这个网站连接什么样的人。',
        statusPills: ['坐标城市', '核心方向', '当前正在推进的事'],
        projects: [{{ id: 'project-1', index: 'PROJECT 01', title: '你的第一个代表项目', desc: '一句话说明它解决什么真实痛点、核心取舍和可验证的结果。', metric: '可验证结果', tags: ['标签 1', '标签 2'], image: '', imageAlt: '项目截图', links: [{{ label: '在线体验 ↗', href: 'https://example.com' }}], caseStudy: [{{ step: '01 · 背景缺口', text: '现有方案哪里不好用？' }}] }}],
        essays: [{{ title: '你的第一篇复盘或开源工具', meta: '文章', date: '2026-12', summary: '一句话概括它解决什么问题。', href: '#contact' }}],
        contact: {{ heading: '欢迎直接联系我', note: '点击一键复制邮箱。', email: 'you@example.com', links: [{{ label: 'GitHub ↗', href: 'https://github.com/' }}] }}
      }};
      const blob = new Blob([JSON.stringify(cfg, null, 2)], {{ type: 'application/json;charset=utf-8' }});
      const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = 'site.config.json'; a.click(); URL.revokeObjectURL(a.href);
    }});

    renderWizard();
  </script>
</body>
</html>
"""


def main():
    out = build_html()
    (ROOT / "index.html").write_text(out, encoding="utf-8")
    (ROOT / "assets" / "style-picker.html").write_text(out, encoding="utf-8")
    print(f"Generated index.html & assets/style-picker.html ({len(out)} bytes)")


if __name__ == "__main__":
    main()
