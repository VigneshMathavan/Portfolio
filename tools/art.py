# -*- coding: utf-8 -*-
"""
art.py — one drawn illustration per project for the work cards.

Each is an original line drawing in the site's palette (hairlines, one cyan
accent), built from the idea of the product rather than a picture of it.
Canvas 800 x 600; the drawing keeps to the right so the card's headline
figure, bottom left, stays clear.
"""
import math

C = '#17c1fe'            # accent
L = 'rgba(255,255,255,0.26)'   # line
F = 'rgba(255,255,255,0.05)'   # faint fill
D = 'rgba(255,255,255,0.12)'   # dim line


def svg(body):
    return ('<svg class="poster-art" viewBox="0 0 800 600" preserveAspectRatio="xMaxYMid slice" aria-hidden="true" '
            f'fill="none" stroke-linecap="square">{body}</svg>')


def crosslens():
    # an aperture that opens onto a month of shoot dates
    cx, cy, r = 560, 290, 190
    blades = ''
    for k in range(7):
        a = math.radians(k * 360 / 7 - 90)
        b = math.radians(k * 360 / 7 - 90 + 112)
        blades += (f'<path d="M{cx + r * math.cos(a):.1f} {cy + r * math.sin(a):.1f} '
                   f'L{cx + 78 * math.cos(b):.1f} {cy + 78 * math.sin(b):.1f}" stroke="{L}"/>')
    days = ''
    for i in range(35):
        x, y = 468 + (i % 7) * 31, 212 + (i // 7) * 31
        on = i in (9, 17, 18, 26)
        days += f'<rect x="{x}" y="{y}" width="22" height="22" stroke="{C if on else D}" fill="{C if i == 17 else "none"}" fill-opacity="0.9"/>'
    return svg(f'<circle cx="{cx}" cy="{cy}" r="{r}" stroke="{L}"/><circle cx="{cx}" cy="{cy}" r="{r + 26}" stroke="{D}" stroke-dasharray="2 9"/>'
               f'{blades}<g>{days}</g>')


def zoro():
    # five stations, each a clock running down
    out = ''
    for k, frac in enumerate((0.82, 0.35, 0.6, 0.12, 0.93)):
        cx, cy, r = 410 + (k % 3) * 150 + (75 if k > 2 else 0), 200 + (k // 3) * 170, 56
        circ = 2 * math.pi * r
        out += (f'<circle cx="{cx}" cy="{cy}" r="{r}" stroke="{D}" stroke-width="6"/>'
                f'<circle cx="{cx}" cy="{cy}" r="{r}" stroke="{C if k != 3 else "#f0b34a"}" stroke-width="6" stroke-linecap="butt" '
                f'stroke-dasharray="{circ * frac:.1f} {circ:.1f}" transform="rotate(-90 {cx} {cy})"/>'
                f'<path d="M{cx} {cy} V{cy - 30} M{cx} {cy} H{cx + 20}" stroke="{L}" stroke-width="2"/>'
                f'<text x="{cx}" y="{cy + r + 26}" text-anchor="middle" font-size="13" letter-spacing="2" fill="rgba(255,255,255,0.45)" stroke="none">'
                f'{"SIM" if k == 4 else "PS5 · 0" + str(k + 1)}</text>')
    return svg(out)


def quantedge():
    # candles, with the exit drawn before the entry: a stop below, a target above
    data = [(0, 40, 22, 1), (1, 26, 30, -1), (2, 44, 26, 1), (3, 60, 20, 1), (4, 52, 34, -1), (5, 30, 28, -1),
            (6, 48, 24, 1), (7, 70, 30, 1), (8, 92, 22, 1), (9, 84, 26, -1), (10, 104, 28, 1), (11, 128, 24, 1)]
    out = ''
    for i, mid, h, up in data:
        x, y = 372 + i * 33, 420 - mid * 2
        col = C if up > 0 else 'rgba(255,255,255,0.4)'
        out += (f'<path d="M{x + 8} {y - h - 14} V{y + h + 14}" stroke="{col}"/>'
                f'<rect x="{x}" y="{y - h}" width="16" height="{h * 2}" stroke="{col}" fill="{col if up > 0 else "none"}" fill-opacity="0.85"/>')
    return svg(f'<path d="M352 150 H770" stroke="{C}" stroke-dasharray="3 7"/><path d="M352 392 H770" stroke="#f0b34a" stroke-dasharray="3 7"/>'
               f'<text x="770" y="140" text-anchor="end" font-size="13" letter-spacing="2" fill="{C}" stroke="none">TARGET</text>'
               f'<text x="770" y="414" text-anchor="end" font-size="13" letter-spacing="2" fill="#f0b34a" stroke="none">STOP</text>{out}'
               f'<circle cx="578" cy="300" r="7" fill="#fff" stroke="none"/><path d="M578 300 V470" stroke="{D}"/>')


def kadhaisolai_studio():
    # a narration waveform, cut into chapters, the last one confirmed on disk
    bars = ''
    for i in range(64):
        h = 16 + 86 * abs(math.sin(i * 0.47) * math.cos(i * 0.19 + 1)) + (10 if i % 5 == 0 else 0)
        x = 330 + i * 7
        done = i < 46
        bars += f'<path d="M{x} {300 - h / 2:.1f} V{300 + h / 2:.1f}" stroke="{C if done else D}" stroke-width="3"/>'
    marks = ''.join(f'<path d="M{x} 190 V410" stroke="{L}" stroke-dasharray="2 6"/>'
                    f'<text x="{x + 6}" y="204" font-size="12" letter-spacing="2" fill="rgba(255,255,255,0.45)" stroke="none">CH {n}</text>'
                    for x, n in ((330, 12), (470, 13), (652, 14)))
    return svg(f'{bars}{marks}<circle cx="700" cy="446" r="20" stroke="{C}"/><path d="M691 446 l6 7 l12 -14" stroke="{C}" stroke-width="2"/>'
               f'<text x="672" y="451" text-anchor="end" font-size="13" letter-spacing="2" fill="rgba(255,255,255,0.5)" stroke="none">SAVED, CHECKED</text>')


def eskay():
    # tender lines on the left, batches on the shelf on the right, matched one to one
    out = ''
    ys = [150, 206, 262, 318, 374, 430]
    hit = [0, 2, 1, None, 4, None]
    for k, y in enumerate(ys):
        ok = hit[k] is not None
        out += (f'<rect x="336" y="{y}" width="150" height="34" stroke="{L if ok else D}"/>'
                f'<path d="M350 {y + 17} H{430 if k % 2 else 456}" stroke="{L if ok else D}" stroke-width="2"/>')
        bx, by = 620 + (k % 2) * 76, 150 + (k // 2) * 104
        out += (f'<rect x="{bx}" y="{by}" width="58" height="80" rx="29" stroke="{L}" fill="{F}"/>'
                f'<path d="M{bx} {by + 40} H{bx + 58}" stroke="{D}"/>')
        if ok:
            tx, ty = 620 + (hit[k] % 2) * 76, 150 + (hit[k] // 2) * 104 + 40
            out += f'<path d="M486 {y + 17} C552 {y + 17} 552 {ty} {tx} {ty}" stroke="{C}"/><circle cx="486" cy="{y + 17}" r="3.5" fill="{C}" stroke="none"/>'
        else:
            out += f'<path d="M494 {y + 11} l12 12 M506 {y + 11} l-12 12" stroke="#f0b34a" stroke-width="2"/>'
    return svg(out)


def kadhaisolai_live():
    # a signal going out around the clock
    cx, cy = 590, 300
    rings = ''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}" stroke="{C if r == 70 else L if r < 190 else D}"{" stroke-dasharray=\'2 8\'" if r > 150 else ""}/>'
                    for r in (70, 112, 154, 196, 238))
    ticks = ''
    for h in range(24):
        a = math.radians(h * 15 - 90)
        r1, r2 = 154, 166 if h % 6 else 178
        ticks += f'<path d="M{cx + r1 * math.cos(a):.1f} {cy + r1 * math.sin(a):.1f} L{cx + r2 * math.cos(a):.1f} {cy + r2 * math.sin(a):.1f}" stroke="{L}"/>'
    return svg(f'{rings}{ticks}<circle cx="{cx}" cy="{cy}" r="14" fill="{C}" stroke="none"/>'
               f'<path d="M{cx - 30} {cy - 26} v52 M{cx - 15} {cy - 14} v28 M{cx + 15} {cy - 14} v28 M{cx + 30} {cy - 26} v52" stroke="#fff" stroke-width="3"/>'
               f'<text x="{cx}" y="{cy + 120}" text-anchor="middle" font-size="13" letter-spacing="3" fill="rgba(255,255,255,0.5)" stroke="none">ON AIR · 24 H</text>')


def apex_control():
    # every site's last checks, row by row
    out = ''
    for r in range(6):
        y = 150 + r * 54
        out += f'<circle cx="352" cy="{y + 14}" r="5" fill="{C}" stroke="none"/><path d="M370 {y + 14} H{430 + (r * 37) % 60}" stroke="{L}" stroke-width="2"/>'
        for i in range(30):
            miss = (r, i) in ((2, 11), (4, 23))
            out += f'<rect x="{500 + i * 9}" y="{y + (10 if miss else 0)}" width="5" height="{18 if miss else 28}" fill="{"#f0b34a" if miss else C}" fill-opacity="{1 if miss else 0.25 + 0.75 * (i / 29) ** 2:.2f}" stroke="none"/>'
    return svg(out + f'<path d="M336 476 H770" stroke="{D}"/><text x="770" y="500" text-anchor="end" font-size="13" letter-spacing="2" fill="rgba(255,255,255,0.5)" stroke="none">LAST 30 CHECKS</text>')


def kronos_command():
    # one picker, a card per company, an orbit around the chosen one
    out = ''
    for k, (x, y, rot) in enumerate(((430, 170, -9), (520, 150, -3), (610, 160, 4))):
        on = k == 1
        out += (f'<g transform="rotate({rot} {x + 70} {y + 130})"><rect x="{x}" y="{y}" width="150" height="250" rx="18" stroke="{C if on else L}" fill="{F}"/>'
                f'<rect x="{x + 18}" y="{y + 20}" width="34" height="34" rx="9" stroke="{C if on else L}" fill="{C if on else "none"}" fill-opacity="0.9"/>'
                f'<path d="M{x + 18} {y + 80} H{x + 118} M{x + 18} {y + 102} H{x + 92}" stroke="{L}" stroke-width="2"/>'
                f'<path d="M{x + 18} {y + 205} l22 -30 l22 16 l22 -40 l28 22" stroke="{C if on else D}" stroke-width="2"/></g>')
    return svg(f'<ellipse cx="590" cy="290" rx="250" ry="78" stroke="{D}" transform="rotate(-16 590 290)" stroke-dasharray="2 9"/>{out}'
               f'<circle cx="812" cy="216" r="6" fill="{C}" stroke="none" transform="rotate(-16 590 290) translate(-10 60)"/>')


def redmoon_tools():
    # a moon over a strip of frames: story in, film out
    frames = ''
    for i in range(5):
        x = 340 + i * 88
        frames += (f'<rect x="{x}" y="372" width="76" height="52" stroke="{C if i == 2 else L}" fill="{F}"/>'
                   + ''.join(f'<rect x="{x + 6 + j * 18}" y="{yy}" width="8" height="6" fill="{D}" stroke="none"/>' for j in range(4) for yy in (358, 432)))
    return svg(f'<circle cx="610" cy="220" r="118" stroke="{L}"/><path d="M610 102 a118 118 0 0 0 0 236 a84 118 0 0 1 0 -236" fill="{C}" fill-opacity="0.85" stroke="none"/>'
               f'<circle cx="610" cy="220" r="150" stroke="{D}" stroke-dasharray="2 9"/>'
               f'<path d="M326 352 H790 M326 444 H790" stroke="{L}"/>{frames}')


ART = {
    'crosslens': crosslens, 'zoro': zoro, 'quantedge': quantedge, 'kadhaisolai-studio': kadhaisolai_studio,
    'eskay': eskay, 'kadhaisolai-live': kadhaisolai_live, 'apex-control': apex_control,
    'kronos-command': kronos_command, 'redmoon-tools': redmoon_tools,
}
