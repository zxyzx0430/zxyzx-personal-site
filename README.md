# 新手 AI 建站 Skill（30 秒上手卡）

这是一套专门帮新手用 AI 做出「去 AI 味」个人网站的实战包，内置 **20 套独立视觉骨架 × 每套 5 个实测代表网站（共 100 站）+ 离线交互选款器 + 5 板块资料清单 + DESIGN.md 宪章 + 零构建起手代码 + 自动双端验收脚本 + llms.txt 模板**。

## 路线 A：纯小白 30 秒直接开跑（零代码基础）

1. 双击打开文件夹里的 **`assets/style-picker.html`**（无需联网安装，任何浏览器直接开）。
2. 回答 4 个大白话问题，筛出最适合你的 4 套风格；点卡片上的 **5 个真实代表网站** 肉眼验货，也可以勾选 2–3 套并排对比。
3. 挑中 1 套后点 **「全屏定制」**，可以切换 **桌面端 / 手机端 390px** 实时看效果，填上你的名字和一句话定位。
4. 点蓝色主按钮 **「一键复制给 AI 的建站超级启动指令」**，直接粘贴进 Antigravity / Cursor / Claude / Gemini / ChatGPT 回车开跑（也可以顺手点「下载单文件网页」直接双击预览）。

## 路线 B：导入 AI 编程工具长期复用（Antigravity / Cursor / Claude Code / Codex / Gemini CLI）

- **Antigravity / Claude Code / Codex / Gemini CLI**：把整个 `editorial-portfolio-builder` 文件夹放进工具的 `skills/` 目录（或项目 `.claude/skills/` / `.agents/skills/` 目录）。
- **Cursor / Windsurf**：把整个文件夹放进项目目录，对话时 `@SKILL.md` 即可。

导入后直接发送这句启动口令：

> 「用 `editorial-portfolio-builder` 带我从零做个人网站：先按 Step 1 发我 5 板块清单让我填空，到了 Step 2 先问我 4 个问题再从 20 套风格（100 站）里精准推荐并写好 `DESIGN.md`，最后帮我生成 `/llms.txt`。」

## 包含文件一览

- `assets/style-picker.html`：**离线交互选款器**（分步 4 题向导 + 20 套独立骨架真预览 + 100 个可点击代表站 + 并排对比 + 桌面/手机双端实时样板 + 一键导出超级启动指令 / `DESIGN.md` / 单文件 `index.html`）
- `SKILL.md`：完整三步建站工作流、Deslop 反 AI 味红线与 OJO / `ui-ux-pro-max` / `frontend-design` / Taste Skill 协作编排
- `references/styles-20.json`：20 套独立视觉骨架的结构化配色、排版、布局与禁忌数据（每套内置 5 个代表站）
- `references/inspiration-100.md`：与选款器一一对应的 20 套风格 × 5 站 = 100 个实测可访问个人网站拆解库
- `references/5-section-checklist.md`：大白话 5 板块个人资料填空清单
- `references/design-md-template.md`：项目级 `DESIGN.md` 设计宪章模板
- `references/llms-txt-template.md`：根目录 `/llms.txt` 给大模型读取的纯文本说明书模板
- `assets/starter/`：零构建原生 HTML/CSS/JS 起手骨架（双击 `index.html` 即可预览）
- `scripts/audit.py`：可选 Playwright 桌面（1440px）+ 手机（390px）自动截图与布局体检脚本
