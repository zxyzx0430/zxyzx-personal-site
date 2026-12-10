(() => {
  const data = window.SITE_DATA;
  if (!data) return;

  const $ = (id) => document.getElementById(id);
  $('brandName').textContent = data.brand;
  $('heroEyebrow').textContent = data.eyebrow;
  $('heroTitle').textContent = data.heroTitle;
  $('heroLead').textContent = data.heroLead;
  $('statusPills').innerHTML = data.statusPills.map((s) => `<li>${s}</li>`).join('');

  $('projectsList').innerHTML = data.projects.map((p) => `
    <article class="project-row" id="${p.id}">
      <div class="project-meta">
        <span class="eyebrow">${p.index}</span>
        <h3>${p.title}</h3>
        <p>${p.desc}</p>
        <div class="tag-row">${p.tags.map((t) => `<span class="tag">${t}</span>`).join('')}</div>
        <div class="action-row">
          <button type="button" class="btn-primary" data-case="${p.id}">查看项目复盘</button>
          ${(p.links || []).map((l) => `<a class="btn-ghost" href="${l.href}" target="_blank" rel="noopener noreferrer">${l.label}</a>`).join('')}
        </div>
      </div>
      <div class="project-visual">
        ${p.image ? `<img src="${p.image}" alt="${p.imageAlt || p.title}" loading="lazy" />` : '<span>在此替换为你的真实产品截图或 60fps 演示视频</span>'}
      </div>
    </article>
  `).join('');

  $('essaysList').innerHTML = data.essays.map((e) => `
    <a class="essay-item" href="${e.href}" target="_blank" rel="noopener noreferrer">
      <h3>${e.title}</h3>
      <span class="eyebrow">${e.meta}</span>
      <p>${e.summary}</p>
    </a>
  `).join('');

  $('contactHeading').textContent = data.contact.heading;
  $('contactNote').textContent = data.contact.note;
  $('contactActions').innerHTML = `
    <button type="button" class="footer-btn" id="copyEmailBtn" data-copy="${data.contact.email}">复制邮箱 · ${data.contact.email}</button>
    ${(data.contact.links || []).map((l) => `<a class="footer-btn" href="${l.href}" target="_blank" rel="noopener noreferrer">${l.label}</a>`).join('')}
  `;

  const drawer = $('caseDrawer');
  const backdrop = $('drawerBackdrop');
  const drawerBody = $('drawerBody');

  function openDrawer(projectId) {
    const proj = data.projects.find((p) => p.id === projectId);
    if (!proj) return;
    $('drawerEyebrow').textContent = `${proj.index} · CASE STUDY`;
    drawerBody.innerHTML = `
      <h3>${proj.title}</h3>
      <p style="color:var(--muted)">${proj.desc}</p>
      ${(proj.caseStudy || []).map((s) => `<div class="step-card"><strong>${s.step}</strong><p>${s.text}</p></div>`).join('')}
    `;
    drawer.classList.add('is-open');
    backdrop.classList.add('is-open');
    drawer.setAttribute('aria-hidden', 'false');
  }

  function closeDrawer() {
    drawer.classList.remove('is-open');
    backdrop.classList.remove('is-open');
    drawer.setAttribute('aria-hidden', 'true');
  }

  document.addEventListener('click', async (e) => {
    const caseBtn = e.target.closest('[data-case]');
    if (caseBtn) { openDrawer(caseBtn.dataset.case); return; }

    const copyBtn = e.target.closest('[data-copy]');
    if (copyBtn) {
      const val = copyBtn.dataset.copy;
      try {
        await navigator.clipboard.writeText(val);
        const orig = copyBtn.textContent;
        copyBtn.textContent = `已复制 ${val}`;
        setTimeout(() => { copyBtn.textContent = orig; }, 1800);
      } catch {}
    }
  });

  $('drawerClose').addEventListener('click', closeDrawer);
  backdrop.addEventListener('click', closeDrawer);
  window.addEventListener('keydown', (e) => { if (e.key === 'Escape') closeDrawer(); });
})();
