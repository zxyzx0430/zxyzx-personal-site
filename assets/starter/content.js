// 所有个人资料集中在这一份文件里，支持修改 theme.styleId ("01"-"20") 一键热切换 20 套物理布局骨架
window.SITE_DATA = {
  theme: {
    styleId: '01',
    accentOverride: '',
    radiusOverride: ''
  },
  brand: '你的名字',
  eyebrow: 'PERSONAL PORTFOLIO',
  heroTitle: '用一句大白话讲清你是谁、能解决什么真实问题',
  heroLead: '2–3 句话写清你的真实背景、代表作方向，以及你希望通过这个网站连接什么样的人。',
  statusPills: ['坐标城市', '核心方向 / 角色', '当前正在推进的事'],

  projects: [
    {
      id: 'project-1',
      index: 'PROJECT 01',
      title: '你的第一个代表项目',
      desc: '一句话说明它解决什么真实痛点、核心特点和目前取得的真实成果。',
      metric: '示例结果：把原本 6 步操作压缩到 1 步',
      tags: ['核心标签 1', '核心标签 2', '核心标签 3'],
      image: '',
      imageAlt: '项目 1 真实界面截图',
      links: [
        { label: '在线体验 ↗', href: 'https://example.com' },
        { label: 'GitHub ↗', href: 'https://github.com/yourname' }
      ],
      caseStudy: [
        { step: '01 · 背景缺口', text: '现有方案哪里让你觉得不好用？' },
        { step: '02 · 核心痛点', text: '用户真正在哪个环节卡住了？' },
        { step: '03 · 关键取舍', text: '你做了哪 2–3 个最关键的设计或技术取舍？' },
        { step: '04 · 真实结果', text: '上线后的真实使用情况、用户反馈或量化收益。' }
      ]
    }
  ],

  essays: [
    {
      title: '你的第一篇复盘或分享标题',
      meta: '文章 / 工具',
      date: '2026-12',
      summary: '一句话概括这篇文章或小工具能帮读者解决什么问题。',
      href: '#contact'
    }
  ],

  contact: {
    heading: '欢迎直接联系我',
    note: '如果你对我的项目、产品复盘或合作机会感兴趣，点下面按钮一键复制邮箱或直达主页。',
    email: 'you@example.com',
    links: [
      { label: 'GitHub ↗', href: 'https://github.com/yourname' }
    ]
  }
};
