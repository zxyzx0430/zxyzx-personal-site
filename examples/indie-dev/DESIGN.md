# DESIGN.md — 陈默 · 示例人物

> 本文件由 `scripts/build_site.py` 根据 `site.config.json` 自动锁定。后续每次让 AI 修改页面前，必须先读取本文件并严格遵守所有变量与禁用红线。

## 1. 选定视觉骨架
- **风格编号与名称**：`19` · 博朗工业与硬件面板（Dieter Rams Hardware）
- **物理布局模式 (`data-renderer`)**：`hardware`
- **色彩基调**：`tactile` · 气质：`restrained`
- **一句话定义**：哑光铝灰底 + 1px 接缝线 + 打孔网点与博朗信号橙指示灯，硬件级精密与克制，一眼甩开所有 AI 模板。

## 2. 锁定视觉令牌（CSS Tokens）
- 背景色 (`--bg`)：`#EAEBE6`
- 卡片/容器面 (`--surface`)：`#DCDDD6`
- 主文字色 (`--ink`)：`#1A1A1A`
- 次级文字色 (`--muted`)：`#5C5D57`
- 唯一强调色 (`--accent`)：`#D94400`（全屏面积占比不超过 5%）
- 细分割线 (`--border`)：`rgba(26,26,26,0.18)`
- 容器圆角 (`--radius`)：`4px`
- 按钮圆角 (`--btn-radius`)：`4px`
- 主字体风格：`mono`

## 3. 布局与间距规则
硬件控制面板式分区（顶部状态 LED 灯 + 01/02/03 编号模块 + 打孔网纹装饰角）；信号橙 #FF5500 严格控制在全屏占比 < 5%。

- 正文行距锁定 `1.75–1.9`，单行阅读宽度不超过 `68ch`。
- 桌面端验收宽度：`1440px`；手机端验收宽度：`390px`（0 横向溢出，所有按钮触控热区 `>= 44px`）。
- 禁止对 `body` 使用 `overflow-x: hidden`（统一使用 `overflow-x: clip` 保留 `position: sticky`）。

## 4. Deslop 反 AI 味红线（严禁触碰）
- **风格专属禁令**：禁止炫彩渐变、禁止毛玻璃悬浮阴影、禁止强调色大面积铺底
- **全站通用禁令**：
  - 严禁紫蓝渐变背景、霓虹发光按钮与无意义 `backdrop-filter` 毛玻璃。
  - 严禁「卡片套卡片」或把首屏主标题塞进装饰盒子。
  - 严禁“赋能、重塑、一站式、全方位解决方案”等空洞 AI 套话。

## 5. 绑定参考网站（同风格验货基准）
- [Teenage Engineering](https://teenage.engineering) — 工业灰白 + 精密实体按键般的排版与交互节奏巅峰
- [Playdate](https://play.date) — 标志性硬件工业美学与像素玩具细节，趣味感拉满
- [Work & Co](https://work.co) — 零废话、超快响应的极致工业级产品案例展示
- [Julian Lehr](https://julian.digital) — 精致拟物光影与充满巧思的小组件细节
- [Shu Ding](https://shud.in) — 表面极简克制，点进去全是高完成度微交互实验
