(function () {
  const data = window.SITE_DATA;
  if (!data) return;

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
    return String(str || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }

  // URL 参数实时换名 (?name=你的名字&bio=一句话介绍)
  const urlParams = new URLSearchParams(window.location.search);
  const customName = urlParams.get('name');
  const customBio = urlParams.get('bio');
  if (customName && customName.trim()) data.brand = customName.trim();
  if (customBio && customBio.trim()) data.heroTitle = customBio.trim();

  // 内置高审美矢量产品 UI 预览图（零外部请求、Retina 清晰、自适应明暗主题）
  function buildProjectSvg(proj, idx) {
    const label = escapeHtml((proj.index || ('PROJECT 0' + (idx + 1))).slice(0, 18));
    const title = escapeHtml((proj.title || '').slice(0, 16));
    const metric = escapeHtml((proj.metric || 'VERIFIED METRIC').slice(0, 26));
    if (idx % 2 === 0) {
      return '<svg viewBox="0 0 480 290" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="' + title + '">' +
        '<rect width="480" height="290" fill="var(--bg)"/>' +
        '<rect x="18" y="18" width="444" height="254" rx="12" fill="var(--surface)" stroke="var(--border)" stroke-width="1.5"/>' +
        '<circle cx="38" cy="36" r="4" fill="var(--muted)" opacity="0.45"/><circle cx="52" cy="36" r="4" fill="var(--muted)" opacity="0.45"/><circle cx="66" cy="36" r="4" fill="var(--accent)"/>' +
        '<text x="86" y="40" font-family="ui-monospace,monospace" font-size="11" fill="var(--muted)">' + label + '</text>' +
        '<line x1="18" y1="54" x2="462" y2="54" stroke="var(--border)" stroke-width="1"/>' +
        '<rect x="34" y="72" width="176" height="90" rx="8" fill="var(--bg)" stroke="var(--border)"/>' +
        '<text x="48" y="96" font-family="ui-monospace,monospace" font-size="10" fill="var(--muted)">LIVE METRIC</text>' +
        '<text x="48" y="126" font-family="sans-serif" font-weight="700" font-size="18" fill="var(--accent)">99.4%</text>' +
        '<rect x="48" y="138" width="120" height="7" rx="3.5" fill="var(--accent)" opacity="0.85"/>' +
        '<rect x="226" y="72" width="220" height="90" rx="8" fill="var(--bg)" stroke="var(--border)"/>' +
        '<polyline points="244,142 280,124 316,130 356,98 394,104 428,84" fill="none" stroke="var(--accent)" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>' +
        '<circle cx="428" cy="84" r="4.5" fill="var(--accent)"/>' +
        '<rect x="34" y="178" width="412" height="76" rx="8" fill="var(--bg)" stroke="var(--border)"/>' +
        '<text x="48" y="204" font-family="sans-serif" font-weight="700" font-size="14" fill="var(--ink)">' + title + '</text>' +
        '<text x="48" y="228" font-family="ui-monospace,monospace" font-size="11" fill="var(--muted)">' + metric + '</text>' +
      '</svg>';
    }
    return '<svg viewBox="0 0 480 290" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="' + title + '">' +
      '<rect width="480" height="290" fill="var(--bg)"/>' +
      '<rect x="18" y="18" width="144" height="254" rx="10" fill="var(--surface)" stroke="var(--border)" stroke-width="1.5"/>' +
      '<rect x="32" y="38" width="74" height="8" rx="4" fill="var(--accent)"/>' +
      '<rect x="32" y="62" width="108" height="24" rx="6" fill="var(--bg)" stroke="var(--border)"/>' +
      '<rect x="32" y="96" width="108" height="24" rx="6" fill="var(--bg)" stroke="var(--border)"/>' +
      '<rect x="32" y="130" width="84" height="24" rx="6" fill="var(--bg)" stroke="var(--border)"/>' +
      '<rect x="176" y="18" width="286" height="254" rx="10" fill="var(--surface)" stroke="var(--border)" stroke-width="1.5"/>' +
      '<text x="196" y="48" font-family="ui-monospace,monospace" font-size="11" fill="var(--accent)">' + label + '</text>' +
      '<text x="196" y="76" font-family="sans-serif" font-weight="700" font-size="16" fill="var(--ink)">' + title + '</text>' +
      '<rect x="196" y="96" width="244" height="58" rx="8" fill="var(--bg)" stroke="var(--border)"/>' +
      '<text x="210" y="128" font-family="ui-monospace,monospace" font-size="11" fill="var(--muted)">' + metric + '</text>' +
      '<rect x="196" y="170" width="116" height="80" rx="8" fill="var(--bg)" stroke="var(--border)"/>' +
      '<rect x="324" y="170" width="116" height="80" rx="8" fill="var(--accent)" opacity="0.14" stroke="var(--accent)"/>' +
      '<text x="342" y="216" font-family="ui-monospace,monospace" font-weight="700" font-size="13" fill="var(--accent)">SHIPPED ↗</text>' +
    '</svg>';
  }

  let clockTimer = null;

  function clearClock() {
    if (clockTimer) { clearInterval(clockTimer); clockTimer = null; }
  }

  function formatTimeNow() {
    const d = new Date();
    return [d.getHours(), d.getMinutes(), d.getSeconds()].map(n => String(n).padStart(2, '0')).join(':');
  }

  function renderHeroChrome(renderer, styleId) {
    clearClock();
    const hero = document.getElementById('about');
    if (!hero) return;
    hero.querySelectorAll('.r-chrome, .r-hero-grid, .r-marquee, .cli-box, .braun-panel, .os-folders').forEach(el => el.remove());

    const pills = data.statusPills || [];
    const projCount = (data.projects || []).length;
    const essayCount = (data.essays || []).length;

    if (renderer === 'editorial') {
      const bar = document.createElement('div');
      bar.className = 'r-chrome hero-editorial-bar';
      bar.innerHTML = '<span>ISSUE NO. ' + styleId + ' · STUDIO EDITION</span><span>HUMAN + AI AGENT READY</span>';
      hero.insertBefore(bar, hero.firstChild);

      const marq = document.createElement('div');
      marq.className = 'r-marquee';
      marq.textContent = 'INWARD TO CENTER — OUTWARD TO WORLD — ' + (data.brand || 'PORTFOLIO').toUpperCase() + ' — SELECTED WORK';
      hero.appendChild(marq);
    } else if (renderer === 'bento' || renderer === 'darkbento') {
      const grid = document.createElement('div');
      grid.className = 'r-hero-grid';
      const heat = [0.2, 0.5, 0.9, 0.4, 0.8, 1, 0.6, 0.3, 0.9, 0.7, 0.4, 0.9, 0.5, 1, 0.7, 0.2, 0.8, 0.6, 1, 0.85]
        .map(op => '<span style="opacity:' + op + '"></span>').join('');
      grid.innerHTML =
        '<div class="r-tile"><div class="r-tile-label">LOCAL TIME</div><div class="r-tile-val" id="bentoClock">' + formatTimeNow() + '</div></div>' +
        '<div class="r-tile"><div class="r-tile-label">STATUS</div><div class="r-tile-val">● ' + escapeHtml(pills[0] || 'Open to work') + '</div></div>' +
        '<div class="r-tile span-2"><div class="r-tile-label">BUILD ACTIVITY · ' + projCount + ' PROJECTS / ' + essayCount + ' NOTES</div><div class="bento-heat">' + heat + '</div></div>';
      hero.appendChild(grid);
      clockTimer = setInterval(function () {
        const el = document.getElementById('bentoClock');
        if (el) el.textContent = formatTimeNow();
      }, 1000);
    } else if (renderer === 'terminal') {
      const cli = document.createElement('div');
      cli.className = 'cli-box';
      cli.innerHTML =
        '<div class="cli-log" id="cliLog">Portfolio OS v6.0 — 输入 help / about / projects / llms / contact 回车试试</div>' +
        '<div class="cli-input-row"><span>visitor@site:~$</span><input id="cliInput" type="text" placeholder="输入 help 回车..." autocomplete="off" /></div>' +
        '<div class="cli-chips">' +
          '<button type="button" class="cli-chip" data-cmd="help">help</button>' +
          '<button type="button" class="cli-chip" data-cmd="projects">projects</button>' +
          '<button type="button" class="cli-chip" data-cmd="llms">cat llms.txt</button>' +
          '<button type="button" class="cli-chip" data-cmd="contact">contact</button>' +
        '</div>';
      hero.appendChild(cli);

      function runCmd(raw) {
        const cmd = String(raw || '').trim().toLowerCase();
        const log = document.getElementById('cliLog');
        if (!log) return;
        let out = '';
        if (cmd === 'help') out = '可用命令: about | projects | llms | contact | clear';
        else if (cmd === 'about') out = data.brand + ' — ' + data.heroTitle;
        else if (cmd === 'projects') out = (data.projects || []).map((p, i) => '0' + (i + 1) + '. ' + p.title + ' (' + (p.metric || 'shipped') + ')').join('\n');
        else if (cmd === 'llms' || cmd === 'cat llms.txt') { toggleAgentView(true); return; }
        else if (cmd === 'contact') out = 'Email: ' + (data.contact && data.contact.email);
        else if (cmd === 'clear') { log.textContent = 'Terminal cleared.'; return; }
        else out = 'command not found: ' + cmd + ' (try: help)';
        log.textContent = '$ ' + cmd + '\n' + out;
      }
      const inp = cli.querySelector('#cliInput');
      inp.addEventListener('keydown', function (e) {
        if (e.key === 'Enter') { runCmd(inp.value); inp.value = ''; }
      });
      cli.addEventListener('click', function (e) {
        const chip = e.target.closest('.cli-chip');
        if (chip) runCmd(chip.dataset.cmd);
      });
    } else if (renderer === 'retroos') {
      const bar = document.createElement('div');
      bar.className = 'r-chrome os-menubar';
      bar.innerHTML = '<span>⌘ Portfolio OS &nbsp; File &nbsp; View</span><span id="osClock">' + formatTimeNow() + '</span>';
      hero.insertBefore(bar, hero.firstChild);

      const folders = document.createElement('div');
      folders.className = 'os-folders';
      folders.innerHTML =
        '<a class="os-folder" href="#projects">📁 Projects (' + projCount + ')</a>' +
        '<a class="os-folder" href="#essays">📄 Notes (' + essayCount + ')</a>' +
        '<button type="button" class="os-folder" id="osAgentBtn">🤖 llms.txt</button>';
      hero.appendChild(folders);
      folders.querySelector('#osAgentBtn').addEventListener('click', function () { toggleAgentView(true); });
      clockTimer = setInterval(function () {
        const el = document.getElementById('osClock');
        if (el) el.textContent = formatTimeNow();
      }, 1000);
    } else if (renderer === 'hardware') {
      const panel = document.createElement('div');
      panel.className = 'braun-panel';
      panel.innerHTML =
        '<button type="button" class="braun-switch on" id="brPower"><div class="sw-head"><span>UNIT 01</span><span class="sw-led"></span></div><div class="sw-val">POWER: ON</div></button>' +
        '<button type="button" class="braun-switch" id="brAgent"><div class="sw-head"><span>MODE 02</span><span class="sw-led"></span></div><div class="sw-val">AGENT VIEW</div></button>' +
        '<button type="button" class="braun-switch on" id="brSpec"><div class="sw-head"><span>OUTPUT 03</span><span class="sw-led"></span></div><div class="sw-val">' + projCount + ' MODULES</div></button>';
      hero.appendChild(panel);
      panel.querySelector('#brPower').addEventListener('click', function () {
        this.classList.toggle('on');
        this.querySelector('.sw-val').textContent = this.classList.contains('on') ? 'POWER: ON' : 'STANDBY';
      });
      panel.querySelector('#brAgent').addEventListener('click', function () { toggleAgentView(true); });
      panel.querySelector('#brSpec').addEventListener('click', function () {
        document.getElementById('projects').scrollIntoView({ behavior: 'smooth' });
      });
    } else if (renderer === 'datastory') {
      const grid = document.createElement('div');
      grid.className = 'r-hero-grid';
      grid.innerHTML =
        '<div class="r-tile"><div class="r-tile-label">SHIPPED</div><div class="r-tile-val">' + projCount + ' 个核心项目</div></div>' +
        '<div class="r-tile"><div class="r-tile-label">WRITING</div><div class="r-tile-val">' + essayCount + ' 篇深度复盘</div></div>' +
        '<div class="r-tile"><div class="r-tile-label">AGENT READY</div><div class="r-tile-val">llms.txt ✓</div></div>';
      hero.appendChild(grid);
    }
  }

  // 构建实时 AI Agent 视角容器
  function buildLlmsText() {
    const projs = (data.projects || []).map((p, i) =>
      (i + 1) + '. ' + p.title + ' — ' + p.desc + (p.metric ? ' [' + p.metric + ']' : '')
    ).join('\n');
    const essays = (data.essays || []).map(e => '- ' + e.title + ' (' + (e.date || '2026') + '): ' + e.summary).join('\n');
    return '# ' + data.brand + '\n\n> ' + data.heroTitle + '\n\n' +
      data.heroLead + '\n\n' +
      '## Status\n' + (data.statusPills || []).map(p => '- ' + p).join('\n') + '\n\n' +
      '## Selected Projects\n' + projs + '\n\n' +
      '## Writing & Tools\n' + essays + '\n\n' +
      '## Contact\n- Email: ' + (data.contact && data.contact.email);
  }

  const agentWrap = document.createElement('section');
  agentWrap.className = 'agent-view';
  agentWrap.id = 'agentView';
  function renderAgentView() {
    const firstProj = (data.projects && data.projects[0]) ? data.projects[0].title : '个人代表作';
    const firstMetric = (data.projects && data.projects[0] && data.projects[0].metric) ? '（' + data.projects[0].metric + '）' : '';
    agentWrap.innerHTML =
      '<div class="agent-banner"><span>🤖 AI AGENT INSPECTOR · 0.4s PARSED · llms.txt</span><button type="button" class="btn" id="exitAgentBtn" style="min-height:34px;padding:0 12px;font-size:0.76rem">切回人类视角</button></div>' +
      '<div class="agent-summary-card">' +
        '<h3>AGENT 3 秒自动汇总结果（结构化置信度 100%）</h3>' +
        '<p>已直接读取 <strong>' + escapeHtml(data.brand) + '</strong> 的官方说明书（llms.txt）：核心定位是「' + escapeHtml(data.heroTitle) + '」。代表项目包括 <strong>' + escapeHtml(firstProj) + '</strong>' + escapeHtml(firstMetric) + ' 等 ' + (data.projects || []).length + ' 个已验证案例，可直接通过 ' + escapeHtml(data.contact && data.contact.email) + ' 联系合作。</p>' +
      '</div>' +
      '<div class="agent-raw">' + escapeHtml(buildLlmsText()) + '</div>';
    agentWrap.querySelector('#exitAgentBtn').addEventListener('click', function () { toggleAgentView(false); });
  }
  document.body.appendChild(agentWrap);

  function toggleAgentView(force) {
    const next = typeof force === 'boolean' ? force : !document.body.classList.contains('agent-mode');
    document.body.classList.toggle('agent-mode', next);
    if (next) { renderAgentView(); window.scrollTo({ top: 0, behavior: 'smooth' }); }
    const btn = document.getElementById('swAgentBtn');
    if (btn) btn.textContent = next ? '👤 人类视角' : '🤖 Agent';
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
    if (activeFont === 'serif') root.style.setProperty('--font-display', 'Georgia, "Noto Serif SC", "Songti SC", serif');
    else if (activeFont === 'mono') root.style.setProperty('--font-display', 'ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, monospace');
    else root.style.setProperty('--font-display', '-apple-system, BlinkMacSystemFont, "PingFang SC", "Noto Sans SC", "Inter", sans-serif');

    renderHeroChrome(t.renderer, styleId);
  }

  document.title = data.brand + ' · 个人主页';
  document.getElementById('brandName').textContent = data.brand;
  document.getElementById('heroEyebrow').textContent = data.eyebrow;
  document.getElementById('heroTitle').textContent = data.heroTitle;
  document.getElementById('heroLead').textContent = data.heroLead;

  document.getElementById('statusPills').innerHTML = (data.statusPills || []).map(p => '<li>' + escapeHtml(p) + '</li>').join('');

  const projectsEl = document.getElementById('projectsList');
  projectsEl.innerHTML = (data.projects || []).map((proj, idx) => {
    const linksHtml = (proj.links || []).map(l =>
      '<a class="btn" href="' + escapeHtml(l.href) + '" target="_blank" rel="noopener noreferrer">' + escapeHtml(l.label) + '</a>'
    ).join('');
    const tagsHtml = (proj.tags || []).map(tag => '<span class="tag">' + escapeHtml(tag) + '</span>').join('');
    const metricHtml = proj.metric ? '<p class="project-metric">' + escapeHtml(proj.metric) + '</p>' : '';
    const mediaHtml = proj.image
      ? '<div class="project-media"><img src="' + escapeHtml(proj.image) + '" alt="' + escapeHtml(proj.imageAlt || proj.title) + '" loading="lazy" /></div>'
      : '<div class="project-media">' + buildProjectSvg(proj, idx) + '</div>';

    return (
      '<article class="project-card">' +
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

  document.getElementById('essaysList').innerHTML = (data.essays || []).map(item =>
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
  document.getElementById('contactActions').innerHTML =
    '<button type="button" class="btn btn-primary" id="copyEmailBtn">复制邮箱：' + escapeHtml(data.contact.email) + '</button>' +
    (data.contact.links || []).map(l =>
      '<a class="btn" href="' + escapeHtml(l.href) + '" target="_blank" rel="noopener noreferrer">' + escapeHtml(l.label) + '</a>'
    ).join('');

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

  // Case study drawer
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
        '<div class="case-step"><div class="case-step-title">' + escapeHtml(s.step) + '</div><p>' + escapeHtml(s.text) + '</p></div>'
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
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeDrawer(); });

  // Demo floating switcher (style step + Human/Agent view toggle + back to picker)
  if (data.demoSwitcher) {
    const STYLE_LABELS = {
      '01': '🔥 #01 zxyzx同款编辑', '11': '🔥 #11 苹果Bento拼图', '16': '🔥 #16 可打字终端CLI',
      '15': '🔥 #15 复古桌面OS', '19': '🔥 #19 博朗实体面板', '05': '🔥 #05 瑞士红黑网格',
      '02': '#02 固定侧栏目录', '03': '#03 极致纯字体', '04': '#04 学术论文风',
      '06': '#06 建筑画册风', '07': '#07 暗黑双栏开发', '08': '#08 黑曜石单色',
      '09': '#09 暗黑电影感', '10': '#10 创意互动舞台', '12': '#12 暗黑Bento',
      '13': '#13 温柔数字花园', '14': '#14 温暖设计书房', '17': '#17 红黑巨字海报',
      '18': '#18 大胆撞色实验', '20': '#20 数据叙事长文'
    };
    const keys = Object.keys(STYLE_LABELS);
    const bar = document.createElement('div');
    bar.className = 'demo-switcher';
    const cur = document.body.dataset.style || '01';
    const opts = keys.map(k =>
      '<option value="' + k + '"' + (k === cur ? ' selected' : '') + '>' + STYLE_LABELS[k] + '</option>'
    ).join('');
    bar.innerHTML =
      '<button type="button" class="sw-step" id="swPrev" aria-label="上一套">‹</button>' +
      '<select aria-label="切换风格骨架">' + opts + '</select>' +
      '<button type="button" class="sw-step" id="swNext" aria-label="下一套">›</button>' +
      '<button type="button" class="sw-agent" id="swAgentBtn">🤖 Agent</button>' +
      '<a href="../../">选款器</a>';

    const sel = bar.querySelector('select');
    function switchTo(next) {
      if (document.body.classList.contains('agent-mode')) toggleAgentView(false);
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
    bar.querySelector('#swAgentBtn').addEventListener('click', function () { toggleAgentView(); });
    document.body.appendChild(bar);
  }
})();
