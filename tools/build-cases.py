#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build-cases.py — generate the case-study pages and the homepage work grid.

    python tools/build-cases.py

Reads tools/cases.py and writes:
  work/<slug>.html          one page per case study
  index.html                the block between <!-- work:start --> and <!-- work:end -->

Content lives in cases.py; this file is only the template.
"""
import os, re, sys
from html import escape as e

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cases import CASES, FLAGSHIP
from research import PAGES, RESEARCH

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pad = lambda n: str(n).zfill(2)
N = len(CASES)

ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><use href="#arrow-ne"/></svg>'

# the logo outline, taken from the homepage so there is one source for it
_home = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
SYMBOLS = re.search(r'<symbol id="vm-mark".*?</symbol>', _home, re.S).group(0)

TILES = ''.join(
    '<div class="transition-tile" style="--d:%d"><span class="t-accent"></span><span class="t-surface"></span></div>'
    % int(abs(i - 6.5) - 0.5) for i in range(14))


def section(num, label, body, cls=''):
    return f'''
    <section class="case-sec {cls}">
      <p class="eyebrow" data-reveal>{pad(num)} / {e(label)}</p>
      <div class="case-body">{body}</div>
    </section>'''


def stage(num, sid, title, note):
    return f"""
    <div class="case-stage" id="{sid}">
      <p class="eyebrow" data-reveal>Stage {num} of 3</p>
      <h2 data-reveal>{title}</h2>
      <p data-reveal>{e(note)}</p>
    </div>"""


def metric_state(r):
    low = r.lower()
    if low.startswith(('not measured', 'still open', 'none so far', 'not proven', 'not met')):
        return 'is-open'                      # no evidence yet
    if 'by design' in low or low.startswith('enforced'):
        return 'is-design'                    # built in, but not a measurement
    return 'is-done'                          # a measured result


def phase_state(s):
    low = s.lower()
    if low.startswith(('shipped', 'done', 'built', 'running', 'all ', 'settled')):
        return 'is-done'
    if low.startswith(('still open', 'planned', 'not built', 'buttons')):
        return 'is-open'
    return 'is-design'                        # deferred or left out on purpose


def shell(title, desc, body):
    return f'''<!DOCTYPE html>
<html lang="en" class="pt-enter">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{e(title)} — Vignesh Mathavan</title>
  <meta name="description" content="{e(desc)}" />
  <meta name="theme-color" content="#000000" />
  <link rel="icon" href="../favicon.svg" type="image/svg+xml" />
  <link rel="icon" href="../assets/icon-32.png" sizes="32x32" type="image/png" />
  <link rel="alternate icon" href="../favicon.ico" sizes="any" />
  <link rel="apple-touch-icon" href="../assets/icon-180.png" />
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="Vignesh Mathavan" />
  <meta property="og:title" content="{e(title)} — Vignesh Mathavan" />
  <meta property="og:description" content="{e(desc)}" />
  <meta property="og:image" content="https://vigneshmathavan.github.io/Portfolio/assets/share.png" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:image" content="https://vigneshmathavan.github.io/Portfolio/assets/share.png" />
  <link rel="preconnect" href="https://api.fontshare.com" crossorigin />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://api.fontshare.com/v2/css?f[]=satoshi@400,500,700&display=swap" rel="stylesheet" />
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@1,400;1,500&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="../site.css" />
  <link rel="stylesheet" href="case.css" />
</head>
<body class="case-page">

  <a href="#case" class="skip-link">Skip to case study</a>

  <div class="page-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
  <div class="grain" aria-hidden="true"></div>
  <div class="page-transition" aria-hidden="true">
    <div class="transition-tiles">{TILES}</div>
    <svg class="transition-brand" viewBox="0 0 32 20" aria-hidden="true"><use href="#vm-mark" /></svg>
  </div>
  <svg width="0" height="0" style="position:absolute" aria-hidden="true">
    {SYMBOLS}
    <symbol id="arrow-ne" viewBox="0 0 24 24"><path d="M6 18 18 6M8 6h10v10" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="square" /></symbol>
  </svg>

  <header class="site-header">
    <a href="../index.html" class="site-logo" aria-label="Vignesh Mathavan, home"><svg viewBox="0 0 32 20" aria-hidden="true"><use href="#vm-mark" /></svg></a>
    <nav class="site-nav" aria-label="Main navigation">
      <a href="../index.html#work" data-roll>Work</a>
      <a href="../index.html#about" data-roll>About</a>
      <a href="../index.html#approach" data-roll>Approach</a>
      <a href="../index.html#contact" data-roll>Contact</a>
    </nav>
    <a href="../index.html#contact" class="btn btn--blue site-cta"><span data-roll>Get in touch</span></a>
  </header>

  <a class="resume-fab resume-fab--solo" href="../assets/Vignesh_Mathavan_Resume.pdf" download aria-label="Download resume (PDF)">
    <svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="square" d="M12 4v11M7 11l5 5 5-5M5 20h14"/></svg>
    <span>Resume</span>
  </a>

  <main id="case" tabindex="-1">
{body}  </main>

  <footer class="site-footer case-footer">
    <div class="footer-glow glow" aria-hidden="true"></div>
    <a class="footer-invitation" data-reveal href="mailto:vigneshmathavan72@gmail.com">
      <h2><span>Have something</span> <em>in mind?</em></h2>
      {ARROW}
    </a>
    <div class="footer-bottom">
      <p>© 2026 Vignesh Mathavan</p>
      <nav aria-label="Social links">
        <a href="https://linkedin.com/in/vigneshmathavan" target="_blank" rel="noopener"><span data-roll>LinkedIn</span>{ARROW}</a>
        <a href="https://github.com/VigneshMathavan" target="_blank" rel="noopener"><span data-roll>GitHub</span>{ARROW}</a>
        <a href="../assets/Vignesh_Mathavan_Resume.pdf" download><span data-roll>Resume</span><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="square" d="M12 4v11M7 11l5 5 5-5M5 20h14"/></svg></a>
      </nav>
      <p class="footer-meta">Chennai, India</p>
    </div>
  </footer>

  <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/lenis@1.1.14/dist/lenis.min.js"></script>
  <script src="../site.js"></script>
</body>
</html>
'''


def blocks(items):
    li = lambda xs: ''.join(f'<li>{e(x)}</li>' for x in xs)
    out = []
    for b in items:
        k = b[0]
        if k == 'p':
            out.append(f'<p class="case-after" data-reveal>{e(b[1])}</p>')
        elif k == 'lead':
            out.append(f'<p class="positioning" data-reveal>{e(b[1])}</p>')
        elif k == 'list':
            out.append(f'<ol class="jobs" data-reveal>{li(b[1])}</ol>')
        elif k == 'checks':
            out.append(f'<ul class="built built--one" data-reveal>{li(b[1])}</ul>')
        elif k == 'risks':
            out.append(f'<ul class="risks" data-reveal>{li(b[1])}</ul>')
        elif k == 'alts':
            out.append('<dl class="alts" data-reveal>%s</dl>' % ''.join(
                f'<div><dt>{e(t)}</dt><dd>{e(d)}</dd></div>' for t, d in b[1]))
        elif k == 'cards':
            out.append('<div class="decisions">%s</div>' % ''.join(
                f'<article data-reveal><h3>{e(t)}</h3><p>{e(d)}</p></article>' for t, d in b[1]))
        elif k == 'table':
            head = ''.join(f'<th scope="col">{e(h)}</th>' for h in b[1])
            rows = ''.join(
                '<tr%s><th scope="row">%s</th>%s</tr>' % (
                    ' class="is-total"' if r[0] == 'Total' else '', e(r[0]),
                    ''.join(f'<td>{e(c)}</td>' for c in r[1:]))
                for r in b[2])
            out.append(f'<div class="metrics-wrap" data-reveal><table class="metrics metrics--data" style="--cols:{len(b[1])}">'
                       f'<thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>')
        elif k == 'sub':
            out.append(f'<h3 class="case-sub" data-reveal>{e(b[1])}</h3>')
        elif k == 'note':
            out.append(f'<p class="case-note" data-reveal><b>{e(b[1])}</b> {e(b[2])}</p>')
    return '\n        '.join(out)


def research_page(r, i):
    P = len(PAGES)
    prev_r, next_r = PAGES[i - 1], PAGES[(i + 1) % P]
    meta = ''.join(f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k, v in r['meta'])
    t1, t2 = r['title']
    figs = ''
    if r.get('figures'):
        figs = f"""
      <ul class="stats-grid case-figs" style="--cols:{len(r['figures'])}" data-reveal>
        {''.join(f'<li><strong>{e(v)}</strong><span>{e(l)}</span></li>' for v, l in r['figures'])}
      </ul>"""
    secs = [
        section(n + 1, label, f"""
        <h2 data-reveal><span>{e(h[0])}</span> <em>{e(h[1])}</em></h2>
        {blocks(items)}""")
        for n, (label, h, items) in enumerate(r['sections'])]
    body = f"""    <section class="case-hero">
      <div class="case-glow glow" aria-hidden="true"></div>
      <p class="eyebrow" data-reveal>Research {pad(i + 1)} / {pad(P)} · {e(r['kind'])} · {e(r['year'])}</p>
      <h1 data-reveal><span>{e(t1)}</span> <em>{e(t2)}</em></h1>
      <p class="case-summary" data-reveal>{e(r['summary'])}</p>
      <dl class="case-meta" data-reveal>{meta}</dl>{figs}
    </section>
{''.join(secs)}

    <nav class="case-nav" aria-label="More research">
      <a href="{prev_r['slug']}.html"><span class="eyebrow">Previous</span><strong>{e(prev_r['name'])}</strong></a>
      <a href="../index.html#work" class="case-nav-all"><span class="eyebrow">All work</span><strong>Back to the list</strong></a>
      <a href="{next_r['slug']}.html"><span class="eyebrow">Next</span><strong>{e(next_r['name'])} {ARROW}</strong></a>
    </nav>
"""
    return shell(r['name'], r['summary'], body)


def page(c, i):
    prev_c, next_c = CASES[i - 1], CASES[(i + 1) % N]
    p, pos, L = c['problem'], c['positioning'], c['launch']
    n = 0
    out = []
    li = lambda items: ''.join(f'<li>{e(x)}</li>' for x in items)

    def add(label, body, cls=''):
        nonlocal n
        n += 1
        out.append(section(n, label, body, cls))

    # ───────────── Stage 1: before launch ─────────────
    out.append(stage(1, 'before', '<span>Before</span> <em>launch.</em>',
                     'Understanding the problem, choosing what to build, and deciding how success would be judged.'))

    but = li(p['but'])
    add('The problem', f"""
        <h2 data-reveal><span>Who has the problem,</span> <em>and why.</em></h2>
        <dl class="frame" data-reveal>
          <div><dt>I am</dt><dd>{e(p['iam'])}</dd></div>
          <div><dt>Trying to</dt><dd>{e(p['trying'])}</dd></div>
          <div><dt>But</dt><dd><ul>{but}</ul></dd></div>
          <div><dt>Because</dt><dd>{e(p['because'])}</dd></div>
        </dl>""")

    add('Discovery', f"""
        <h2 data-reveal><span>What I found</span> <em>before designing.</em></h2>
        <ol class="jobs" data-reveal>{li(c['discovery'])}</ol>
        <p class="case-note" data-reveal><b>How I know.</b> {e(p['evidence'])}</p>
        <h3 class="case-sub" data-reveal>What they could use instead</h3>
        <dl class="alts" data-reveal>{''.join(f'<div><dt>{e(a)}</dt><dd>{e(w)}</dd></div>' for a, w in c['alternatives'])}</dl>""")

    add('Jobs to be done', f"""
        <h2 data-reveal><span>What they are</span> <em>hiring it to do.</em></h2>
        <ol class="jobs" data-reveal>{li(c['jobs'])}</ol>""")

    add('Positioning', f"""
        <p class="positioning" data-reveal>
          For <b>{e(pos['for'])}</b> who need <b>{e(pos['need'])}</b>,
          {e(c['name'])} is <b>{e(pos['category'])}</b> that {e(pos['benefit'])}.
          Unlike {e(pos['unlike'])}, {e(pos['differ'])}.
        </p>""")

    phases = ''.join(
        f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td><td class="{phase_state(s)}">{e(s)}</td></tr>'
        for a, b, s in c['phases'])
    add('Scope and phasing', f"""
        <h2 data-reveal><span>What came first,</span> <em>and what waited.</em></h2>
        <div class="metrics-wrap" data-reveal>
          <table class="metrics">
            <thead><tr><th scope="col">Phase</th><th scope="col">Scope</th><th scope="col">Status</th></tr></thead>
            <tbody>{phases}</tbody>
          </table>
        </div>
        <h3 class="case-sub" data-reveal>Left out on purpose</h3>
        <ul class="out" data-reveal>{li(c['out'])}</ul>""")

    stories = ''.join(
        f'<article data-reveal><p>As <b>{e(who)}</b>, I want <b>{e(want)}</b>, so that {e(so)}.</p>'
        f'<p class="accept"><span>Accepted when</span>{e(acc)}</p></article>'
        for who, want, so, acc in c['stories'])
    add('Requirements', f"""
        <h2 data-reveal><span>The stories</span> <em>it had to satisfy.</em></h2>
        <div class="stories">{stories}</div>""")

    add('Decisions and trade-offs', f"""
        <h2 data-reveal><span>What I chose,</span> <em>and what it cost.</em></h2>
        <div class="decisions">{''.join(f'<article data-reveal><h3>{e(d)}</h3><p>{e(w)}</p></article>' for d, w in c['decisions'])}</div>""")

    targets = ''.join(f'<tr><th scope="row">{e(m)}</th><td>{e(g)}</td></tr>' for m, g, _ in c['metrics'])
    add('Success metrics', f"""
        <h2 data-reveal><span>How I would know</span> <em>it worked.</em></h2>
        <p class="case-note" data-reveal><b>North star.</b> {e(c['northstar'])}</p>
        <div class="metrics-wrap" data-reveal>
          <table class="metrics">
            <thead><tr><th scope="col">Metric</th><th scope="col">What good looks like</th></tr></thead>
            <tbody>{targets}</tbody>
          </table>
        </div>""")

    # ───────────── Stage 2: launch ─────────────
    out.append(stage(2, 'launch', '<span>The</span> <em>launch.</em>',
                     'What shipped, how it was rolled out, and what had to be true first.'))

    add('What I built', f"""
        <h2 data-reveal><span>The product,</span> <em>as built.</em></h2>
        <ul class="built" data-reveal>{li(c['built'])}</ul>""")

    add('Tech stack', f"""
        <h2 data-reveal><span>What it is</span> <em>built with.</em></h2>
        <dl class="alts stack" data-reveal>{''.join(f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k, v in c['stack'])}</dl>""")

    add('Rollout and readiness', f"""
        <p class="launch-status" data-reveal><span>Status</span>{e(L['status'])}</p>
        <p class="case-after" data-reveal>{e(L['rollout'])}</p>
        <h3 class="case-sub" data-reveal>Readiness checklist</h3>
        <ul class="checklist" data-reveal>{''.join(f'<li class="{"is-todo" if x.startswith("Still to do") else ""}">{e(x)}</li>' for x in L['readiness'])}</ul>""")

    # ───────────── Stage 3: after launch ─────────────
    out.append(stage(3, 'after', '<span>After</span> <em>launch.</em>',
                     'Results against the metrics, what changed, what is still unknown, and what comes next.'))

    rows = ''.join(
        f'<tr><th scope="row">{e(m)}</th><td class="{metric_state(r)}">{e(r)}</td></tr>'
        for m, _, r in c['metrics'])
    after = f'<p class="case-after" data-reveal>{e(c["after"])}</p>' if c['after'] else ''
    add('Results', f"""
        <h2 data-reveal><span>What the metrics</span> <em>say so far.</em></h2>
        <div class="metrics-wrap" data-reveal>
          <table class="metrics">
            <thead><tr><th scope="col">Metric</th><th scope="col">Result so far</th></tr></thead>
            <tbody>{rows}</tbody>
          </table>
        </div>
        <p class="metrics-key" data-reveal><span class="k-done">Measured</span><span class="k-design">Built in, not measured</span><span class="k-open">No evidence yet</span></p>{after}""")

    changes = (f'<ul class="built built--one" data-reveal>{li(c["changes"])}</ul>' if c['changes']
               else '<p class="case-after" data-reveal>Nothing to report yet: there has been no launch to learn from.</p>')
    add('Since launch', f"""
        <h2 data-reveal><span>What changed,</span> <em>and what I heard.</em></h2>
        {changes}
        <h3 class="case-sub" data-reveal>Feedback</h3>
        <p class="case-after" data-reveal>{e(c['feedback'])}</p>""")

    add('Risks and lessons', f"""
        <h2 data-reveal><span>What could still</span> <em>be wrong.</em></h2>
        <ul class="risks" data-reveal>{li(c['risks'])}</ul>
        <h3 class="case-sub" data-reveal>What I took from it</h3>
        <ul class="learned" data-reveal>{''.join(f'<li><em>{e(l)}</em></li>' for l in c['learned'])}</ul>""")

    next_label = 'From the product backlog' if c['next_kind'] == 'backlog' else 'Proposed next steps'
    add('What is next', f"""
        <h2 data-reveal><span>Where it goes</span> <em>from here.</em></h2>
        <h3 class="case-sub case-sub--first" data-reveal>{next_label}</h3>
        <ol class="jobs" data-reveal>{li(c['next'])}</ol>
        <p class="case-note" data-reveal><b>Sources.</b> {e(c['sources'])}</p>""")

    figs = ''
    if c['figures']:
        figs = f'''
    <ul class="stats-grid case-figs" style="--cols:{len(c['figures'])}" data-reveal>
      {''.join(f'<li><strong>{e(v)}</strong><span>{e(l)}</span></li>' for v, l in c['figures'])}
    </ul>'''

    logo = ''
    if c['logo']:
        logo = f'      <img class="case-logo" data-reveal src="../assets/logos/{c["logo"][0]}" alt="{e(c["logo"][1])} logo" />'
    shots = ''
    if c['shots']:
        def fig(k, f, sw, sh, cap):
            what, _, note = cap.partition('. ')            # first sentence names the screen
            cls = ('is-tall ' if sh > sw * 0.9 else '') + ('is-offset' if k % 2 else '')
            return (f'<figure data-reveal class="{cls.strip()}">'
                    f'<div class="shot-frame"><div class="shot-bar"><i></i><i></i><i></i><span>{e(c["name"])}</span><b>{pad(k + 1)} / {pad(len(c["shots"]))}</b></div>'
                    f'<img src="../assets/shots/{f}" width="{sw}" height="{sh}" loading="lazy" alt="{e(cap)}" /></div>'
                    f'<figcaption><strong>{e(what.rstrip("."))}.</strong> {e(note)}</figcaption></figure>')
        figs_html = ''.join(fig(k, *sh) for k, sh in enumerate(c['shots']))
        shots = f"""
    <section class="case-shots" data-count="{len(c['shots'])}" aria-label="Product images">
      <p class="eyebrow" data-reveal>The product</p>{figs_html}
    </section>"""

    meta = ''.join(f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k, v in c['meta'])
    t1, t2 = c['title']

    body = f'''    <section class="case-hero">
      <div class="case-glow glow" aria-hidden="true"></div>
{logo}
      <p class="eyebrow" data-reveal>Case study {pad(i + 1)} / {pad(N)} · {e(c['kind'])}</p>
      <h1 data-reveal><span>{e(t1)}</span> <em>{e(t2)}</em></h1>
      <p class="case-summary" data-reveal>{e(c['summary'])}</p>
      <dl class="case-meta" data-reveal>{meta}</dl>{figs}
    </section>{shots}
    <nav class="stage-nav" aria-label="Stages of this case study" data-reveal>
      <a href="#before"><span>01</span>Before launch</a>
      <a href="#launch"><span>02</span>Launch</a>
      <a href="#after"><span>03</span>After launch</a>
    </nav>
{''.join(out)}

    <nav class="case-nav" aria-label="More case studies">
      <a href="{prev_c['slug']}.html"><span class="eyebrow">Previous</span><strong>{e(prev_c['name'])}</strong></a>
      <a href="../index.html#work" class="case-nav-all"><span class="eyebrow">All work</span><strong>Back to the list</strong></a>
      <a href="{next_c['slug']}.html"><span class="eyebrow">Next</span><strong>{e(next_c['name'])} {ARROW}</strong></a>
    </nav>
'''
    return shell(c['name'], c['summary'], body)


def card(c, i):
    big, small = c['poster']
    has_art = os.path.exists(os.path.join(ROOT, 'assets', 'art', c['slug'] + '.webp'))
    pshot = f'<img class="poster-art" src="assets/art/{c["slug"]}.webp" alt="" loading="lazy" />' if has_art else ''   # the brand's own logo, set as a clean plate
    plogo = f'<img class="poster-logo" src="assets/logos/{c["logo"][0]}" alt="" loading="lazy" />' if c['logo'] else ''
    return f'''        <a class="project-card" href="work/{c['slug']}.html" data-format="tile">
          <div class="project-image poster-panel{" has-art" if has_art else ""}" data-reveal data-interactive>
            {pshot}
            <ul class="project-tags">{''.join(f'<li>{e(t.strip())}</li>' for t in c['kind'].split('·'))}</ul>
            <span class="image-action" aria-hidden="true"><span class="image-action-arrow">{ARROW}</span><span class="image-action-label">View</span></span>
          </div>
          <div class="project-caption" data-reveal>
            <h3>{e(c['name'])} {ARROW}</h3>
            <span>{e(c['year'])}</span>
            <p class="project-stat"><b>{e(big)}</b> {e(small)}</p>
          </div>
        </a>'''


def work_block():
    def grid(cases, base):
        out, start = [], 0
        if len(cases) % 2:                  # odd count: lead with one full-width card
            out.append(f'      <div class="work-row work-row--feature">\n{card(cases[0], base)}\n      </div>')
            start = 1
        for i in range(start, len(cases), 2):
            pair = '\n'.join(card(c, base + i + k) for k, c in enumerate(cases[i:i + 2]))
            out.append(f'      <div class="work-row">\n{pair}\n      </div>')
        return out
    rows = grid(CASES[:FLAGSHIP], 0)
    rows.append('''      <div class="work-sub" data-reveal>
        <h3>Internal tool</h3>
        <p>Built to run Apex’s own client work. The page says what has and has not been measured.</p>
      </div>''')
    rows += grid(CASES[FLAGSHIP:], FLAGSHIP)
    research = '\n'.join(
        f'          <li><a href="{href}"><strong>{e(t)}</strong><span>{e(k)}</span><span>{e(y)}</span>{ARROW}</a></li>'
        for t, k, y, href in RESEARCH)
    return ('<!-- work:start (generated by tools/build-cases.py; edit tools/cases.py) -->\n'
            + '\n\n'.join(rows) + f'''

      <div class="research" data-reveal>
        <h3>Research and teardowns</h3>
        <ul>
{research}
        </ul>
      </div>
      <!-- work:end -->''')


def main():
    for i, c in enumerate(CASES):
        path = os.path.join(ROOT, 'work', c['slug'] + '.html')
        open(path, 'w', encoding='utf-8', newline='\n').write(page(c, i))
        print('wrote work/%s.html' % c['slug'])

    for i, r in enumerate(PAGES):
        path = os.path.join(ROOT, 'work', r['slug'] + '.html')
        open(path, 'w', encoding='utf-8', newline='\n').write(research_page(r, i))
        print('wrote work/%s.html' % r['slug'])

    idx = os.path.join(ROOT, 'index.html')
    s = open(idx, encoding='utf-8').read()
    if '<!-- work:start' in s:
        a = s.index('<!-- work:start'); b = s.index('<!-- work:end -->') + len('<!-- work:end -->')
    else:                                   # first run: replace the hand-written rows
        sec = s.index('<section class="projects')
        a = s.index('<div class="work-row', sec); b = s.index('</section>', a)
        b = s.rindex('</div>', a, b) + len('</div>')
    s = s[:a] + work_block() + s[b:]
    s = re.sub(r'Selected projects / 01 to \d+', 'Selected projects / 01 to %s' % pad(FLAGSHIP), s)
    open(idx, 'w', encoding='utf-8', newline='\n').write(s)
    print('updated index.html work grid (%d cases, %d research links)' % (N, len(RESEARCH)))


if __name__ == '__main__':
    main()
