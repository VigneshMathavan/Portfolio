/* ─────────────────────────────────────────────
   Vignesh Mathavan — site.js
───────────────────────────────────────────── */
(() => {
  const root = document.documentElement;
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const isMobile = () => window.matchMedia('(max-width: 800px)').matches;

  /* ── Film grain: a 256px noise tile generated once, tiled by CSS ── */
  (function makeGrain() {
    try {
      const c = document.createElement('canvas');
      c.width = c.height = 256;
      const ctx = c.getContext('2d');
      const img = ctx.createImageData(256, 256);
      for (let i = 0; i < img.data.length; i += 4) {
        const v = 40 + ((Math.random() * 176) | 0);  // wide range: visible grain that also dithers the glows
        img.data[i] = img.data[i + 1] = img.data[i + 2] = v;
        img.data[i + 3] = 255;
      }
      ctx.putImageData(img, 0, 0);
      root.style.setProperty('--grain', `url(${c.toDataURL('image/png')})`);
    } catch (e) { /* no grain is an acceptable failure */ }
  })();

  /* ── Footer signature: build the glass layer's mask from its own outline ── */
  (function signatureMask() {
    const path = document.getElementById('sigPath');
    if (!path) return;
    const vb = path.ownerSVGElement.getAttribute('viewBox');
    const svg = `<svg xmlns='http://www.w3.org/2000/svg' viewBox='${vb}' preserveAspectRatio='none'><path d='${path.getAttribute('d')}'/></svg>`;
    root.style.setProperty('--sig-mask', `url("data:image/svg+xml,${encodeURIComponent(svg)}")`);
  })();

  /* ── Loading screen: count up while the page loads, then hand over to the tiles ── */
  (function loader() {
    const el = document.querySelector('.loader');
    const ready = () => window.dispatchEvent(new Event('site:ready'));
    if (!el || !root.classList.contains('is-loading')) return;
    const count = document.getElementById('loaderCount');
    const MIN = 1150, MAX = 2600;            // shortest and longest the screen may stay up
    const t0 = performance.now();
    let p = 0, loaded = document.readyState === 'complete', done = false;
    window.addEventListener('load', () => { loaded = true; }, { once: true });
    function finish() {
      if (done) return; done = true;
      try { sessionStorage.setItem('vm-seen', '1'); } catch (e) {}
      el.classList.add('is-done');
      setTimeout(() => { root.classList.remove('is-loading'); ready(); }, 620);
    }
    // Driven by the clock, not by frames, so a slow device takes no longer.
    const ease = x => 1 - Math.pow(1 - Math.min(Math.max(x, 0), 1), 3);
    let tFull = 0, pFull = 0;
    function frame(now) {
      const t = now - t0;
      if (!tFull && ((loaded && t >= MIN) || t >= MAX)) { tFull = t; pFull = p; }
      p = tFull ? pFull + (100 - pFull) * ease((t - tFull) / 450) : 92 * ease(t / MIN);
      el.style.setProperty('--p', p.toFixed(2));
      count.textContent = String(Math.round(p)).padStart(2, '0');
      if (p < 99.95) requestAnimationFrame(frame); else finish();
    }
    requestAnimationFrame(frame);
  })();

  /* ── Live numbers: render stats.json, counting up when the tiles come into view ── */
  (function liveStats() {
    const grid = document.getElementById('statsGrid');
    if (!grid || !window.fetch) return;
    const fmt = (v, kind) => {
      if (kind === 'inr') {
        if (v >= 1e7) return '₹' + (v / 1e7).toFixed(2).replace(/\.?0+$/, '') + 'Cr';
        if (v >= 1e5) return '₹' + (v / 1e5).toFixed(2).replace(/\.?0+$/, '') + 'L';
        return '₹' + Math.round(v).toLocaleString('en-IN');
      }
      if (kind === 'pct') return (Math.round(v * 10) / 10).toString().replace(/\.0$/, '') + '%';
      return Math.round(v).toLocaleString('en-IN');
    };
    const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

    fetch('stats.json?' + Date.now(), { cache: 'no-store' })
      .then(r => r.ok ? r.json() : Promise.reject(r.status))
      .then(data => {
        const items = (data.headline || []).filter(h => typeof h.value === 'number');
        if (!items.length) return;
        grid.innerHTML = items.map(h =>
          `<li><strong data-v="${h.value}" data-f="${esc(h.format)}">${fmt(h.value, h.format)}</strong>` +
          `<span>${esc(h.label)}</span><em>${esc(h.source || '')}</em></li>`).join('');

        const asOf = document.getElementById('statsAsOf'), P = data.products || {};
        const dm = iso => new Date(iso + 'T00:00:00').toLocaleDateString('en-GB', { day: 'numeric', month: 'short' });
        if (asOf && P.zoro && P.zoro.as_of && P.crosslens && P.crosslens.as_of) {
          asOf.textContent = ` · Zoro to ${dm(P.zoro.as_of)}, Crosslens to ${dm(P.crosslens.as_of)}`;
        }
        const when = new Date(data.updated);
        const out = document.getElementById('statsUpdated');
        if (out && !isNaN(when)) {
          out.textContent = 'updated ' + when.toLocaleDateString('en-GB', { day: 'numeric', month: 'short', year: 'numeric' });
        }

        // daily takings chart, one bar per day the shop was open
        const daily = data.products && data.products.zoro && data.products.zoro.daily;
        const chart = document.getElementById('statsChart'), bars = document.getElementById('statsBars');
        if (chart && bars && Array.isArray(daily) && daily.length > 1) {
          const max = Math.max(...daily.map(d => d[2]));
          const day = iso => new Date(iso + 'T00:00:00');
          const short = iso => day(iso).toLocaleDateString('en-GB', { day: 'numeric', month: 'short' });
          bars.innerHTML = daily.map((d, i) => {
            const wk = [0, 6].includes(day(d[0]).getDay());
            return `<i class="${wk ? 'is-weekend' : ''}" style="--h:${(d[2] / max * 100).toFixed(1)}%;--i:${i}" ` +
                   `title="${short(d[0])}: ${fmt(d[2], 'inr')}, ${d[1]} sessions"></i>`;
          }).join('');
          const peak = daily.reduce((a, b) => (b[2] > a[2] ? b : a));
          document.getElementById('statsChartRange').textContent = `${short(daily[0][0])} to ${short(daily[daily.length - 1][0])} ${day(daily[0][0]).getFullYear()}`;
          document.getElementById('statsChartPeak').textContent = `Best day: ${short(peak[0])}, ${fmt(peak[2], 'inr')} from ${peak[1]} sessions`;
          chart.hidden = false;
          if ('IntersectionObserver' in window) {
            const co = new IntersectionObserver(es => { if (es[0].isIntersecting) { chart.classList.add('is-drawn'); co.disconnect(); } }, { threshold: 0.35 });
            co.observe(chart);
          } else chart.classList.add('is-drawn');
        }

        if (reduceMotion || typeof gsap === 'undefined' || !('IntersectionObserver' in window)) return;
        const nums = [...grid.querySelectorAll('strong')];
        const io = new IntersectionObserver(es => {
          if (!es[0].isIntersecting) return;
          io.disconnect();
          nums.forEach((el, i) => {
            const o = { v: 0 }, end = +el.dataset.v, f = el.dataset.f;
            el.setAttribute('aria-label', fmt(end, f));
            gsap.to(o, { v: end, duration: 1.6, delay: i * 0.09, ease: 'power2.out',
              onUpdate: () => { el.textContent = fmt(o.v, f); },
              onComplete: () => { el.textContent = fmt(end, f); } });
          });
        }, { threshold: 0.3 });
        io.observe(grid);
      })
      .catch(() => { /* keep the figures already in the markup */ });
  })();

  /* ── Roll text: split a label into letters that roll up on hover ── */
  document.querySelectorAll('[data-roll]').forEach(el => {
    const text = el.textContent.trim();
    // The words stay in the page as one piece of real text (for screen readers,
    // copying and anything that reads the page). The rolling letters are drawn
    // from attributes only, so they add no text of their own.
    const letters = [...text].map((ch, i) => {
      const safe = ch === '"' ? '&quot;' : ch === '&' ? '&amp;' : ch === '<' ? '&lt;' : ch;
      return `<span class="roll-l" data-l="${safe}" style="--d:${i * 16}ms"></span>`;
    }).join('');
    const safeText = text.replace(/[&<]/g, c => (c === '&' ? '&amp;' : '&lt;'));
    el.innerHTML = `<span class="roll"><span class="roll-text">${safeText}</span><span class="roll-ls" aria-hidden="true">${letters}</span></span>`;
    const host = el.closest('a, button');
    if (host && !host.getAttribute('aria-label')) host.setAttribute('aria-label', host.textContent.trim() || text);
  });

  /* ── Scroll reveal ── */
  const revealEls = document.querySelectorAll('[data-reveal]');
  if ('IntersectionObserver' in window && !reduceMotion) {
    const io = new IntersectionObserver(entries => {
      entries.forEach(e => {
        if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
    revealEls.forEach(el => io.observe(el));
  } else {
    revealEls.forEach(el => el.classList.add('is-in'));
  }

  /* ── Pointer-following light + "View" pill on project images ── */
  document.querySelectorAll('[data-interactive]').forEach(el => {
    el.addEventListener('pointermove', e => {
      const r = el.getBoundingClientRect();
      el.style.setProperty('--px', (e.clientX - r.left) + 'px');
      el.style.setProperty('--py', (e.clientY - r.top) + 'px');
    }, { passive: true });
  });

  /* ── Social rail steps aside for the footer, which it would otherwise sit on ── */
  (function railVsFooter() {
    // The resume button steps aside with it; the footer carries its own resume link.
    const side = [...document.querySelectorAll('.social-rail, .resume-fab')];
    const footer = document.querySelector('.site-footer');
    if (!side.length || !footer || !('IntersectionObserver' in window)) return;
    new IntersectionObserver(es => side.forEach(el => el.classList.toggle('is-hidden', es[0].isIntersecting)),
      { rootMargin: '0px 0px -35% 0px' }).observe(footer);
  })();

  /* ── Approach: three disciplines, one preview ── */
  (function expertise() {
    const items = [...document.querySelectorAll('.expertise-item')];
    if (!items.length) return;
    const frames  = [...document.querySelectorAll('.expertise-frame')];
    const preview = document.querySelector('.expertise-preview');
    const copy    = document.getElementById('expertiseCopy');
    const title   = document.getElementById('expertiseTitle');
    const year    = document.getElementById('expertiseYear');
    const tag     = document.getElementById('expertiseTag');
    let current = 0, swapTimer;

    function activate(i) {
      if (i === current) return;
      current = i;
      const d = items[i].dataset;
      items.forEach((it, n) => {
        it.classList.toggle('is-active', n === i);
        it.setAttribute('aria-pressed', n === i ? 'true' : 'false');
      });
      frames.forEach((f, n) => f.classList.toggle('is-active', n === i));
      preview.setAttribute('href', d.href);
      title.textContent = d.title;
      year.textContent  = d.year;
      tag.textContent   = d.tag;
      copy.classList.add('is-swapping');
      clearTimeout(swapTimer);
      swapTimer = setTimeout(() => { copy.textContent = d.copy; copy.classList.remove('is-swapping'); }, 260);
    }
    items.forEach((it, i) => {
      it.setAttribute('aria-pressed', i === 0 ? 'true' : 'false');
      it.addEventListener('click', () => activate(i));
      it.addEventListener('mouseenter', () => activate(i));
      it.addEventListener('focus', () => activate(i));
    });
  })();

  /* ── Smooth scroll (Lenis) driven by the GSAP ticker ── */
  const hasGsap = typeof gsap !== 'undefined' && typeof ScrollTrigger !== 'undefined';
  let lenis = null;
  if (hasGsap) gsap.registerPlugin(ScrollTrigger);
  if (typeof Lenis !== 'undefined' && !reduceMotion) {
    lenis = new Lenis({ duration: 1.15, easing: t => Math.min(1, 1.001 - Math.pow(2, -10 * t)) });
    if (hasGsap) {
      lenis.on('scroll', ScrollTrigger.update);
      gsap.ticker.add(time => lenis.raf(time * 1000));
      gsap.ticker.lagSmoothing(0);
    } else {
      const raf = t => { lenis.raf(t); requestAnimationFrame(raf); };
      requestAnimationFrame(raf);
    }
  }

  /* ── In-page anchors ── */
  document.querySelectorAll('a[href^="#"]').forEach(a => {
    a.addEventListener('click', e => {
      const id = a.getAttribute('href');
      const target = id === '#top' ? document.body : document.querySelector(id);
      if (!target) return;
      e.preventDefault();
      const getY = () => id === '#top' ? 0 : target.getBoundingClientRect().top + window.scrollY;

      // Header navigation behaves like a page change: tiles cover the screen,
      // the page jumps to the section underneath, tiles lift away.
      if (a.closest('.site-header') && !reduceMotion) {
        if (root.classList.contains('pt-leave')) return;
        root.classList.remove('pt-enter');
        void root.offsetWidth;
        root.classList.add('pt-leave');
        setTimeout(() => {
          const y = getY();
          if (lenis) lenis.scrollTo(y, { immediate: true, force: true });
          else window.scrollTo(0, y);
          if (hasGsap) ScrollTrigger.update();
          setTimeout(() => {
            root.classList.remove('pt-leave');
            void root.offsetWidth;
            root.classList.add('pt-enter');
          }, 140);
        }, 950);
        return;
      }

      const y = getY();
      if (lenis) lenis.scrollTo(y, { duration: 1.4 });
      else window.scrollTo({ top: y, behavior: reduceMotion ? 'auto' : 'smooth' });
      if (a.classList.contains('skip-link')) target.focus({ preventScroll: true });
    });
  });

  /* ── Hero scroll story ──
     One scrubbed timeline across the pinned stage. The 3D monogram reads its
     target pose from window.__heroObj every frame (see hero3d.js). */
  const TURN = Math.PI * 2;
  const obj = window.__heroObj = { x: 0, y: -0.77, s: 0.72, o: 0, r: 0 };

  function buildHero() {
    if (!hasGsap) return;
    const mobile = isMobile();
    const chapters = gsap.utils.toArray('.story-chapter');
    const objectEl = document.querySelector('.hero-object');

    // vertical centring for the side-by-side chapters (desktop only)
    gsap.set(chapters, { clearProps: 'all' });
    if (!mobile) gsap.set([chapters[1], chapters[2]], { yPercent: -50 });

    // poses: intro/ch1 centre-low, ch2 left, ch3 right, ch4 top
    const P = mobile
      ? [{ x: 0, y: 0.95 }, { x: 0, y: 0.95 }, { x: 0, y: 0.95 }, { x: 0, y: 0.95 }]
      // measured from the reference at 1440x900: centre-low (50%, 66%),
      // left (29%, 48%), right (74%, 47%), top (51%, 32%) of the viewport.
      // x is a fraction of the half-width (-1 = left edge, 1 = right edge) so
      // the letter keeps its place in any window shape; y is in world units.
      : [{ x: 0, y: -0.77 }, { x: -0.42, y: 0.1 }, { x: 0.48, y: 0.14 }, { x: 0.02, y: 0.87 }];
    Object.assign(obj, { x: P[0].x, y: P[0].y, s: 0.72, o: 0, r: 0 });

    const tl = gsap.timeline({
      defaults: { ease: 'none' },
      scrollTrigger: {
        trigger: '.hero', start: 'top top', end: 'bottom bottom', scrub: 1.2,
        onUpdate: self => objectEl.classList.toggle('is-live', self.progress > 0.1 && self.progress < 0.995),
      },
    });

    const blurIn  = (el, at) => tl.fromTo(el,
      { autoAlpha: 0, filter: 'blur(9px)', y: 22 },
      { autoAlpha: 1, filter: 'blur(0px)', y: 0, duration: 1.1, ease: 'sine.out' }, at);
    const blurOut = (el, at) => tl.to(el,
      { autoAlpha: 0, filter: 'blur(9px)', y: -22, duration: 0.9, ease: 'sine.in' }, at);

    // 0 → 1 : intro hands over to the story
    tl.to('.hero-copy',    { autoAlpha: 0, filter: 'blur(9px)', y: -26, duration: 0.9, ease: 'sine.in' }, 0)
      .to('.hero-clients', { autoAlpha: 0, duration: 0.5 }, 0)
      .to('.home-glow',    { opacity: 0, duration: 1.1 }, 0)
      .to('.story-light',  { opacity: 1, duration: 1.1 }, 0.1)
      .to('.hero-object',  { opacity: 1, duration: 0.8 }, 0.35)
      .to(obj, { o: 1, s: 1, duration: 0.9, ease: 'power2.out' }, 0.35)
      // Rotation: one full turn per chapter change, always coming to rest
      // near face-on, so the letters read "VM" whenever the object is still.
      .fromTo(obj, { r: 1.2 }, { r: -0.42, duration: 0.9, ease: 'power2.out' }, 0.35)
      .to(obj, { r: TURN + 0.5,      duration: 0.9, ease: 'sine.inOut' }, 3.0)
      .to(obj, { r: TURN * 2 - 0.5,  duration: 0.9, ease: 'sine.inOut' }, 5.3)
      .to(obj, { r: TURN * 3 - 0.22, duration: 0.9, ease: 'sine.inOut' }, 7.6);

    blurIn(chapters[0], 0.9);  blurOut(chapters[0], 2.7);

    tl.to(obj, { x: P[1].x, y: P[1].y, duration: 0.9, ease: 'sine.inOut' }, 3.0);
    blurIn(chapters[1], 3.4);  blurOut(chapters[1], 5.0);

    tl.to(obj, { x: P[2].x, y: P[2].y, duration: 0.9, ease: 'sine.inOut' }, 5.3);
    blurIn(chapters[2], 5.7);  blurOut(chapters[2], 7.3);

    tl.to(obj, { x: P[3].x, y: P[3].y, duration: 0.9, ease: 'sine.inOut' }, 7.6);
    blurIn(chapters[3], 8.0);
    tl.to({}, { duration: 1.1 }, 8.9);   // hold the last chapter

    return tl;
  }

  // only the homepage has the hero; case-study pages share this file
  const hasHero = !!document.querySelector('.hero');
  let heroTl = hasHero ? buildHero() : null;
  let wasMobile = isMobile();
  window.addEventListener('resize', () => {
    if (!hasHero || isMobile() === wasMobile) return;
    wasMobile = isMobile();
    if (heroTl) { heroTl.scrollTrigger && heroTl.scrollTrigger.kill(); heroTl.kill(); }
    gsap.set(['.hero-copy', '.hero-clients', '.home-glow', '.story-light', '.hero-object'], { clearProps: 'all' });
    heroTl = buildHero();
    ScrollTrigger.refresh();
  });

  /* ── Page transition: tiles rise, then navigate ── */
  function isInternalPage(a) {
    const href = a.getAttribute('href') || '';
    if (!href || href.startsWith('#') || href.startsWith('mailto:') || href.startsWith('tel:')) return false;
    if (a.target === '_blank' || a.hasAttribute('download')) return false;
    try { return new URL(a.href).origin === location.origin; } catch (e) { return false; }
  }
  document.addEventListener('click', e => {
    const a = e.target.closest('a');
    if (!a || !isInternalPage(a)) return;
    if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button !== 0) return;
    e.preventDefault();
    if (reduceMotion) { location.href = a.href; return; }
    root.classList.remove('pt-enter');
    void root.offsetWidth;
    root.classList.add('pt-leave');
    setTimeout(() => { location.href = a.href; }, 950);
  });

  // Restored from the back/forward cache: the tiles are still covering the page.
  window.addEventListener('pageshow', e => {
    if (!e.persisted) return;
    root.classList.remove('pt-leave', 'pt-enter');
    void root.offsetWidth;
    root.classList.add('pt-enter');
    if (hasGsap) ScrollTrigger.refresh();
  });
})();
