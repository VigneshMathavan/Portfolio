/* ─────────────────────────────────────────────
   reel.js — the Work section as a film reel
   On desktop the project grid is replaced by a pinned, letterboxed stage:
   one project per "scene", wiped in and out as you scroll, with a scene
   strip along the bottom. The grid stays in the markup as the fallback for
   phones, reduced-motion and no-script, and still feeds this from its data.
───────────────────────────────────────────── */
(() => {
  const section = document.querySelector('.projects');
  const cards = section ? [...section.querySelectorAll('.work-row .project-card')] : [];
  const ok = cards.length
    && typeof gsap !== 'undefined' && typeof ScrollTrigger !== 'undefined'
    && matchMedia('(min-width: 801px)').matches
    && !matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!ok) return;

  // one line per project, taken from the case studies themselves
  const BLURBS = {
    'work/quantedge.html':        'A Bloomberg-style AI options trading terminal, built solo from zero.',
    'work/kadhaisolai-saas.html': 'An AI-powered Tamil audiobook SaaS, taken from zero to live.',
    'work/battlepass.html':       'Dissecting battle pass mechanics to find what really drives retention.',
    'work/steam-analysis.html':   'Mapping Steam’s competitive position in the mobile gaming era.',
    'work/guvi-analysis.html':    'Competitive strategy for GUVI in India’s crowded EdTech market.',
    'work/customerlabs.html':     'A market-positioning deep-dive on customer data platforms.',
    'work/product-roadmap.html':  'An end-to-end roadmap, with prioritisation and milestone tracking.',
  };
  const pad = n => String(n).padStart(2, '0');
  const esc = s => s.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

  const data = cards.map(a => {
    const img = a.querySelector('.project-image');
    return {
      href:  a.getAttribute('href'),
      title: a.querySelector('h3').textContent.trim(),
      year:  a.querySelector('.project-caption > span').textContent.trim(),
      tags:  [...a.querySelectorAll('.project-tags li')].map(li => li.textContent.trim()),
      art:   [...img.classList].find(c => c.startsWith('art--')) || '',
    };
  });
  const N = data.length;

  /* ── Build ── */
  const reel = document.createElement('div');
  reel.className = 'reel';
  reel.style.height = `${N * 100}vh`;
  reel.innerHTML = `
    <div class="reel-stage">
      <div class="reel-glow" aria-hidden="true"></div>
      <div class="reel-bar reel-bar--top" aria-hidden="true"></div>
      <div class="reel-bar reel-bar--bottom" aria-hidden="true"></div>
      ${data.map((d, i) => `
        <article class="scene" data-i="${i}">
          <span class="scene-num" aria-hidden="true">${pad(i + 1)}</span>
          <div class="scene-copy">
            <p class="eyebrow scene-line">Project ${pad(i + 1)} / ${pad(N)} · ${esc(d.year)}</p>
            <h3 class="scene-title scene-line">${esc(d.title)}</h3>
            <p class="scene-blurb scene-line"><em>${esc(BLURBS[d.href] || '')}</em></p>
            <ul class="scene-tags scene-line">${d.tags.map(t => `<li>${esc(t)}</li>`).join('')}</ul>
            <a class="btn btn--blue scene-line" href="${d.href}">View case study<svg viewBox="0 0 24 24" aria-hidden="true"><use href="#arrow-ne"/></svg></a>
          </div>
          <a class="scene-media" href="${d.href}" data-tc="SC ${pad(i + 1)} · TAKE 01" aria-label="${esc(d.title)}: view case study" tabindex="-1">
            <div class="scene-art ${d.art}"></div>
          </a>
        </article>`).join('')}
      <nav class="reel-strip" aria-label="Projects">
        <span class="reel-progress" aria-hidden="true"></span>
        ${data.map((d, i) => `<button type="button" data-i="${i}"><b>${pad(i + 1)}</b><span>${esc(d.title)}</span></button>`).join('')}
      </nav>
    </div>`;
  section.appendChild(reel);
  section.classList.add('has-reel');

  const scenes = [...reel.querySelectorAll('.scene')];
  const ticks  = [...reel.querySelectorAll('.reel-strip button')];
  const prog   = reel.querySelector('.reel-progress');
  const parts  = s => ({
    lines: s.querySelectorAll('.scene-line'),
    media: s.querySelector('.scene-media'),
    art:   s.querySelector('.scene-art'),
    num:   s.querySelector('.scene-num'),
  });

  /* ── One scrubbed timeline: hold a scene, wipe to the next ── */
  const HOLD = 0.55, WIPE = 0.45;
  scenes.forEach((s, i) => {
    if (i === 0) return;
    const p = parts(s);
    gsap.set(s, { autoAlpha: 0 });
    gsap.set(p.lines, { y: 70, opacity: 0 });
    gsap.set(p.media, { clipPath: 'inset(100% 0% 0% 0%)' });
    gsap.set(p.art,   { scale: 1.3 });
    gsap.set(p.num,   { xPercent: 18, opacity: 0 });
  });
  gsap.set(parts(scenes[0]).media, { clipPath: 'inset(0% 0% 0% 0%)' });

  const tl = gsap.timeline({
    defaults: { ease: 'power2.inOut' },
    scrollTrigger: {
      trigger: reel, start: 'top top', end: 'bottom bottom', scrub: 0.9,
      onToggle: self => reel.classList.toggle('is-live', self.isActive),
      onUpdate: self => {
        const active = Math.min(N - 1, Math.round(self.progress * (N - 1)));
        ticks.forEach((t, i) => t.classList.toggle('is-active', i === active));
        prog.style.transform = `scaleX(${self.progress.toFixed(4)})`;
      },
    },
  });

  for (let i = 0; i < N - 1; i++) {
    const a = parts(scenes[i]), b = parts(scenes[i + 1]);
    const t = i + HOLD;
    // current scene leaves upward
    tl.to(a.lines, { y: -60, opacity: 0, duration: WIPE * 0.8, stagger: 0.02, ease: 'power2.in' }, t)
      .to(a.media, { clipPath: 'inset(0% 0% 100% 0%)', duration: WIPE }, t)
      .to(a.art,   { scale: 0.92, duration: WIPE }, t)
      .to(a.num,   { xPercent: -18, opacity: 0, duration: WIPE }, t)
      .set(scenes[i], { autoAlpha: 0 }, t + WIPE)
    // next scene arrives from below
      .set(scenes[i + 1], { autoAlpha: 1 }, t + 0.04)
      .to(b.media, { clipPath: 'inset(0% 0% 0% 0%)', duration: WIPE }, t + 0.05)
      .to(b.art,   { scale: 1, duration: WIPE + 0.15, ease: 'power2.out' }, t + 0.05)
      .to(b.num,   { xPercent: 0, opacity: 1, duration: WIPE }, t + 0.08)
      .to(b.lines, { y: 0, opacity: 1, duration: WIPE * 0.9, stagger: 0.035, ease: 'power3.out' }, t + 0.14);
  }
  tl.to({}, { duration: HOLD }, N - 1);   // hold the last scene

  /* ── Scene strip: jump to a project ── */
  ticks.forEach(btn => btn.addEventListener('click', () => {
    const i = +btn.dataset.i;
    const top = reel.getBoundingClientRect().top + window.scrollY;
    const y = top + (i / (N - 1)) * (reel.offsetHeight - window.innerHeight);
    if (window.__lenis) window.__lenis.scrollTo(y, { duration: 1.2 });
    else window.scrollTo({ top: y, behavior: 'smooth' });
  }));

  ScrollTrigger.refresh();
})();
