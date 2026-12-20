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
from cases import CASES, RESEARCH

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


def page(c, i):
    prev_c, next_c = CASES[i - 1], CASES[(i + 1) % N]
    p, pos = c['problem'], c['positioning']
    n = 0
    out = []

    def add(label, body, cls=''):
        nonlocal n
        n += 1
        out.append(section(n, label, body, cls))

    # 1 — problem framing narrative
    but = ''.join(f'<li>{e(b)}</li>' for b in p['but'])
    add('The problem', f'''
        <h2 data-reveal><span>Who has the problem,</span> <em>and why.</em></h2>
        <dl class="frame" data-reveal>
          <div><dt>I am</dt><dd>{e(p['iam'])}</dd></div>
          <div><dt>Trying to</dt><dd>{e(p['trying'])}</dd></div>
          <div><dt>But</dt><dd><ul>{but}</ul></dd></div>
          <div><dt>Because</dt><dd>{e(p['because'])}</dd></div>
        </dl>
        <p class="case-note" data-reveal><b>How I know.</b> {e(p['evidence'])}</p>''')

    # 2 — jobs to be done
    add('Jobs to be done', f'''
        <h2 data-reveal><span>What they are</span> <em>hiring it to do.</em></h2>
        <ol class="jobs" data-reveal>{''.join(f'<li>{e(j)}</li>' for j in c['jobs'])}</ol>''')

    # 3 — positioning statement
    add('Positioning', f'''
        <p class="positioning" data-reveal>
          For <b>{e(pos['for'])}</b> who need <b>{e(pos['need'])}</b>,
          {e(c['name'])} is <b>{e(pos['category'])}</b> that {e(pos['benefit'])}.
          Unlike {e(pos['unlike'])}, {e(pos['differ'])}.
        </p>''')

    # 4 — solution
    add('What I built', f'''
        <h2 data-reveal><span>The product,</span> <em>as shipped.</em></h2>
        <ul class="built" data-reveal>{''.join(f'<li>{e(b)}</li>' for b in c['built'])}</ul>''')

    # 5 — decisions
    add('Decisions and trade-offs', f'''
        <h2 data-reveal><span>What I chose,</span> <em>and what it cost.</em></h2>
        <div class="decisions">{''.join(f'<article data-reveal><h3>{e(d)}</h3><p>{e(w)}</p></article>' for d, w in c['decisions'])}</div>
        <h3 class="case-sub" data-reveal>Left out on purpose</h3>
        <ul class="out" data-reveal>{''.join(f'<li>{e(o)}</li>' for o in c['out'])}</ul>''')

    # 6 — success metrics
    def state(r):
        low = r.lower()
        if low.startswith(('not measured', 'still open', 'none so far', 'not proven')):
            return 'is-open'                      # no evidence yet
        if 'by design' in low or low.startswith('enforced'):
            return 'is-design'                    # built in, but not a measurement
        return 'is-done'                          # a measured result

    rows = ''.join(
        f'<tr><th scope="row">{e(m)}</th><td>{e(g)}</td><td class="{state(r)}">{e(r)}</td></tr>'
        for m, g, r in c['metrics'])
    after = f'<p class="case-after" data-reveal>{e(c["after"])}</p>' if c['after'] else ''
    add('Success metrics', f'''
        <h2 data-reveal><span>How I would know</span> <em>it worked.</em></h2>
        <div class="metrics-wrap" data-reveal>
          <table class="metrics">
            <thead><tr><th scope="col">Metric</th><th scope="col">What good looks like</th><th scope="col">Result so far</th></tr></thead>
            <tbody>{rows}</tbody>
          </table>
        </div>
        <p class="metrics-key" data-reveal><span class="k-done">Measured</span><span class="k-design">Built in, not measured</span><span class="k-open">No evidence yet</span></p>{after}''')

    # 7 — risks and lessons
    add('Risks and lessons', f'''
        <h2 data-reveal><span>What could still</span> <em>be wrong.</em></h2>
        <ul class="risks" data-reveal>{''.join(f'<li>{e(r)}</li>' for r in c['risks'])}</ul>
        <h3 class="case-sub" data-reveal>What I took from it</h3>
        <ul class="learned" data-reveal>{''.join(f'<li><em>{e(l)}</em></li>' for l in c['learned'])}</ul>
        <p class="case-note" data-reveal><b>Sources.</b> {e(c['sources'])}</p>''')

    figs = ''
    if c['figures']:
        figs = f'''
    <ul class="stats-grid case-figs" style="--cols:{len(c['figures'])}" data-reveal>
      {''.join(f'<li><strong>{e(v)}</strong><span>{e(l)}</span></li>' for v, l in c['figures'])}
    </ul>'''

    meta = ''.join(f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k, v in c['meta'])
    t1, t2 = c['title']

    return f'''<!DOCTYPE html>
<html lang="en" class="pt-enter">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{e(c['name'])} — Vignesh Mathavan</title>
  <meta name="description" content="{e(c['summary'])}" />
  <meta name="theme-color" content="#000000" />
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

  <main id="case" tabindex="-1">
    <section class="case-hero">
      <div class="case-glow glow" aria-hidden="true"></div>
      <p class="eyebrow" data-reveal>Case study {pad(i + 1)} / {pad(N)} · {e(c['kind'])}</p>
      <h1 data-reveal><span>{e(t1)}</span> <em>{e(t2)}</em></h1>
      <p class="case-summary" data-reveal>{e(c['summary'])}</p>
      <dl class="case-meta" data-reveal>{meta}</dl>{figs}
    </section>
{''.join(out)}

    <nav class="case-nav" aria-label="More case studies">
      <a href="{prev_c['slug']}.html"><span class="eyebrow">Previous</span><strong>{e(prev_c['name'])}</strong></a>
      <a href="../index.html#work" class="case-nav-all"><span class="eyebrow">All work</span><strong>Back to the list</strong></a>
      <a href="{next_c['slug']}.html"><span class="eyebrow">Next</span><strong>{e(next_c['name'])} {ARROW}</strong></a>
    </nav>
  </main>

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


def card(c, i):
    big, small = c['poster']
    return f'''        <a class="project-card" href="work/{c['slug']}.html" data-format="tile">
          <div class="project-image poster-panel" data-reveal data-interactive>
            <div class="poster"><b>{e(big)}</b><span>{e(small)}</span></div>
            <ul class="project-tags">{''.join(f'<li>{e(t.strip())}</li>' for t in c['kind'].split('·'))}</ul>
            <span class="image-action" aria-hidden="true"><span class="image-action-arrow">{ARROW}</span><span class="image-action-label">View</span></span>
          </div>
          <div class="project-caption" data-reveal>
            <h3>{e(c['name'])} {ARROW}</h3>
            <span>{e(c['year'])}</span>
          </div>
        </a>'''


def work_block():
    rows = []
    for i in range(0, N, 2):
        pair = '\n'.join(card(c, i + k) for k, c in enumerate(CASES[i:i + 2]))
        rows.append(f'      <div class="work-row">\n{pair}\n      </div>')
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

    idx = os.path.join(ROOT, 'index.html')
    s = open(idx, encoding='utf-8').read()
    if '<!-- work:start' in s:
        a = s.index('<!-- work:start'); b = s.index('<!-- work:end -->') + len('<!-- work:end -->')
    else:                                   # first run: replace the hand-written rows
        sec = s.index('<section class="projects')
        a = s.index('<div class="work-row', sec); b = s.index('</section>', a)
        b = s.rindex('</div>', a, b) + len('</div>')
    s = s[:a] + work_block() + s[b:]
    s = re.sub(r'Selected projects / 01 to \d+', 'Selected projects / 01 to %s' % pad(N), s)
    open(idx, 'w', encoding='utf-8', newline='\n').write(s)
    print('updated index.html work grid (%d cases, %d research links)' % (N, len(RESEARCH)))


if __name__ == '__main__':
    main()
