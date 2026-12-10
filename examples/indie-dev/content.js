// Auto-compiled from site.config.json by scripts/build_site.py
window.SITE_DATA = {
  "siteUrl": "https://zxyzx0430.github.io/zxyzx-personal-site/examples/indie-dev/",
  "theme": {
    "styleId": "19",
    "accentOverride": "",
    "radiusOverride": ""
  },
  "brand": "陈默 · 示例人物",
  "eyebrow": "SAMPLE PERSONA · HARDWARE-MINDED INDIE DEV",
  "heroTitle": "做本地优先、零订阅、打开即用的桌面与命令行小工具",
  "heroLead": "这是一个用于演示「#19 博朗工业风」物理骨架的虚构示例站。偏爱 Dieter Rams 的克制仪表感：哑光铝灰、1px 接缝、信号橙指示灯，每一像素都有功能含义。",
  "statusPills": [
    "示例站点 · 风格 #19",
    "Rust / Go / SQLite",
    "本地优先工具作者"
  ],
  "projects": [
    {
      "id": "snapclip",
      "index": "UNIT 01",
      "title": "SnapClip 本地剪贴板历史器",
      "desc": "内存占用 14 MB，纯本地 SQLite 存储，支持正则搜索与 100ms 键盘呼出，不连任何云端。",
      "metric": "GitHub 3,400 Stars · 冷启动 68ms · 零云端依赖",
      "tags": [
        "Rust",
        "SQLite",
        "macOS / Windows"
      ],
      "image": "",
      "imageAlt": "SnapClip 工具界面示例",
      "links": [
        {
          "label": "切换终端风 #16 ↗",
          "href": "?style=16"
        },
        {
          "label": "切换复古 OS #15 ↗",
          "href": "?style=15"
        }
      ],
      "caseStudy": [
        {
          "step": "01 · 背景缺口",
          "text": "市面主流剪贴板工具动辄占用 300MB 内存，且强制账号同步，存在密码泄露隐患。"
        },
        {
          "step": "02 · 核心痛点",
          "text": "开发者高频复制命令与代码片段，需要毫秒级模糊检索与敏感字段自动忽略。"
        },
        {
          "step": "03 · 关键取舍",
          "text": "砍掉云同步和富文本预览，专注纯文本与截图索引，安装包压到 4.2MB。"
        },
        {
          "step": "04 · 真实结果",
          "text": "发布首周登上 Hacker News 首页，累计收到 42 个社区 PR。"
        }
      ]
    },
    {
      "id": "csv-meter",
      "index": "UNIT 02",
      "title": "MeterCSV 百万行终端查表器",
      "desc": "在终端里 0.3 秒打开 500MB CSV，支持列分布直方图与 SQL 过滤，不用再等 Excel 卡死。",
      "metric": "500MB 文件 0.3s 索引 · 单二进制 6.1MB",
      "tags": [
        "CLI",
        "零依赖",
        "数据处理"
      ],
      "image": "",
      "imageAlt": "MeterCSV 终端界面示例",
      "links": [
        {
          "label": "切换 Bento 网格 #11 ↗",
          "href": "?style=11"
        },
        {
          "label": "返回选风格器 ↗",
          "href": "../../"
        }
      ],
      "caseStudy": [
        {
          "step": "01 · 背景缺口",
          "text": "排查日志导出的大表格时，Excel 直接假死，写 Python 脚本又太慢。"
        },
        {
          "step": "02 · 核心痛点",
          "text": "只需要快速看前 50 行、按某列分组计数并导出子集。"
        },
        {
          "step": "03 · 关键取舍",
          "text": "采用内存映射加流式采样，不做编辑写回功能，把只读排查做到极致。"
        },
        {
          "step": "04 · 真实结果",
          "text": "成为 12 支数据工程团队的默认排查小工具。"
        }
      ]
    }
  ],
  "essays": [
    {
      "title": "为什么我把个人站做成一台博朗收音机面板？",
      "meta": "设计笔记",
      "date": "2026-11",
      "summary": "克制的灰阶、明确的状态灯与 1px 网格线，天然适合展示硬核工具与工程作品。",
      "href": "#projects"
    },
    {
      "title": "零构建纯 HTML+CSS+JS 做个人站的 4 个长期收益",
      "meta": "工程实践",
      "date": "2026-09",
      "summary": "5 年后无需升级 200 个 npm 依赖，双击 index.html 依然秒开。",
      "href": "../../"
    }
  ],
  "contact": {
    "heading": "试着切一下不同物理骨架",
    "note": "在网址后拼 ?style=01 ~ ?style=20 即可实时切换全站结构与配色；下方邮箱为示例占位。",
    "email": "sample-dev@example.com",
    "links": [
      {
        "label": "返回 20 风格挑选器 ↗",
        "href": "../../"
      },
      {
        "label": "GitHub 仓库 ↗",
        "href": "https://github.com/zxyzx0430/zxyzx-personal-site"
      }
    ]
  }
};
