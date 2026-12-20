/* ─────────────────────────────────────────────
   interactive.js — everything that responds to the visitor
   Cursor, magnetic controls, pointer-reactive glow and 3D letter,
   headline assembly, work-grid parallax, live status, command palette,
   optional sound, and one easter egg.
   Loaded after site.js. Every motion feature steps aside for touch
   devices and for prefers-reduced-motion.
───────────────────────────────────────────── */
(() => {
  const root = document.documentElement;
  const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const finePointer  = matchMedia('(hover: hover) and (pointer: fine)').matches;
  const hasGsap = typeof gsap !== 'undefined';
  const $  = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];

  const EMAIL  = 'vigneshmathavan72@gmail.com';
  const RESUME = 'https://drive.google.com/file/d/1qEQWZFeB4kqhSEeli-U86kwmDEi0Qqmx/view?usp=sharing';

  /* ── Toast ── */
  const toastEl = document.createElement('div');
  toastEl.className = 'toast';
  toastEl.setAttribute('role', 'status');
  document.body.appendChild(toastEl);
  let toastTimer;
  function toast(msg) {
    toastEl.textContent = msg;
    toastEl.classList.add('is-on');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toastEl.classList.remove('is-on'), 1800);
  }

  /* ── Live status: Chennai time ── */
  const timeEl = $('#localTime');
  if (timeEl) {
    const fmt = new Intl.DateTimeFormat('en-GB', { timeZone: 'Asia/Kolkata', hour: '2-digit', minute: '2-digit', hour12: false });
    const tick = () => { timeEl.textContent = fmt.format(new Date()); };
    tick();
    setInterval(tick, 20000);
  }

  /* ── Headline assembles letter by letter out of a blur ── */
  (function headline() {
    const h1 = $('.hero-copy h1');
    if (!h1 || !hasGsap || reduceMotion) return;
    h1.setAttribute('aria-label', h1.textContent.replace(/\s+/g, ' ').trim());
    const walker = document.createTreeWalker(h1, NodeFilter.SHOW_TEXT);
    const texts = [];
    while (walker.nextNode()) texts.push(walker.currentNode);
    texts.forEach(node => {
      if (!node.nodeValue.trim()) return;
      const frag = document.createDocumentFragment();
      node.nodeValue.split(/(\s+)/).forEach(part => {
        if (!part) return;
        if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(' ')); return; }
        const w = document.createElement('span');
        w.className = 'w';
        w.setAttribute('aria-hidden', 'true');
        [...part].forEach(ch => {
          const c = document.createElement('span');
          c.className = 'ch';
          c.textContent = ch;
          w.appendChild(c);
        });
        frag.appendChild(w);
      });
      node.parentNode.replaceChild(frag, node);
    });
    const chars = $$('.ch', h1);
    const rest  = $$('.hero-copy p, .hero-copy .btn');
    gsap.set(chars, { opacity: 0, y: 26, filter: 'blur(12px)' });
    gsap.set(rest,  { opacity: 0, y: 14 });
    gsap.timeline({ delay: 0.55 })
      .to(chars, { opacity: 1, y: 0, filter: 'blur(0px)', duration: 0.9, ease: 'power3.out', stagger: 0.032 })
      .to(rest,  { opacity: 1, y: 0, duration: 0.8, ease: 'power2.out', stagger: 0.12 }, '-=0.55')
      .add(() => gsap.set(chars.concat(rest), { clearProps: 'filter,transform' }));
  })();

  /* ── Pointer: 3D letter leans in, glows drift ── */
  if (finePointer && !reduceMotion) {
    const ptr = window.__heroPtr = { x: 0, y: 0 };
    const glows = hasGsap ? [
      ['.home-glow', 34], ['.expertise-glow', 26], ['.footer-glow', 30],
    ].map(([sel, amt]) => {
      const el = $(sel);
      return el && { amt, x: gsap.quickTo(el, 'x', { duration: 1.4, ease: 'power3.out' }),
                          y: gsap.quickTo(el, 'y', { duration: 1.4, ease: 'power3.out' }) };
    }).filter(Boolean) : [];

    window.addEventListener('pointermove', e => {
      ptr.x = (e.clientX / innerWidth)  * 2 - 1;
      ptr.y = (e.clientY / innerHeight) * 2 - 1;
      glows.forEach(g => { g.x(ptr.x * g.amt); g.y(ptr.y * g.amt); });
    }, { passive: true });
    document.addEventListener('mouseleave', () => { ptr.x = ptr.y = 0; });
  }

  /* ── Magnetic controls ── */
  if (finePointer && !reduceMotion && hasGsap) {
    $$('.site-cta, .social-rail a, .hero-copy .btn, .about-body .btn, .expertise-list .btn, .footer-invitation svg, .dock button')
      .forEach(el => {
        const strength = el.matches('.social-rail a, .dock button') ? 0.38 : 0.26;
        const x = gsap.quickTo(el, 'x', { duration: 0.45, ease: 'power3.out' });
        const y = gsap.quickTo(el, 'y', { duration: 0.45, ease: 'power3.out' });
        const host = el.closest('a, button') || el;
        host.addEventListener('pointermove', e => {
          const r = el.getBoundingClientRect();
          x((e.clientX - (r.left + r.width / 2)) * strength);
          y((e.clientY - (r.top + r.height / 2)) * strength);
        }, { passive: true });
        host.addEventListener('pointerleave', () => {
          gsap.to(el, { x: 0, y: 0, duration: 0.9, ease: 'elastic.out(1, 0.45)', overwrite: true });
        });
      });
  }

  /* ── Work grid: the two columns of a pair drift at different speeds ── */
  if (hasGsap && typeof ScrollTrigger !== 'undefined' && !reduceMotion) {
    ScrollTrigger.matchMedia({
      '(min-width: 801px)': () => {
        $$('[data-layout^="pair"]').forEach(row => {
          const cards = $$('.project-card', row);
          if (cards.length < 2) return;
          const st = { trigger: row, start: 'top bottom', end: 'bottom top', scrub: 0.9 };
          gsap.fromTo(cards[0], { y: -24 }, { y: 24,  ease: 'none', scrollTrigger: st });
          gsap.fromTo(cards[1], { y: 56 },  { y: -56, ease: 'none', scrollTrigger: st });
        });
      },
    });
  }

  /* ── Custom cursor ── */
  if (finePointer) {
    const cur = document.createElement('div');
    cur.className = 'cursor is-hidden';
    cur.setAttribute('aria-hidden', 'true');
    cur.innerHTML = '<span></span>';
    document.body.appendChild(cur);
    const label = cur.firstChild;
    root.classList.add('has-cursor');

    let tx = -100, ty = -100, x = tx, y = ty, overM = false;
    window.addEventListener('pointermove', e => {
      if (e.pointerType === 'touch') return;
      tx = e.clientX; ty = e.clientY;
      cur.classList.remove('is-hidden');
      // the canvas fills the whole stage, so test against the letter itself
      const s = window.__heroScreen;
      const onM = !!(s && e.target.closest && e.target.closest('.hero-object.is-live')
                     && Math.hypot(e.clientX - s.x, e.clientY - s.y) < s.r);
      if (onM !== overM) {
        overM = onM;
        cur.classList.toggle('is-label', onM);
        label.textContent = onM ? 'Drag' : '';
      }
    }, { passive: true });
    document.addEventListener('mouseleave', () => cur.classList.add('is-hidden'));
    window.addEventListener('pointerdown', () => cur.classList.add('is-down'));
    window.addEventListener('pointerup',   () => cur.classList.remove('is-down'));

    (function loop() {
      const k = reduceMotion ? 1 : 0.22;
      x += (tx - x) * k; y += (ty - y) * k;
      cur.style.transform = `translate3d(${x}px, ${y}px, 0)`;
      requestAnimationFrame(loop);
    })();

    // what the cursor is over decides its shape
    document.addEventListener('pointerover', e => {
      const t = e.target;
      let mode = '', text = '';
      if (t.closest('.project-image'))                    mode = 'is-gone';      // the "View" pill takes over
      else if (t.closest('.footer-signature'))          { mode = 'is-label'; text = 'Top'; }
      else if (t.closest('.footer-email'))              { mode = 'is-label'; text = 'Mail'; }
      else if (t.closest('input, textarea'))              mode = 'is-text';
      else if (t.closest('a, button, [role="button"]'))   mode = 'is-link';
      cur.classList.remove('is-gone', 'is-label', 'is-link', 'is-text');
      if (mode) cur.classList.add(mode);
      label.textContent = text;
    }, { passive: true });
  }

  /* ── Sound: synthesised, off until asked for ── */
  const sound = (() => {
    let ctx = null, on = false;
    try { on = localStorage.getItem('sound') === 'on'; } catch (e) {}
    const ensure = () => {
      if (!ctx) { const AC = window.AudioContext || window.webkitAudioContext; if (AC) ctx = new AC(); }
      if (ctx && ctx.state === 'suspended') ctx.resume();
      return ctx;
    };
    let lastTick = 0;
    function tick(freq = 1500) {
      if (!on) return;
      const now = performance.now();
      if (now - lastTick < 70) return;
      lastTick = now;
      const c = ensure(); if (!c) return;
      const o = c.createOscillator(), g = c.createGain(), t = c.currentTime;
      o.type = 'sine'; o.frequency.setValueAtTime(freq, t);
      o.frequency.exponentialRampToValueAtTime(freq * 0.6, t + 0.05);
      g.gain.setValueAtTime(0.0001, t);
      g.gain.exponentialRampToValueAtTime(0.035, t + 0.006);
      g.gain.exponentialRampToValueAtTime(0.0001, t + 0.07);
      o.connect(g).connect(c.destination);
      o.start(t); o.stop(t + 0.08);
    }
    function whoosh() {
      if (!on) return;
      const c = ensure(); if (!c) return;
      const len = c.sampleRate * 0.7, buf = c.createBuffer(1, len, c.sampleRate), d = buf.getChannelData(0);
      for (let i = 0; i < len; i++) d[i] = Math.random() * 2 - 1;
      const src = c.createBufferSource(), f = c.createBiquadFilter(), g = c.createGain(), t = c.currentTime;
      src.buffer = buf;
      f.type = 'bandpass'; f.Q.value = 0.9;
      f.frequency.setValueAtTime(260, t);
      f.frequency.exponentialRampToValueAtTime(2400, t + 0.42);
      f.frequency.exponentialRampToValueAtTime(500, t + 0.7);
      g.gain.setValueAtTime(0.0001, t);
      g.gain.exponentialRampToValueAtTime(0.09, t + 0.22);
      g.gain.exponentialRampToValueAtTime(0.0001, t + 0.7);
      src.connect(f).connect(g).connect(c.destination);
      src.start(t);
    }
    return {
      tick, whoosh,
      get on() { return on; },
      set(v) { on = v; try { localStorage.setItem('sound', v ? 'on' : 'off'); } catch (e) {} if (v) { ensure(); tick(1800); } },
    };
  })();

  document.addEventListener('pointerover', e => {
    const el = e.target.closest('a, button');
    if (el && !el.contains(e.relatedTarget)) sound.tick();
  }, { passive: true });
  // the page transition announces itself
  new MutationObserver(() => { if (root.classList.contains('pt-leave')) sound.whoosh(); })
    .observe(root, { attributes: true, attributeFilter: ['class'] });

  /* ── Dock: sound toggle + palette hint ── */
  const dock = document.createElement('div');
  dock.className = 'dock';
  dock.innerHTML =
    '<button type="button" class="dock-sound" aria-pressed="false"><span class="bars" aria-hidden="true"><i></i><i></i><i></i></span><span class="dock-label">Sound off</span></button>' +
    '<button type="button" class="dock-kbar" aria-label="Open command palette"><kbd>Ctrl</kbd><kbd>K</kbd></button>';
  document.body.appendChild(dock);
  // step aside for the footer's bottom row, which the dock would otherwise cover
  const footBottom = $('.footer-bottom');
  if (footBottom && 'IntersectionObserver' in window) {
    new IntersectionObserver(es => dock.classList.toggle('is-hidden', es[0].isIntersecting)).observe(footBottom);
  }
  const soundBtn = $('.dock-sound', dock);
  const paintSound = () => {
    soundBtn.setAttribute('aria-pressed', String(sound.on));
    soundBtn.classList.toggle('is-on', sound.on);
    $('.dock-label', soundBtn).textContent = sound.on ? 'Sound on' : 'Sound off';
  };
  paintSound();
  soundBtn.addEventListener('click', () => { sound.set(!sound.on); paintSound(); });

  /* ── Command palette ── */
  const goSection = id => { const a = $(`.site-nav a[href="#${id}"]`); if (a) a.click(); };
  const goProject = href => { const a = $(`.project-card[href="${href}"]`); if (a) a.click(); else location.href = href; };
  const open = url => window.open(url, '_blank', 'noopener');

  const commands = [
    { k: 'Go to', t: 'Work',     run: () => goSection('work') },
    { k: 'Go to', t: 'About',    run: () => goSection('about') },
    { k: 'Go to', t: 'Approach', run: () => goSection('approach') },
    { k: 'Go to', t: 'Contact',  run: () => goSection('contact') },
    { k: 'Go to', t: 'Top of page', run: () => { const a = $('.site-logo'); if (a) a.click(); } },
    ...$$('.projects .project-card').map(a => ({
      k: 'Project', t: $('h3', a).textContent.trim(), run: () => goProject(a.getAttribute('href')),
    })),
    { k: 'Action', t: 'Copy email address', run: () => {
        (navigator.clipboard ? navigator.clipboard.writeText(EMAIL) : Promise.reject())
          .then(() => toast('Email copied'), () => toast(EMAIL));
      } },
    { k: 'Action', t: 'Open resume',   run: () => open(RESUME) },
    { k: 'Action', t: 'Open LinkedIn', run: () => open('https://linkedin.com/in/vigneshmathavan') },
    { k: 'Action', t: 'Open GitHub',   run: () => open('https://github.com/VigneshMathavan') },
    { k: 'Action', t: 'Toggle sound',  run: () => { sound.set(!sound.on); paintSound(); toast(sound.on ? 'Sound on' : 'Sound off'); } },
    { k: 'Action', t: 'Spin the M',    run: () => { const a = $('.site-logo'); if (a) a.click(); setTimeout(() => window.__hero && window.__hero.spin(1.6), 1500); } },
  ];

  const kbar = document.createElement('div');
  kbar.className = 'kbar';
  kbar.hidden = true;
  kbar.innerHTML =
    '<div class="kbar-panel" role="dialog" aria-modal="true" aria-label="Command palette">' +
      '<input class="kbar-input" type="text" placeholder="Jump to a section, project or action…" aria-label="Search commands" autocomplete="off" spellcheck="false" />' +
      '<ul class="kbar-list" role="listbox"></ul>' +
      '<p class="kbar-foot"><span><kbd>↑</kbd><kbd>↓</kbd> move</span><span><kbd>Enter</kbd> run</span><span><kbd>Esc</kbd> close</span></p>' +
    '</div>';
  document.body.appendChild(kbar);
  const kInput = $('.kbar-input', kbar), kList = $('.kbar-list', kbar);
  let shown = [], active = 0, lastFocus = null;

  function renderList() {
    const q = kInput.value.trim().toLowerCase();
    shown = commands.filter(c => !q || (c.t + ' ' + c.k).toLowerCase().includes(q));
    active = Math.min(active, Math.max(0, shown.length - 1));
    kList.innerHTML = shown.length
      ? shown.map((c, i) => `<li role="option" data-i="${i}" aria-selected="${i === active}" class="${i === active ? 'is-active' : ''}"><span>${c.t}</span><em>${c.k}</em></li>`).join('')
      : '<li class="kbar-empty">Nothing matches that.</li>';
    const el = kList.querySelector('.is-active');
    if (el) el.scrollIntoView({ block: 'nearest' });
  }
  function openKbar() {
    if (!kbar.hidden) return;
    lastFocus = document.activeElement;
    kbar.hidden = false;
    kInput.value = ''; active = 0; renderList();
    requestAnimationFrame(() => { kbar.classList.add('is-open'); kInput.focus(); });
  }
  function closeKbar() {
    if (kbar.hidden) return;
    kbar.classList.remove('is-open');
    kbar.hidden = true;
    if (lastFocus && lastFocus.focus) lastFocus.focus({ preventScroll: true });
  }
  function runActive() {
    const c = shown[active];
    if (!c) return;
    closeKbar();
    c.run();
  }
  kInput.addEventListener('input', () => { active = 0; renderList(); });
  kInput.addEventListener('keydown', e => {
    if (e.key === 'ArrowDown')    { e.preventDefault(); active = (active + 1) % Math.max(1, shown.length); renderList(); }
    else if (e.key === 'ArrowUp') { e.preventDefault(); active = (active - 1 + shown.length) % Math.max(1, shown.length); renderList(); }
    else if (e.key === 'Enter')   { e.preventDefault(); runActive(); }
    else if (e.key === 'Tab')     { e.preventDefault(); }     // focus stays in the palette
  });
  kList.addEventListener('pointermove', e => {
    const li = e.target.closest('li[data-i]');
    if (li && +li.dataset.i !== active) { active = +li.dataset.i; renderList(); }
  });
  kList.addEventListener('click', e => {
    const li = e.target.closest('li[data-i]');
    if (li) { active = +li.dataset.i; runActive(); }
  });
  kbar.addEventListener('pointerdown', e => { if (e.target === kbar) closeKbar(); });
  $('.dock-kbar', dock).addEventListener('click', openKbar);

  /* ── Keys: Ctrl/Cmd+K, Esc, and the easter egg ── */
  let typed = '';
  document.addEventListener('keydown', e => {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {
      e.preventDefault();
      kbar.hidden ? openKbar() : closeKbar();
      return;
    }
    if (e.key === 'Escape') { closeKbar(); return; }
    if (!kbar.hidden || e.ctrlKey || e.metaKey || e.altKey) return;
    if (e.target.closest && e.target.closest('input, textarea, [contenteditable]')) return;

    // type "maddy" anywhere: the M spins white-hot and the site's accent turns gold for a moment
    if (e.key.length === 1) {
      typed = (typed + e.key.toLowerCase()).slice(-5);
      if (typed === 'maddy') {
        typed = '';
        if (window.__hero) {
          window.__hero.spin(2.2);
          window.__hero.tint(0xffffff);   // white-hot; gold reads muddy under the blue studio lights
          setTimeout(() => window.__hero.tint(null), 3200);
        }
        root.classList.add('egg');
        setTimeout(() => root.classList.remove('egg'), 3200);
        sound.tick(2200);
        toast('MaDDy mode');
      }
    }
  });
})();
