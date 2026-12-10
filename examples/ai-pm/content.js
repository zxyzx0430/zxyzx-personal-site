// Auto-compiled from site.config.json by scripts/build_site.py
window.SITE_DATA = {
  "siteUrl": "https://zxyzx0430.github.io/zxyzx-personal-site/examples/ai-pm/",
  "theme": {
    "styleId": "01",
    "accentOverride": "",
    "radiusOverride": ""
  },
  "brand": "林知微 · 示例人物",
  "eyebrow": "SAMPLE PERSONA · AI PRODUCT MANAGER",
  "heroTitle": "把大模型从玩具做成每天能省 2 小时的工作流产品",
  "heroLead": "这是一个用于演示「#01 编辑科技风」物理骨架的虚构示例站。专注企业知识检索、Agent 评测体系与零学习成本的桌面效率工具，所有项目均附真实取舍与可复现指标。",
  "statusPills": [
    "示例站点 · 风格 #01",
    "坐标上海",
    "开放 AI PM 交流"
  ],
  "projects": [
    {
      "id": "eval-bench",
      "index": "PROJECT 01",
      "title": "PromptEval 评测工作台",
      "desc": "解决团队改完提示词只能靠体感盲测的痛点，用 120 条黄金样本在 45 秒内跑完回归对比。",
      "metric": "线上 Bad Case 率从 18.4% 降至 4.1% · 回归耗时 45 秒",
      "tags": [
        "RAG 评测",
        "黄金样本集",
        "CI 拦截"
      ],
      "image": "./assets/project-1.webp",
      "imageAlt": "PromptEval 评测对比看板示例",
      "links": [
        {
          "label": "切换到博朗风体验 ↗",
          "href": "?style=19"
        },
        {
          "label": "切换到瑞士网格 ↗",
          "href": "?style=05"
        }
      ],
      "caseStudy": [
        {
          "step": "01 · 背景缺口",
          "text": "此前每次调整检索分块或系统提示词，全靠 3 位同学肉眼抽查 10 条对话，上线后仍频繁漏检。"
        },
        {
          "step": "02 · 核心痛点",
          "text": "缺少可复用的失败样本库，无法区分模型波动还是检索召回下降。"
        },
        {
          "step": "03 · 关键取舍",
          "text": "放弃复杂的自训练裁判模型，优先拆出检索命中率与事实一致性两个独立指标，先跑通 120 条核心用例。"
        },
        {
          "step": "04 · 真实结果",
          "text": "上线 6 周拦截 11 次负面改动，周度迭代评审时间从 90 分钟压缩到 20 分钟。"
        }
      ]
    },
    {
      "id": "meeting-brief",
      "index": "PROJECT 02",
      "title": "三行会纪 · 会议行动项提取器",
      "desc": "不生成 3000 字没人看的会议全文，只输出「决议 / 负责人 / 截止时间」三栏清单。",
      "metric": "团队次日行动项认领率 86% · 平均阅读耗时 38 秒",
      "tags": [
        "工作流设计",
        "结构化输出",
        "低打扰"
      ],
      "image": "./assets/project-2.webp",
      "imageAlt": "三行会纪界面示例",
      "links": [
        {
          "label": "切换到暗色分栏 ↗",
          "href": "?style=07"
        },
        {
          "label": "返回选风格器 ↗",
          "href": "../../"
        }
      ],
      "caseStudy": [
        {
          "step": "01 · 背景缺口",
          "text": "传统录音转写工具产出冗长纪要，参会者几乎从不二次打开。"
        },
        {
          "step": "02 · 核心痛点",
          "text": "真正会遗漏的不是讨论过程，而是口头答应的交付时间与责任人。"
        },
        {
          "step": "03 · 关键取舍",
          "text": "强行限制单条输出不超过 28 字，去掉情绪分析与词云等装饰模块。"
        },
        {
          "step": "04 · 真实结果",
          "text": "40 人研发团队试用 1 个月后留存率 78%，跨组扯皮显著减少。"
        }
      ]
    }
  ],
  "essays": [
    {
      "title": "为什么 80% 的 AI 评测集最后都沦为摆设？",
      "meta": "产品复盘",
      "date": "2026-11",
      "summary": "拆解样本老化、指标失真和标注口径漂移 3 个常见坑，附一套 120 条最小可行模板。",
      "href": "#projects"
    },
    {
      "title": "给 AI 产品经理的 5 分钟网页去 AI 味清单",
      "meta": "方法论",
      "date": "2026-10",
      "summary": "不用背设计术语，靠删掉紫蓝渐变、砍掉空洞口号和固定间距就能把页面拉回耐看线。",
      "href": "../../"
    }
  ],
  "contact": {
    "heading": "想看这套站的另外 19 套布局？",
    "note": "在当前网址后面加上 ?style=01 到 ?style=20 即可实时热切换 20 种物理骨架；下方邮箱为示例占位。",
    "email": "sample-aipm@example.com",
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
  },
  "demoSwitcher": true
};
