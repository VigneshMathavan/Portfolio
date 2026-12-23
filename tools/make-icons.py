"""Tab icon, phone icon and share image from the M mark in index.html.

    python -X utf8 tools/make-icons.py
"""
import re
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
home = (ROOT / "index.html").read_text(encoding="utf-8")
D = re.search(r'<symbol id="vm-mark".*?<path[^>]* d="([^"]+)"', home, re.S).group(1)
BG, CYAN, BLUE = "#03101f", "#17c1fe", "#0c477f"


def points(d):
    """The mark is one closed outline of straight segments (M h l z)."""
    out, x, y = [], 0.0, 0.0
    for cmd, args in re.findall(r"([MhlHLz])([^MhlHLz]*)", d):
        n = [float(v) for v in re.findall(r"-?\d*\.?\d+", args)]
        if cmd == "M":
            x, y = n[0], n[1]; out.append((x, y))
            n = n[2:]; cmd = "L"
        if cmd == "h":
            for v in n: x += v; out.append((x, y))
        elif cmd == "H":
            for v in n: x = v; out.append((x, y))
        elif cmd == "l":
            for i in range(0, len(n), 2): x += n[i]; y += n[i + 1]; out.append((x, y))
        elif cmd == "L":
            for i in range(0, len(n), 2): x, y = n[i], n[i + 1]; out.append((x, y))
    return out


PTS = points(D)
W, H = 31.93, 20.0


def fill(dr, pts, colour):
    """Non-zero winding fill, as the browser draws the mark (the outline overlaps itself)."""
    n = len(pts)
    y0, y1 = int(min(p[1] for p in pts)), int(max(p[1] for p in pts)) + 1
    for y in range(y0, y1):
        yc, xs = y + 0.5, []
        for i in range(n):
            (ax, ay), (bx, by) = pts[i], pts[(i + 1) % n]
            if (ay <= yc) != (by <= yc):
                xs.append((ax + (yc - ay) * (bx - ax) / (by - ay), 1 if by > ay else -1))
        xs.sort()
        w = 0
        for (x, d), (nx, _) in zip(xs, xs[1:]):
            w += d
            if w and nx > x:
                dr.line([(x, y), (nx, y)], fill=colour)


def square(size, pad=0.17, radius=0.2):
    s = size * 4
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    dr = ImageDraw.Draw(img)
    dr.rounded_rectangle([0, 0, s - 1, s - 1], radius=int(s * radius), fill=BG)
    k = s * (1 - 2 * pad) / W
    ox, oy = (s - W * k) / 2, (s - H * k) / 2
    fill(dr, [(ox + x * k, oy + y * k) for x, y in PTS], CYAN)
    return img.resize((size, size), Image.LANCZOS)


def share(w=1200, h=630):
    s = 2
    img = Image.new("RGB", (w * s, h * s), BG)
    px = img.load()
    b = tuple(int(BLUE[i:i + 2], 16) for i in (1, 3, 5))
    g = tuple(int(BG[i:i + 2], 16) for i in (1, 3, 5))
    for yy in range(h * s):
        for xx in range(w * s):
            t = max(0.0, 1 - (((xx / (w * s)) - 0.5) ** 2 * 3.2 + ((yy / (h * s)) - 1.05) ** 2 * 1.6)) ** 2
            px[xx, yy] = tuple(int(g[i] + (b[i] - g[i]) * t) for i in range(3))
    dr = ImageDraw.Draw(img)
    k = (w * s * 0.34) / W
    ox, oy = (w * s - W * k) / 2, (h * s - H * k) / 2
    fill(dr, [(ox + x * k, oy + y * k) for x, y in PTS], CYAN)
    return img.resize((w, h), Image.LANCZOS)


svg = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
    f'<rect width="64" height="64" rx="13" fill="{BG}"/>'
    f'<g transform="translate(10.9 18.8) scale(1.3215)"><path fill="{CYAN}" d="{D}"/></g></svg>\n'
)
(ROOT / "favicon.svg").write_text(svg, encoding="utf-8")
square(48).save(ROOT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
square(32).save(ROOT / "assets" / "icon-32.png")
square(180, radius=0).convert("RGB").save(ROOT / "assets" / "icon-180.png")
square(192).save(ROOT / "assets" / "icon-192.png")
square(512).save(ROOT / "assets" / "icon-512.png")
share().save(ROOT / "assets" / "share.png", optimize=True)
print("icons written")
