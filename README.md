# 个人作品集建站 Skill（zxyzx-personal-site · v5）

> **告别千篇一律的紫蓝渐变和空洞套话**：用一份 `site.config.json` + `DESIGN.md`，一键编译 **20 套真正独立的物理布局骨架**、**100 个实测高审美代表站灵感库**、`llms.txt` + `llms-full.txt`、社交分享 OG 卡片，并用 **0–100 反 AI 味自动验收引擎**把关上线。

[![在线选款器](https://img.shields.io/badge/在线交互选款器-打开即用-3B52E5?style=for-the-badge)](https://zxyzx0430.github.io/zxyzx-personal-site/)
[![20套独立骨架](https://img.shields.io/badge/独立物理骨架-20套_×_100代表站-111111?style=for-the-badge)](#3-个在线真站演示支持-style0120-热切换)
[![反AI味验收](https://img.shields.io/badge/De--Slop_验收-0--100_自动评分-16A34A?style=for-the-badge)](#v5-核心模块一览)

![没用 Skill vs 用完 Skill 对比](assets/before-after.png)

---

## 在线直接体验（无需安装任何环境）

1. **[打开 20 风格交互选款器（GitHub Pages 在线版）↗](https://zxyzx0430.github.io/zxyzx-personal-site/)**
   - 先答 4 道直觉题（场景 / 气质 / 质感 / 密度），从 20 套风格中精选 3 套匹配方案，或直接浏览全部 20 套 × 100 个实测可访问代表网站。
   - 支持 **实时改名 / 换强调色 / 调圆角 / 2-3 套并排对比**，一键复制「超级启动指令」或下载 `DESIGN.md` / `site.config.json` / 单文件网页。

### 3 个在线真站演示（支持 `?style=01~20` 热切换）

以下 3 个示例站均由本仓库 `scripts/build_site.py` 从单一 `site.config.json` 自动编译，且均通过 `scripts/deslop_audit.py` **100/100（S 级）** 验收。在任意网址末尾加上 `?style=01` 到 `?style=20` 即可实时热切换 20 种物理骨架：

| 示例角色（虚构示例） | 默认骨架 | 风格特点 | 在线访问 |
|---|---|---|---|
| **林知微 · AI 产品经理** | `#01 编辑科技风` | 纸感暖白底 + 1px 细线 + 清晰项目复盘 | [打开演示 ↗](https://zxyzx0430.github.io/zxyzx-personal-site/examples/ai-pm/) |
| **陈默 · 独立开发者** | `#19 博朗工业面板` | 哑光铝灰 + 信号橙指示灯 + 硬件接缝网格 | [打开演示 ↗](https://zxyzx0430.github.io/zxyzx-personal-site/examples/indie-dev/) |
| **周砚 · 品牌设计师** | `#05 瑞士国际网格` | 0px 锐利直角 + 高对比索引表 + 严格网格 | [打开演示 ↗](https://zxyzx0430.github.io/zxyzx-personal-site/examples/designer/) |

---

## v5 核心模块一览

| 模块 | 文件路径 | 解决什么痛点 |
|---|---|---|
| **20 套独立物理骨架** | `assets/starter/` | 不再只是换颜色！内置固定侧栏、暗色分栏、瑞士网格、Bento 非对称格、复古 OS 窗框、终端命令行、博朗面板等 20 种物理布局，支持 `?style=01~20` 实时切换 |
| **单一数据源编译器** | `scripts/build_site.py` | 修改 1 份 `site.config.json`，自动同步生成 `index.html`（含 JSON-LD + OG Meta + SVG Favicon）、`style.css`、`app.js`、`content.js`、`DESIGN.md`、`llms.txt`、`llms-full.txt`、`robots.txt`、`sitemap.xml` 与 `og-image.png/svg` |
| **反 AI 味验收引擎** | `scripts/deslop_audit.py` | 0–100 自动打分 + 可执行修复清单：拦截中英文 AI 套话、紫蓝渐变、毛玻璃滥用、`overflow-x: hidden` 掩盖溢出、超大图片（>300KB）；装了 Playwright 时自动双端（1440×900 & 390×844）检查 `>=44px` 触控区、横向溢出与 JS 报错 |
| **去套话文案采访官** | `references/anti-bs-copywriting.md` | 内置中英文 AI 废话黑名单与 3 步反问法，逼出真实取舍与量化结果 |
| **截图统一精修器** | `scripts/prep_media.py` | 自动把杂乱截图压成 `<200KB` WebP、限宽 1440px，并可选套浏览器极简相框（`--frame browser`） |
| **任意网站风格逆向器** | `scripts/extract_design.py` | 看到喜欢的真实网站，跑一行命令提取配色、字体与圆角，直接生成 `DESIGN.md` 草稿 |
| **自动化 CI 巡检** | `.github/workflows/` | 推送 `main` 自动部署 GitHub Pages；每周自动巡检 100 个代表网站存活状态 |

---

## 快速开始（双轨用法）

### 方式一：给 AI 编程助手 / Agent 安装为 Skill（推荐）

支持 Claude Code、Cursor、Antigravity、Gemini 等兼容 `SKILL.md` 规范的工具：

```bash
# 1. 克隆本仓库（或用你的 Skill 管理工具导入）
git clone https://github.com/zxyzx0430/zxyzx-personal-site.git

# 2. 在对话中直接说：
# 「用 editorial-portfolio-builder 帮我搭一个去 AI 味的个人作品集网站」
```

### 方式二：本地 60 秒命令行编译 + 验收

```bash
# 1. 复制配置模板并填入你的真实资料（或从在线选款器下载 site.config.json）
cp references/site.config.example.json my-site.config.json

# 2. 一键编译整站（网页 + DESIGN.md + llms.txt + OG 社交卡片 + sitemap）
python3 scripts/build_site.py my-site.config.json --out dist

# 3. 精修项目截图（可选：自动压到 WebP < 200KB 并加极简浏览器框）
python3 scripts/prep_media.py ./raw-shot.png --out dist/assets/project-1.webp --frame browser

# 4. 跑反 AI 味 & 上线验收（静态模式零依赖；安装 playwright 后支持真机双端渲染检查）
python3 scripts/deslop_audit.py dist
```

### 方式三：看到喜欢的外部网站，一键逆向生成 `DESIGN.md`

```bash
python3 scripts/extract_design.py https://linear.app --out DESIGN.md
```

---

## 目录结构

```text
zxyzx-personal-site/
├── SKILL.md                          # AI Agent 完整闭环执行指令（v5）
├── index.html                        # GitHub Pages 根入口（20 风格交互选款器）
├── assets/
│   ├── before-after.png              # 对比展示图
│   ├── style-picker.html             # 离线版 20 风格选款器（内置 100 站数据）
│   └── starter/                      # 零构建 20 骨架原生前端引擎
├── examples/                         # 3 个编译即用的在线演示站（100/100 验收通过）
│   ├── ai-pm/                        # #01 编辑科技风
│   ├── indie-dev/                    # #19 博朗工业面板
│   └── designer/                     # #05 瑞士国际网格
├── references/
│   ├── styles-20.json                # 20 套风格完整 Token 与 100 个实测代表站
│   ├── inspiration-100.md            # 100 站可读清单
│   ├── site.config.example.json      # 单一数据源配置模板
│   ├── anti-bs-copywriting.md        # 反 AI 味文案采访与禁用词表
│   ├── 5-section-checklist.md        # 5 板块内容清单
│   ├── design-md-template.md         # DESIGN.md 标准模板
│   └── llms-txt-template.md          # llms.txt 标准模板
├── scripts/
│   ├── build_site.py                 # site.config.json 确定性编译器
│   ├── deslop_audit.py               # 0-100 反 AI 味与双端验收器（audit.py 为兼容入口）
│   ├── prep_media.py                 # 截图 WebP 压缩与统一相框精修器
│   ├── extract_design.py             # URL 逆向生成 DESIGN.md 工具
│   └── check_links.py                # 100 站并发存活巡检脚本
└── .github/workflows/
    ├── deploy-pages.yml              # 自动部署 GitHub Pages
    └── check-links.yml               # 每周自动巡检代表站链接
```

---

## License

MIT
