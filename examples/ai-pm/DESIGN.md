# DESIGN.md — 林知微 · 示例人物

> 本文件由 `scripts/build_site.py` 根据 `site.config.json` 自动锁定。后续每次让 AI 修改页面前，必须先读取本文件并严格遵守所有变量与禁用红线。

## 1. 选定视觉骨架
- **风格编号与名称**：`01` · 编辑出版 × 科技产品（Editorial Tech）
- **物理布局模式 (`data-renderer`)**：`editorial`
- **色彩基调**：`light` · 气质：`restrained`
- **一句话定义**：建筑灰与暖白纸面配深炭黑，用杂志级留白和产品演示呈现专业信任感，产品经理与独立作者最稳的方案。

## 2. 锁定视觉令牌（CSS Tokens）
- 背景色 (`--bg`)：`#F6F6F4`
- 卡片/容器面 (`--surface`)：`#FFFFFF`
- 主文字色 (`--ink`)：`#1C1D20`
- 次级文字色 (`--muted`)：`#5C5F66`
- 唯一强调色 (`--accent`)：`#455CE9`（全屏面积占比不超过 5%）
- 细分割线 (`--border`)：`rgba(28,29,32,0.12)`
- 容器圆角 (`--radius`)：`12px`
- 按钮圆角 (`--btn-radius`)：`999px`
- 主字体风格：`sans`

## 3. 布局与间距规则
顶部极简导航（左品牌右 3-4 锚点）；首屏左文右图/视频双栏（最大宽度 1160px）；代表作采用 1+2 杂志卡片并附核心指标；底部统一联系方式与社交胶囊。

- 正文行距锁定 `1.75–1.9`，单行阅读宽度不超过 `68ch`。
- 桌面端验收宽度：`1440px`；手机端验收宽度：`390px`（0 横向溢出，所有按钮触控热区 `>= 44px`）。
- 禁止对 `body` 使用 `overflow-x: hidden`（统一使用 `overflow-x: clip` 保留 `position: sticky`）。

## 4. Deslop 反 AI 味红线（严禁触碰）
- **风格专属禁令**：禁止紫蓝发光渐变、禁止卡片里再套卡片、禁止居中堆砌 3 个空洞图标列
- **全站通用禁令**：
  - 严禁紫蓝渐变背景、霓虹发光按钮与无意义 `backdrop-filter` 毛玻璃。
  - 严禁「卡片套卡片」或把首屏主标题塞进装饰盒子。
  - 严禁“赋能、重塑、一站式、全方位解决方案”等空洞 AI 套话。

## 5. 绑定参考网站（同风格验货基准）
- [zxyzx.me](https://zxyzx.me) — 建筑灰首屏 + 暖白正文 + 弧形 SVG 菜单与 60fps 产品演示
- [Dennis Snellenberg](https://dennissnellenberg.com) — 建筑感人像首屏 + 磁性圆按钮 + 丝滑弧幕切页
- [Rauno Freiberg](https://rauno.me) — 极简黑白灰 + 弹簧物理微交互，每个组件像展品
- [Emil Kowalski](https://emilkowal.ski) — 柔和灰白纸面 + 极致克制的动效与组件拆解
- [Lee Robinson](https://leerob.com) — 干净留白 + 清晰文字层级 + 极速加载的科技从业者主页
