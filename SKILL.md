---
name: editorial-portfolio-builder
description: 新手零基础用 AI 搭建「去 AI 味」个人作品集网站（Personal Portfolio）的完整实战 Skill（v5 闭环版）。内置 20 套真正独立的物理布局骨架（先问 4 题向导定制，每套配 5 个实测代表网站 = 100 站灵感库）、单一数据源编译器（site.config.json -> 网页 + DESIGN.md + llms.txt + llms-full.txt + OG 社交卡片 + sitemap）、去套话文案采访官、截图 WebP 精修器、URL 风格逆向器与 0–100 反 AI 味双端自动验收引擎。适用于新手建站、用 Antigravity/Cursor/Claude/Gemini 搭个人网站、找个人主页参考风格、去掉网站 AI 模板感、逆向复刻高审美网站或生成 llms.txt。
---

# 个人作品集建站全闭环指南（v5）

你正在协助用户搭建一个**高辨识度、无 AI 模板味、零构建依赖、手机桌面双端完美**的个人作品集网站。
禁止直接丢出千篇一律的紫蓝渐变、毛玻璃卡片堆砌和空洞营销口号；严格按以下 **4 步闭环流水线**执行。

---

## 铁律（开始前必须遵守）

1. **先问风格偏好，再做视觉决策**：禁止上来就默认给一套风格。先用 4 题直觉向导（或让用户打开 `assets/style-picker.html` / 在线版）锁定 1 套风格 ID（`01`–`20`），或者当用户提供心仪网站 URL 时，用 `scripts/extract_design.py` 逆向生成 `DESIGN.md`。
2. **绝不编造用户真实信息**：所有姓名、项目、量化指标、邮箱与链接必须来自用户回答或已读取的个人文件；未提供的部分用清晰占位标签标出并追问，绝不胡编数字或假经历。
3. **去 AI 套话采访**：套用 `references/anti-bs-copywriting.md` 的黑名单，拒绝「全栈赋能」「打造无缝卓越体验」「前沿科技驱动」等废话；用 3 个反问逼出**真实痛点、关键取舍和可验证结果**。
4. **单一数据源驱动**：将用户的全部结构化信息写入 `site.config.json`（参考 `references/site.config.example.json`），再用 `scripts/build_site.py` 一次性编译全站产物，避免 `index.html`、`content.js`、`DESIGN.md`、`llms.txt` 互相脱节。
5. **验收不达标不交付**：交付前必须运行 `scripts/deslop_audit.py <out_dir>`（或在装有 Playwright 时开启真机双端检测），**评分低于 90 分或存在 `fixes` 项时必须自动修复并重跑，直到 `passed: true` 且评分 >= 90**。

---

## Step 1：定 5 板块内容 + 去套话采访

先读 `references/5-section-checklist.md` 和 `references/anti-bs-copywriting.md`，按 5 板块向用户收集真实材料（若用户已有简历/文档/GitHub 仓库，先自动提取再让用户确认，不要重复索要已知信息）：

1. **Hero 首屏**：名字 / 身份一句话大白话（你是谁、解决什么具体问题）+ 2–3 条当前状态标签。
2. **代表作（2–4 个）**：每个项目必须追问出 `痛点`、`关键取舍`、`可验证 metric` 与 `4 步 Case Study`。
3. **思考 / 工具 / 复盘（2–4 篇）**：文章、开源小工具或方法论清单。
4. **联系方式**：一键复制邮箱 + 真实外部主页链接（GitHub / X / 即刻 / LinkedIn 等）。
5. **站点元信息**：`siteUrl`（即将部署的域名或 GitHub Pages 地址）。

把收集齐的内容整理为 `site.config.json`。

---

## Step 2：锁定风格骨架（20 套选 1 或 URL 逆向）

### 路线 A：从 20 套独立物理骨架中选 1 套（推荐）
- 引导用户打开交互选款器 `assets/style-picker.html`（在线版：`https://zxyzx0430.github.io/zxyzx-personal-site/`），或直接在对话里问 4 道题：
  1. 你的核心角色与建站目的？（AI 产品经理 / 独立开发者 / 设计师 / 研究者 / 创作者）
  2. 你偏好的明暗与色彩气质？（纸感浅色 / 暗黑精密 / 工业复古 / 大胆高饱和）
  3. 你喜欢的页面秩序感？（经典单栏编辑 / 固定侧栏 / 瑞士严格网格 / Bento 模块格 / 终端或复古系统）
  4. 你偏好的信息密度？（极简留白 / 平衡适中 / 高密度索引）
- 从 `references/styles-20.json` 中精选 **3 套**最匹配的风格，附上每套的 **5 个实测代表网站** 供用户肉眼挑定 1 套，写入 `site.config.json` 的 `theme.styleId`（`01`–`20`）。
- 如用户想看实际效果，告诉他们任意编译出的站点都在 URL 后加 `?style=01` 到 `?style=20` 支持实时热切换 20 套物理骨架。

### 路线 B：用户发来喜欢的外部网站 URL
运行逆向工具提取真实配色、字体与圆角，生成 `DESIGN.md` 草稿并与用户确认：
```bash
python3 scripts/extract_design.py <target_url> --out DESIGN.md
```

---

## Step 3：编译整站 + 精修图片 + 反 AI 味自动验收

### 3.1 一键确定性编译
```bash
python3 scripts/build_site.py site.config.json --out dist
```
一次输出完整上线包：
- `index.html`（含 JSON-LD `Person` 结构化数据、Open Graph / Twitter Card Meta、内联 SVG Favicon）
- `style.css`（20 套独立物理布局引擎 + 移动端 `>= 44px` 触控规范）
- `app.js` + `content.js`
- `DESIGN.md`（视觉宪章与禁忌红线）
- `llms.txt` + `llms-full.txt`（AI 搜索引擎与 Agent 可读的个人说明书）
- `robots.txt` + `sitemap.xml`
- `og-image.svg` + `og-image.png`（微信 / X / LinkedIn 转发预览卡片）

### 3.2 统一精修项目截图（如有真实截图）
```bash
python3 scripts/prep_media.py ./raw-shot.png --out dist/assets/project-1.webp --frame browser
```
自动压缩为 `< 200KB` WebP（限宽 1440px）并套上统一极简浏览器外框，避免截图尺寸不一、体积过大拖慢首屏。

### 3.3 跑反 AI 味验收与自愈循环
```bash
# 静态深度体检（零依赖，必跑）
python3 scripts/deslop_audit.py dist

# 如当前环境已装 Playwright，可起本地静态服务做 1440x900 + 390x844 双端真机验收
python3 scripts/deslop_audit.py http://127.0.0.1:8000 --dir dist
```
检查返回的 `score`、`grade`、`passed` 与 `fixes`：
- 若 `score < 90` 或 `fixes` 非空，逐项修复（清理 AI 套话、去除紫蓝渐变/过度毛玻璃、补齐缺失文件、压小超标图片、修复移动端溢出），重跑直到 **score >= 90 且 `passed: true`**。
- 若用户提出视觉微调要求，坚持**「一次只改一处」**原则，改完立刻说明改动点并再次验收，绝不顺手重写整套样式。

---

## Step 4：部署上线与持续维护

- **GitHub Pages（零成本自动部署）**：把 `dist/` 推到仓库并启用 `.github/workflows/deploy-pages.yml`（或 Settings -> Pages -> GitHub Actions），每次更新 `site.config.json` 重新编译推送即自动上线。
- **Vercel / Cloudflare Pages / Netlify**：直接拖入 `dist/` 文件夹即可零配置上线。
- **后续只改内容**：以后新增项目或文章时，只需编辑 `site.config.json` 并重新运行 `scripts/build_site.py`，`index.html`、`llms.txt`、`og-image.png` 与 `sitemap.xml` 会全量同步更新。
