(function () {
  const data = window.SITE_DATA;
  if (!data) return;

  // 内置 20 套独立风格令牌表，支持 content.js 的 theme.styleId 或 URL ?style=01..20 热切换
  const THEMES = {
    '01': { renderer: 'editorial', bg: '#F6F6F4', surface: '#FFFFFF', ink: '#1C1D20', muted: '#5C5F66', accent: '#455CE9', accentInk: '#FFFFFF', border: 'rgba(28,29,32,0.12)', radius: '12px', btnRadius: '999px', font: 'sans' },
    '02': { renderer: 'sidebar', bg: '#FAFAFA', surface: '#FFFFFF', ink: '#171717', muted: '#595959', accent: '#2563EB', accentInk: '#FFFFFF', border: 'rgba(23,23,23,0.10)', radius: '10px', btnRadius: '8px', font: 'sans' },
    '03': { renderer: 'puretype', bg: '#FFFFFF', surface: '#FAFAFA', ink: '#111111', muted: '#595959', accent: '#111111', accentInk: '#FFFFFF', border: 'rgba(17,17,17,0.12)', radius: '0px', btnRadius: '4px', font: 'sans' },
    '04': { renderer: 'academic', bg: '#FBF9F4', surface: '#FFFFFF', ink: '#1F1D1A', muted: '#5E5950', accent: '#8B2635', accentInk: '#FFFFFF', border: 'rgba(31,29,26,0.14)', radius: '4px', btnRadius: '4px', font: 'serif' },
    '05': { renderer: 'swiss', bg: '#F2F2EE', surface: '#FFFFFF', ink: '#121212', muted: '#4F4F4F', accent: '#D92B2B', accentInk: '#FFFFFF', border: 'rgba(18,18,18,0.22)', radius: '0px', btnRadius: '0px', font: 'mono' },
    '06': { renderer: 'gallery', bg: '#F7F7F5', surface: '#FFFFFF', ink: '#191918', muted: '#5D5D5A', accent: '#191918', accentInk: '#FFFFFF', border: 'rgba(25,25,24,0.12)', radius: '8px', btnRadius: '999px', font: 'sans' },
    '07': { renderer: 'darksplit', bg: '#0B1526', surface: '#111F36', ink: '#E6EEF8', muted: '#94A3B8', accent: '#5EEAD4', accentInk: '#0B1526', border: 'rgba(230,238,248,0.14)', radius: '10px', btnRadius: '8px', font: 'sans' },
    '08': { renderer: 'monolith', bg: '#0A0A0C', surface: '#121216', ink: '#F3F4F6', muted: '#9CA3AF', accent: '#A5B4FC', accentInk: '#0A0A0C', border: 'rgba(243,244,246,0.14)', radius: '6px', btnRadius: '6px', font: 'mono' },
    '09': { renderer: 'cinematic', bg: '#111214', surface: '#1A1C20', ink: '#F5F5F7', muted: '#A1A1AA', accent: '#455CE9', accentInk: '#FFFFFF', border: 'rgba(245,245,247,0.14)', radius: '12px', btnRadius: '999px', font: 'sans' },
    '10': { renderer: 'stage', bg: '#1D1B38', surface: '#262348', ink: '#F8FAFC', muted: '#CBD5E1', accent: '#CCF381', accentInk: '#1D1B38', border: 'rgba(248,250,252,0.16)', radius: '14px', btnRadius: '999px', font: 'sans' },
    '11': { renderer: 'bento', bg: '#F2F2F5', surface: '#FFFFFF', ink: '#1D1D1F', muted: '#5E5E63', accent: '#0071E3', accentInk: '#FFFFFF', border: 'rgba(29,29,31,0.10)', radius: '18px', btnRadius: '999px', font: 'sans' },
    '12': { renderer: 'darkbento', bg: '#0B0C0F', surface: '#14161B', ink: '#F4F4F5', muted: '#A1A1AA', accent: '#FF6363', accentInk: '#0B0C0F', border: 'rgba(255,255,255,0.12)', radius: '16px', btnRadius: '10px', font: 'sans' },
    '13': { renderer: 'garden', bg: '#FAF6EE', surface: '#FFFDF8', ink: '#222823', muted: '#576158', accent: '#2F6652', accentInk: '#FFFFFF', border: 'rgba(34,40,35,0.13)', radius: '12px', btnRadius: '999px', font: 'serif' },
    '14': { renderer: 'studio', bg: '#FCF8F2', surface: '#FFFFFF', ink: '#231F1D', muted: '#635B55', accent: '#C85A32', accentInk: '#FFFFFF', border: 'rgba(35,31,29,0.13)', radius: '10px', btnRadius: '8px', font: 'serif' },
    '15': { renderer: 'retroos', bg: '#F4DFD0', surface: '#FFFDF9', ink: '#1C1917', muted: '#57534E', accent: '#D94E3B', accentInk: '#FFFFFF', border: 'rgba(28,25,23,0.28)', radius: '6px', btnRadius: '4px', font: 'mono' },
    '16': { renderer: 'terminal', bg: '#0D110E', surface: '#121914', ink: '#DCFCE7', muted: '#86EFAC', accent: '#4ADE80', accentInk: '#0D110E', border: 'rgba(74,222,128,0.28)', radius: '4px', btnRadius: '2px', font: 'mono' },
    '17': { renderer: 'poster', bg: '#0F0F0F', surface: '#181818', ink: '#F5F5F5', muted: '#A3A3A3', accent: '#FF3B30', accentInk: '#FFFFFF', border: 'rgba(245,245,245,0.18)', radius: '0px', btnRadius: '0px', font: 'sans' },
    '18': { renderer: 'popcolor', bg: '#FFF8E7', surface: '#FFFFFF', ink: '#141414', muted: '#4A4A4A', accent: '#D9381E', accentInk: '#141414', border: 'rgba(20,20,20,0.26)', radius: '10px', btnRadius: '8px', font: 'sans' },
    '19': { renderer: 'hardware', bg: '#EAEBE6', surface: '#F4F5F0', ink: '#1A1A1A', muted: '#555752', accent: '#D94400', accentInk: '#FFFFFF', border: 'rgba(26,26,26,0.22)', radius: '4px', btnRadius: '3px', font: 'mono' },
    '20': { renderer: 'datastory', bg: '#FFFFFF', surface: '#F8FAFC', ink: '#0F172A', muted: '#475569', accent: '#0F766E', accentInk: '#FFFFFF', border: 'rgba(15,23,42,0.12)', radius: '10px', btnRadius: '8px', font: 'sans' }
  };

  function escapeHtml(str) {
    return String(str || '')
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  function renderHeroChrome(renderer, styleId) {
    const hero = document.getElementById('about');
    if (!hero) return;
    hero.querySelectorAll('.r-chrome, .r-hero-grid').forEach(el => el.remove());

    const pills = data.statusPills || [];
    const projCount = (data.projects || []).length;
    const essayCount = (data.essays || []).length;

    if (renderer === 'editorial') {
      const bar = document.createElement('div');
      bar.className = 'r-chrome hero-editorial-bar';
      bar.innerHTML = '<span>ISSUE NO. ' + styleId + '</span><span>SELECTED PORTFOLIO</span>';
      hero.insertBefore(bar, hero.firstChild);
    } else if (renderer === 'bento' || renderer === 'darkbento' || renderer === 'hardware' || renderer === 'datastory') {
      const grid = document.createElement('div');
      grid.className = 'r-hero-grid';
      const tiles = [
        { label: renderer === 'hardware' ? 'SPEC // 01' : '代表项目', val: projCount + ' 个已验证案例' },
        { label: renderer === 'hardware' ? 'SPEC // 02' : '文章与工具', val: essayCount + ' 篇深度沉淀' },
        { label: renderer === 'hardware' ? 'STATUS // 03' : '当前状态', val: pills[0] || '持续构建中' }
      ];
      grid.innerHTML = tiles.map(t =>
        '<div class="r-tile"><div class="r-tile-label">' + escapeHtml(t.label) + '</div><div class="r-tile-val">' + escapeHtml(t.val) + '</div></div>'
      ).join('');
      hero.appendChild(grid);
    }
  }

  function applyTheme() {
    const params = new URLSearchParams(window.location.search);
    const rawId = params.get('style') || (data.theme && data.theme.styleId) || '01';
    const styleId = String(rawId).padStart(2, '0');
    const t = THEMES[styleId] || THEMES['01'];
    const root = document.documentElement;
    document.body.dataset.style = styleId;
    document.body.dataset.renderer = t.renderer;

    root.style.setProperty('--bg', t.bg);
    root.style.setProperty('--surface', t.surface);
    root.style.setProperty('--ink', t.ink);
    root.style.setProperty('--muted', t.muted);
    root.style.setProperty('--accent', (data.theme && data.theme.accentOverride) || t.accent);
    root.style.setProperty('--accent-ink', t.accentInk);
    root.style.setProperty('--border', t.border);
    root.style.setProperty('--radius', (data.theme && data.theme.radiusOverride) || t.radius);
    root.style.setProperty('--btn-radius', t.btnRadius);

    const activeFont = (data.theme && data.theme.fontOverride) || t.font;
    if (activeFont === 'serif') {
      root.style.setProperty('--font-display', 'Georgia, "Noto Serif SC", "Songti SC", serif');
    } else if (activeFont === 'mono') {
      root.style.setProperty('--font-display', 'ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace');
    } else {
      root.style.setProperty('--font-display', '-apple-system, BlinkMacSystemFont, "PingFang SC", "Noto Sans SC", "Inter", sans-serif');
    }

    renderHeroChrome(t.renderer, styleId);
  }

  document.title = data.brand + ' · 个人主页';
  document.getElementById('brandName').textContent = data.brand;
  document.getElementById('heroEyebrow').textContent = data.eyebrow;
  document.getElementById('heroTitle').textContent = data.heroTitle;
  document.getElementById('heroLead').textContent = data.heroLead;

  const pillsEl = document.getElementById('statusPills');
  pillsEl.innerHTML = (data.statusPills || []).map(p => '<li>' + escapeHtml(p) + '</li>').join('');

  const projectsEl = document.getElementById('projectsList');
  projectsEl.innerHTML = (data.projects || []).map(proj => {
    const hasImg = Boolean(proj.image);
    const linksHtml = (proj.links || []).map(l =>
      '<a class="btn" href="' + escapeHtml(l.href) + '" target="_blank" rel="noopener noreferrer">' + escapeHtml(l.label) + '</a>'
    ).join('');
    const tagsHtml = (proj.tags || []).map(tag => '<span class="tag">' + escapeHtml(tag) + '</span>').join('');
    const metricHtml = proj.metric ? '<p class="project-metric">' + escapeHtml(proj.metric) + '</p>' : '';
    const mediaHtml = hasImg
      ? '<div class="project-media"><img src="' + escapeHtml(proj.image) + '" alt="' + escapeHtml(proj.imageAlt || proj.title) + '" loading="lazy" /></div>'
      : '';

    return (
      '<article class="project-card ' + (hasImg ? '' : 'no-media') + '">' +
        '<div>' +
          '<div class="project-index">' + escapeHtml(proj.index) + '</div>' +
          '<h3 class="project-title">' + escapeHtml(proj.title) + '</h3>' +
          '<p class="project-desc">' + escapeHtml(proj.desc) + '</p>' +
          metricHtml +
          '<div class="tag-row">' + tagsHtml + '</div>' +
          '<div class="btn-row">' +
            '<button type="button" class="btn btn-primary" data-case-id="' + escapeHtml(proj.id) + '">查看项目复盘</button>' +
            linksHtml +
          '</div>' +
        '</div>' +
        mediaHtml +
      '</article>'
    );
  }).join('');

  const essaysEl = document.getElementById('essaysList');
  essaysEl.innerHTML = (data.essays || []).map(item =>
    '<a class="essay-item" href="' + escapeHtml(item.href) + '">' +
      '<div>' +
        '<p class="essay-title">' + escapeHtml(item.title) + '</p>' +
        '<p class="essay-summary">' + escapeHtml(item.summary) + '</p>' +
      '</div>' +
      '<span class="essay-meta">' + escapeHtml([item.meta, item.date].filter(Boolean).join(' · ')) + ' ↗</span>' +
    '</a>'
  ).join('');

  document.getElementById('contactHeading').textContent = data.contact.heading;
  document.getElementById('contactNote').textContent = data.contact.note;
  const actionsEl = document.getElementById('contactActions');
  const emailBtn = '<button type="button" class="btn btn-primary" id="copyEmailBtn">复制邮箱：' + escapeHtml(data.contact.email) + '</button>';
  const socialLinks = (data.contact.links || []).map(l =>
    '<a class="btn" href="' + escapeHtml(l.href) + '" target="_blank" rel="noopener noreferrer">' + escapeHtml(l.label) + '</a>'
  ).join('');
  actionsEl.innerHTML = emailBtn + socialLinks;

  applyTheme();

  const copyBtn = document.getElementById('copyEmailBtn');
  if (copyBtn) {
    copyBtn.addEventListener('click', function () {
      const email = data.contact.email;
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(email).then(function () {
          copyBtn.textContent = '已复制邮箱 ✓';
          setTimeout(function () { copyBtn.textContent = '复制邮箱：' + email; }, 2200);
        });
      } else {
        window.location.href = 'mailto:' + email;
      }
    });
  }

  // 项目复盘抽屉交互
  const backdrop = document.getElementById('drawerBackdrop');
  const drawer = document.getElementById('caseDrawer');
  const drawerBody = document.getElementById('drawerBody');
  const drawerEyebrow = document.getElementById('drawerEyebrow');
  const drawerClose = document.getElementById('drawerClose');

  function openDrawer(proj) {
    drawerEyebrow.textContent = (proj.index || 'CASE STUDY') + ' · 深度复盘';
    drawerBody.innerHTML =
      '<h3 id="drawerTitle">' + escapeHtml(proj.title) + '</h3>' +
      '<p class="project-desc">' + escapeHtml(proj.desc) + '</p>' +
      (proj.metric ? '<p class="project-metric">' + escapeHtml(proj.metric) + '</p>' : '') +
      (proj.caseStudy || []).map(s =>
        '<div class="case-step">' +
          '<div class="case-step-title">' + escapeHtml(s.step) + '</div>' +
          '<p>' + escapeHtml(s.text) + '</p>' +
        '</div>'
      ).join('');
    backdrop.classList.add('open');
    drawer.classList.add('open');
    backdrop.setAttribute('aria-hidden', 'false');
    drawer.setAttribute('aria-hidden', 'false');
    drawerClose.focus();
  }

  function closeDrawer() {
    backdrop.classList.remove('open');
    drawer.classList.remove('open');
    backdrop.setAttribute('aria-hidden', 'true');
    drawer.setAttribute('aria-hidden', 'true');
  }

  projectsEl.addEventListener('click', function (e) {
    const btn = e.target.closest('[data-case-id]');
    if (!btn) return;
    const proj = (data.projects || []).find(p => p.id === btn.dataset.caseId);
    if (proj) openDrawer(proj);
  });

  drawerClose.addEventListener('click', closeDrawer);
  backdrop.addEventListener('click', closeDrawer);
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') closeDrawer();
  });

  // 演示站专属：20 套独立骨架一键切换浮条（移动端安全，支持左右快切）
  if (data.demoSwitcher) {
    const STYLE_LABELS = {
      '01': '#01 编辑科技风', '02': '#02 固定侧栏目录', '03': '#03 极致纯字体',
      '04': '#04 学术论文风', '05': '#05 瑞士国际网格', '06': '#06 建筑画册风',
      '07': '#07 暗黑双栏开发', '08': '#08 黑曜石单色', '09': '#09 暗黑电影感',
      '10': '#10 创意互动舞台', '11': '#11 苹果浅色 Bento', '12': '#12 暗黑精密 Bento',
      '13': '#13 温柔数字花园', '14': '#14 温暖设计书房', '15': '#15 复古桌面 OS',
      '16': '#16 极客终端 CLI', '17': '#17 红黑巨字海报', '18': '#18 大胆撞色实验',
      '19': '#19 博朗工业面板', '20': '#20 数据叙事长文'
    };
    const keys = Object.keys(STYLE_LABELS);
    const bar = document.createElement('div');
    bar.className = 'demo-switcher';
    const cur = document.body.dataset.style || '01';
    const opts = keys.map(k =>
      '<option value="' + k + '"' + (k === cur ? ' selected' : '') + '>' + STYLE_LABELS[k] + '</option>'
    ).join('');
    bar.innerHTML =
      '<button type="button" class="sw-step" id="swPrev" aria-label="上一套风格">‹</button>' +
      '<select aria-label="切换 20 套风格骨架">' + opts + '</select>' +
      '<button type="button" class="sw-step" id="swNext" aria-label="下一套风格">›</button>' +
      '<a href="../../">选款器</a>';

    const sel = bar.querySelector('select');
    function switchTo(next) {
      sel.value = next;
      const url = new URL(window.location.href);
      url.searchParams.set('style', next);
      window.history.replaceState({}, '', url.toString());
      data.theme = Object.assign({}, data.theme, { styleId: next, accentOverride: '', radiusOverride: '', fontOverride: '' });
      applyTheme();
    }
    sel.addEventListener('change', function () { switchTo(sel.value); });
    bar.querySelector('#swPrev').addEventListener('click', function () {
      const i = keys.indexOf(sel.value);
      switchTo(keys[(i - 1 + keys.length) % keys.length]);
    });
    bar.querySelector('#swNext').addEventListener('click', function () {
      const i = keys.indexOf(sel.value);
      switchTo(keys[(i + 1) % keys.length]);
    });
    document.body.appendChild(bar);
  }
})();
