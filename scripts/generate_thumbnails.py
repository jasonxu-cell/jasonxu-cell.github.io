#!/usr/bin/env python3
"""Generate the note thumbnails in assets/covers/notes/ (400x400 SVG).

Usage:
    python3 scripts/generate_thumbnails.py            # rewrite every thumbnail
    python3 scripts/generate_thumbnails.py <out-dir>  # write somewhere else to preview

Same visual system as scripts/generate_covers.py (palette, background, glows),
drawn square with heavier strokes because the cards show them at ~190px.
Keep each subject inside y 70-330: on phones the square is cropped to a
wide strip through the middle.
"""

import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from generate_covers import BLUSH, CARD, GOLD, INK, MUTED, SKY, TEAL, n, poly_path, sparkle  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
THUMBS_DIR = ROOT / "assets" / "covers" / "notes"
SLATE = "#6f8f9b"


def thumb(body, defs="", glow=(0.85, 0.12), glow_color="#f6d6e0", glow2=(0.1, 0.92), glow2_color="#cfe6ee"):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="400" height="400" viewBox="0 0 400 400">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f8fbfc"/><stop offset="1" stop-color="#e3eef3"/></linearGradient>
<radialGradient id="glow" cx="{glow[0]}" cy="{glow[1]}" r="0.65"><stop offset="0" stop-color="{glow_color}" stop-opacity="0.9"/><stop offset="1" stop-color="{glow_color}" stop-opacity="0"/></radialGradient>
<radialGradient id="glow2" cx="{glow2[0]}" cy="{glow2[1]}" r="0.6"><stop offset="0" stop-color="{glow2_color}" stop-opacity="0.9"/><stop offset="1" stop-color="{glow2_color}" stop-opacity="0"/></radialGradient>
<pattern id="dots" width="20" height="20" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.1" fill="#8fb0bc" fill-opacity="0.3"/></pattern>
{defs}
</defs>
<rect width="400" height="400" fill="url(#bg)"/>
<rect width="400" height="400" fill="url(#glow)"/>
<rect width="400" height="400" fill="url(#glow2)"/>
<rect width="400" height="400" fill="url(#dots)"/>
{body}
</svg>
"""


def head(x, y, ang_deg, color, width=4.5, size=13):
    a = math.radians(ang_deg)
    l = (x - size * math.cos(a - 0.5), y - size * math.sin(a - 0.5))
    r = (x - size * math.cos(a + 0.5), y - size * math.sin(a + 0.5))
    return (f'<path d="M{n(l[0])} {n(l[1])}L{n(x)} {n(y)}L{n(r[0])} {n(r[1])}" fill="none" stroke="{color}" '
            f'stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>')


def arrow(x1, y1, x2, y2, color, width=4.5, size=13):
    ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
    return (f'<path d="M{n(x1)} {n(y1)}L{n(x2)} {n(y2)}" stroke="{color}" stroke-width="{width}" stroke-linecap="round"/>'
            + head(x2, y2, ang, color, width, size))


def axes(ox, oy, x_end, y_end, color=INK, width=3.5):
    return (f'<path d="M{ox - 14} {oy}H{x_end}M{ox} {oy + 14}V{y_end}" stroke="{color}" stroke-width="{width}" stroke-linecap="round"/>'
            + head(x_end, oy, 0, color, width, 11) + head(ox, y_end, -90, color, width, 11))


def dot(x, y, r, fill, stroke="#ffffff", sw=3):
    return f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def grad_v(id_, top, bottom, o1=1.0, o2=1.0):
    return (f'<linearGradient id="{id_}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}" stop-opacity="{o1}"/>'
            f'<stop offset="1" stop-color="{bottom}" stop-opacity="{o2}"/></linearGradient>')


def glass(id_="glass"):
    return (f'<radialGradient id="{id_}" cx="0.36" cy="0.3" r="0.8"><stop offset="0" stop-color="#ffffff"/>'
            f'<stop offset="0.6" stop-color="#d6eaf0"/><stop offset="1" stop-color="{SKY}"/></radialGradient>')


# ================================================================= chemistry
def analytical_chemistry():
    ticks = "".join(f'<path d="M130 {y}h{10 if i % 2 == 0 else 6}"/>' for i, y in enumerate(range(103, 191, 11)))
    body = f"""
<rect x="176" y="144" width="177" height="123" rx="14" fill="{CARD}" stroke="{TEAL}" stroke-width="3.5"/>
<path d="M193 249H338M193 249V162" stroke="{MUTED}" stroke-width="2.5" stroke-linecap="round"/>
<path d="M193 247H209Q216 246 219 231T224 229Q228 246 237 247Q247 248 253 206T267 198Q271 247 286 247Q296 246 301 229T313 239Q316 247 336 247" fill="none" stroke="{BLUSH}" stroke-width="4.5" stroke-linecap="round"/>
<path d="M58 311H155M79 310V84M80 125H121" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
<path d="M122 96H145V193L136 204V223H131V204L122 193Z" fill="url(#burette)" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>
<g stroke="{TEAL}" stroke-width="2" stroke-linecap="round">{ticks}</g>
<path d="M123 177H144M135 200H153" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>
<path d="M123 248H143M125 249V265L107 297Q104 308 115 309H152Q163 308 159 297L141 265V249" fill="url(#burette)" stroke="{INK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>
<path d="M111 295Q126 288 140 294T158 295L161 303Q159 309 152 309H115Q105 309 107 302Z" fill="{BLUSH}" fill-opacity="0.55"/>
<path d="M134 226Q143 238 134 241Q125 239 134 226Z" fill="{TEAL}"/>
{sparkle(308, 111, 10, GOLD, 0.85)}
"""
    return thumb(body, grad_v("burette", CARD, SKY, 0.94, 0.54))


def inorganic_chemistry():
    ligands = ((200, 89), (200, 311), (92, 197), (308, 203), (145, 244), (256, 155))
    front = ligands[:-1]
    bonds = "".join(f'<path d="M200 200L{x} {y}"/>' for x, y in front)
    body = f"""
<path d="M200 89L92 197L200 311L308 203Z" fill="{SKY}" fill-opacity="0.11" stroke="{SKY}" stroke-width="2.5"/>
<path d="M200 89L145 244L200 311M200 89L256 155L200 311" fill="none" stroke="{TEAL}" stroke-opacity="0.42" stroke-width="2.5"/>
<path d="M92 197L145 244L308 203L256 155Z" fill="{TEAL}" fill-opacity="0.08" stroke="{TEAL}" stroke-width="2.5" stroke-opacity="0.7"/>
<path d="M200 200L256 155" stroke="{INK}" stroke-width="4" stroke-dasharray="5 6"/>
<g stroke="{INK}" stroke-width="5" stroke-linecap="round">{bonds}</g>
{''.join(dot(x, y, 15 if (x, y) in front else 12, TEAL if i < 4 else BLUSH) for i, (x, y) in enumerate(ligands))}
{dot(200, 200, 29, GOLD, CARD, 5)}
{sparkle(72, 129, 10, SKY, 0.9)}{sparkle(325, 276, 9, GOLD, 0.85)}
"""
    return thumb(body)


def organic_chemistry():
    ring = [(171 + 81 * math.cos(i * math.tau / 6), 200 + 81 * math.sin(i * math.tau / 6)) for i in range(6)]
    inner = [(171 + 65 * math.cos(i * math.tau / 6), 200 + 65 * math.sin(i * math.tau / 6)) for i in range(6)]
    double_bonds = "".join(f'<path d="{poly_path([inner[i], inner[(i + 1) % 6]])}"/>' for i in (0, 2, 4))
    body = f"""
<path d="{poly_path(ring)}Z" fill="url(#aromatic)" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
<g fill="none" stroke="{TEAL}" stroke-width="3.8" stroke-linecap="round">{double_bonds}</g>
<path d="M252 200H293L314 237" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M284 198L303 169M293 202L313 174" fill="none" stroke="{BLUSH}" stroke-width="4" stroke-linecap="round"/>
<text x="322" y="169" fill="{INK}" font-family="sans-serif" font-weight="600" font-size="25">O</text>
{dot(251, 200, 7, GOLD, CARD, 2.5)}
{sparkle(77, 110, 10, GOLD, 0.9)}{sparkle(313, 286, 10, SKY, 0.9)}
"""
    return thumb(body, grad_v("aromatic", CARD, SKY, 1, 0.36))


def physical_chemistry():
    body = f"""
{axes(64, 306, 352, 80)}
<path d="M78 260H122C163 260 148 117 202 117S240 287 285 287H335" fill="none" stroke="{BLUSH}" stroke-width="5.5" stroke-linecap="round"/>
<path d="M78 260H122C146 260 155 180 188 180S213 230 231 230S258 206 272 226S274 287 296 287H335" fill="none" stroke="{TEAL}" stroke-width="5.5" stroke-linecap="round"/>
<path d="M72 260H203M73 118H198" stroke="{MUTED}" stroke-opacity="0.55" stroke-width="2.2" stroke-dasharray="5 6"/>
{arrow(112, 252, 112, 124, GOLD, 4, 11)}
{dot(202, 117, 8, BLUSH)}{dot(188, 180, 7, TEAL)}
{sparkle(313, 123, 10, GOLD, 0.86)}
"""
    return thumb(body)


def polymer_chemistry():
    chain = [(59 + 40 * i, 205 + 32 * (-1) ** i) for i in range(8)]
    body = f"""
<rect x="116" y="114" width="170" height="183" rx="24" fill="{SKY}" fill-opacity="0.18"/>
<path d="{poly_path(chain)}" fill="none" stroke="{INK}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>
<path d="M139 237V270M219 237V270M179 173V138M259 173V138" stroke="{TEAL}" stroke-width="4.5"/>
{''.join(dot(x, y, 11, TEAL if i % 2 else BLUSH) for i, (x, y) in enumerate(chain))}
{dot(139, 270, 9, GOLD)}{dot(219, 270, 9, GOLD)}{dot(179, 138, 9, GOLD)}{dot(259, 138, 9, GOLD)}
<path d="M132 114H116V297H132M270 114H286V297H270" fill="none" stroke="{INK}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
<text x="297" y="296" fill="{INK}" font-family="serif" font-style="italic" font-size="29">n</text>
{sparkle(77, 122, 11, SKY, 0.9)}
"""
    return thumb(body)


def structural_chemistry():
    reflections = []
    for row in range(-2, 3):
        for column in range(-2, 3):
            if (abs(column), abs(row)) in ((2, 2), (0, 0)):
                continue
            radius = 4.5 if (row + column) % 2 else 6.5
            reflections.append(dot(284 + 23 * column, 201 + 26 * row, radius, TEAL, CARD, 1.5))
    body = f"""
<rect x="218" y="120" width="131" height="162" rx="16" fill="{CARD}" stroke="{INK}" stroke-width="4.5"/>
<path d="M231 201H336M284 135V267" stroke="{SKY}" stroke-width="1.8"/>
<path d="M62 201H162L223 153V251L162 201Z" fill="{GOLD}" fill-opacity="0.18"/>
<path d="M63 201H162L219 150M162 201L219 254" fill="none" stroke="{GOLD}" stroke-width="3.8" stroke-dasharray="7 5"/>
<path d="M159 152L190 193L173 239L142 247L119 204L132 163Z" fill="url(#crystal)" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>
<path d="M159 152L151 191L173 239M119 204L151 191L190 193" fill="none" stroke="{TEAL}" stroke-width="3.2" stroke-linejoin="round"/>
<path d="M65 193L55 201L65 209H87V193Z" fill="{SKY}" stroke="{INK}" stroke-width="3"/>
{''.join(reflections)}{dot(284, 201, 8.5, BLUSH, CARD, 2)}
{sparkle(97, 139, 9, SKY, 0.9)}{sparkle(330, 308, 9, GOLD, 0.9)}
"""
    return thumb(body, grad_v("crystal", CARD, SKY, 0.92, 0.75))


# =============================================================== mathematics
def analysis():
    ox, oy = 70, 330

    def Y(x):
        return oy - (40 + 200 / (1 + math.exp(-((x - ox) - 135) / 38)))

    def solve(target):
        lo, hi = ox, 345
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if Y(mid) > target else (lo, mid)
        return (lo + hi) / 2

    a = 205
    ya, eps = Y(a), 40
    xl, xr = solve(ya + eps), solve(ya - eps)
    curve = [(x, Y(x)) for x in range(74, 345, 2)]
    body = f"""
<rect x="{ox}" y="{n(ya - eps)}" width="276" height="{2 * eps}" fill="{BLUSH}" fill-opacity="0.16"/>
<path d="M{ox} {n(ya - eps)}H346M{ox} {n(ya + eps)}H346" stroke="{BLUSH}" stroke-width="2.5" stroke-dasharray="6 7"/>
<rect x="{n(xl)}" y="62" width="{n(xr - xl)}" height="{oy - 62}" fill="{TEAL}" fill-opacity="0.13"/>
<path d="M{n(xl)} 62V{oy}M{n(xr)} 62V{oy}" stroke="{TEAL}" stroke-width="2.5" stroke-dasharray="6 7"/>
{axes(ox, oy, 352, 58)}
<path d="M{a} {n(ya)}V{oy}M{a} {n(ya)}H{ox}" stroke="{MUTED}" stroke-width="2.5" stroke-dasharray="4 7"/>
<path d="{poly_path(curve)}" fill="none" stroke="{INK}" stroke-width="5.5" stroke-linecap="round"/>
{dot(a, ya, 10, GOLD)}
{sparkle(330, 86, 10, GOLD, 0.8)}
"""
    return thumb(body)


def complex_analysis():
    cx, cy, R = 200, 200, 118
    grid = "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}"/>' for r in (40, 80, 120, 160)) + "".join(
        f'<path d="M{cx} {cy}L{n(cx + 175 * math.cos(math.radians(a)))} {n(cy + 175 * math.sin(math.radians(a)))}"/>'
        for a in range(0, 360, 30)
    )
    heads = ""
    for t in (math.radians(45), math.radians(225)):
        px, py = cx + R * math.cos(t), cy - R * math.sin(t)
        heads += head(px, py, math.degrees(math.atan2(-math.cos(t), -math.sin(t))), TEAL, 5.5, 15)
    body = f"""
<g fill="none" stroke="#d3e2e8" stroke-width="1.6">{grid}</g>
<path d="M30 {cy}H370M{cx} 30V370" stroke="{MUTED}" stroke-width="2.5"/>
<circle cx="{cx}" cy="{cy}" r="{R}" fill="{TEAL}" fill-opacity="0.07" stroke="{TEAL}" stroke-width="5.5"/>
{heads}
<circle cx="165" cy="172" r="19" fill="{BLUSH}" fill-opacity="0.18"/>{dot(165, 172, 9, BLUSH)}
<circle cx="242" cy="234" r="19" fill="{BLUSH}" fill-opacity="0.18"/>{dot(242, 234, 9, BLUSH)}
{dot(340, 88, 8, CARD, MUTED, 3)}
{dot(cx + R, cy, 9, GOLD)}
{sparkle(72, 330, 9, SKY, 0.9)}
"""
    return thumb(body)


def math_physics():
    parts = []
    for row, (y, amp, mode, color) in enumerate(((115, 34, 1, TEAL), (200, 30, 2, BLUSH), (285, 26, 3, GOLD))):
        up = [(70 + 260 * t / 100, y - amp * math.sin(mode * math.pi * t / 100)) for t in range(101)]
        down = [(x, 2 * y - yy) for x, yy in up]
        parts.append(f'<path d="{poly_path(up)}{"".join(f"L{n(x)} {n(yy)}" for x, yy in reversed(down))}Z" fill="{color}" fill-opacity="0.13"/>')
        parts.append(f'<path d="{poly_path(down)}" fill="none" stroke="{color}" stroke-width="2.5" stroke-dasharray="5 7" stroke-opacity="0.7"/>')
        parts.append(f'<path d="{poly_path(up)}" fill="none" stroke="{color}" stroke-width="5" stroke-linecap="round"/>')
        parts.append(f'<path d="M70 {y - 20}V{y + 20}M330 {y - 20}V{y + 20}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>')
        for k in range(1, mode):
            parts.append(dot(70 + 260 * k / mode, y, 6.5, CARD, color, 3))
    body = "".join(parts) + sparkle(352, 66, 9, GOLD, 0.8) + sparkle(46, 340, 8, SKY, 0.9)
    return thumb(body)


def algebra():
    cx, cy, R = 200, 214, 118

    def tri(offset):
        return [(cx + R * math.cos(math.radians(a + offset)), cy + R * math.sin(math.radians(a + offset))) for a in (-90, 30, 150)]

    main, ghost = tri(0), tri(60)
    mirrors = "".join(
        f'<path d="M{n(cx + 145 * math.cos(math.radians(a)))} {n(cy + 145 * math.sin(math.radians(a)))}'
        f'L{n(cx - 85 * math.cos(math.radians(a)))} {n(cy - 85 * math.sin(math.radians(a)))}"/>'
        for a in (-90, 30, 150)
    )
    r_arc = 150
    a0, a1 = math.radians(-62), math.radians(-12)
    p0 = (cx + r_arc * math.cos(a0), cy + r_arc * math.sin(a0))
    p1 = (cx + r_arc * math.cos(a1), cy + r_arc * math.sin(a1))
    tangent = math.degrees(a1) + 90
    defs = grad_v("tri", "#e6f2f6", "#bcd8e2", 0.9, 0.9)
    body = f"""
<path d="{poly_path(ghost)}Z" fill="{BLUSH}" fill-opacity="0.08" stroke="{BLUSH}" stroke-opacity="0.45" stroke-width="2.5" stroke-dasharray="6 7"/>
<g stroke="{MUTED}" stroke-width="2.5" stroke-dasharray="5 8">{mirrors}</g>
<path d="{poly_path(main)}Z" fill="url(#tri)" stroke="{INK}" stroke-width="5.5" stroke-linejoin="round"/>
<path d="M{n(p0[0])} {n(p0[1])}A{r_arc} {r_arc} 0 0 1 {n(p1[0])} {n(p1[1])}" fill="none" stroke="{GOLD}" stroke-width="5" stroke-linecap="round"/>
{head(p1[0], p1[1], tangent, GOLD, 5, 15)}
{dot(*main[0], 12, TEAL)}{dot(*main[1], 12, BLUSH)}{dot(*main[2], 12, GOLD)}
<circle cx="{cx}" cy="{cy}" r="5" fill="{INK}"/>
{sparkle(64, 74, 9, SKY, 0.9)}
"""
    return thumb(body, defs)


def number_theory():
    size = 15
    limit = size * size
    sieve = [False, False] + [True] * (limit - 1)
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            for j in range(i * i, limit + 1, i):
                sieve[j] = False
    pos = [(0, 0)]
    x = y = 0
    step, d = 1, 0
    dirs = [(1, 0), (0, -1), (-1, 0), (0, 1)]
    while len(pos) < limit:
        for _ in range(2):
            for _ in range(step):
                x, y = x + dirs[d][0], y + dirs[d][1]
                pos.append((x, y))
                if len(pos) == limit:
                    break
            d = (d + 1) % 4
            if len(pos) == limit:
                break
        step += 1
    sp = 19
    pts_ = [(200 + px * sp, 200 + py * sp) for px, py in pos]
    marks = []
    for k, (px, py) in enumerate(pts_, start=1):
        if k == 1:
            continue
        if sieve[k]:
            marks.append(f'<circle cx="{n(px)}" cy="{n(py)}" r="6" fill="url(#prime)"/>')
        else:
            marks.append(f'<circle cx="{n(px)}" cy="{n(py)}" r="2.2" fill="{MUTED}" fill-opacity="0.7"/>')
    defs = f'<radialGradient id="prime" cx="0.35" cy="0.3" r="0.8"><stop offset="0" stop-color="{SKY}"/><stop offset="1" stop-color="{TEAL}"/></radialGradient>'
    body = f"""
<path d="{poly_path(pts_)}" fill="none" stroke="#c9dbe1" stroke-width="1.8" stroke-linejoin="round"/>
{"".join(marks)}
{dot(200, 200, 9, GOLD)}
"""
    return thumb(body, defs)


def functional_analysis():
    cx, cy, R = 200, 200, 120

    def ball(p, steps=240):
        out = []
        for i in range(steps):
            t = 2 * math.pi * i / steps
            c, s = math.cos(t), math.sin(t)
            out.append((cx + R * math.copysign(abs(c) ** (2 / p), c), cy - R * math.copysign(abs(s) ** (2 / p), s)))
        return poly_path(out) + "Z"

    diamond = f"M{cx + R} {cy}L{cx} {cy - R}L{cx - R} {cy}L{cx} {cy + R}Z"
    body = f"""
<path d="M{cx - 160} {cy}H{cx + 160}M{cx} {cy - 160}V{cy + 160}" stroke="{MUTED}" stroke-width="2.5"/>
<rect x="{cx - R}" y="{cy - R}" width="{2 * R}" height="{2 * R}" rx="3" fill="none" stroke="{SLATE}" stroke-width="3.5" stroke-dasharray="7 8"/>
<path d="{ball(4)}" fill="{BLUSH}" fill-opacity="0.1" stroke="{BLUSH}" stroke-width="4.5"/>
<circle cx="{cx}" cy="{cy}" r="{R}" fill="{TEAL}" fill-opacity="0.08" stroke="{TEAL}" stroke-width="5"/>
<path d="{diamond}" fill="{GOLD}" fill-opacity="0.14" stroke="{INK}" stroke-width="5.5" stroke-linejoin="round"/>
{dot(cx + R, cy, 9, GOLD)}{dot(cx - R, cy, 9, GOLD)}{dot(cx, cy - R, 9, GOLD)}{dot(cx, cy + R, 9, GOLD)}
{sparkle(338, 66, 9, SKY, 0.9)}
"""
    return thumb(body)


def geometry():
    oc, R = (200, 208), 128
    A, B, C = [(oc[0] + R * math.cos(math.radians(a)), oc[1] + R * math.sin(math.radians(a))) for a in (155, 25, 252)]

    def dist(p, q):
        return math.hypot(p[0] - q[0], p[1] - q[1])

    a, b, c = dist(B, C), dist(A, C), dist(A, B)
    per = a + b + c
    I = ((a * A[0] + b * B[0] + c * C[0]) / per, (a * A[1] + b * B[1] + c * C[1]) / per)
    s = per / 2
    area = math.sqrt(s * (s - a) * (s - b) * (s - c))
    r = area / s

    def foot(p, q):
        dx, dy = q[0] - p[0], q[1] - p[1]
        t = ((I[0] - p[0]) * dx + (I[1] - p[1]) * dy) / (dx * dx + dy * dy)
        return p[0] + t * dx, p[1] + t * dy

    feet = [foot(A, B), foot(B, C), foot(C, A)]
    body = f"""
<circle cx="{oc[0]}" cy="{oc[1]}" r="{R}" fill="{TEAL}" fill-opacity="0.07" stroke="{TEAL}" stroke-width="4.5"/>
<path d="{poly_path([A, B, C])}Z" fill="#ffffff" fill-opacity="0.55" stroke="{INK}" stroke-width="5.5" stroke-linejoin="round"/>
<g stroke="{MUTED}" stroke-width="2.5" stroke-dasharray="5 7">{"".join(f'<path d="M{n(p[0])} {n(p[1])}L{n(I[0])} {n(I[1])}"/>' for p in (A, B, C))}</g>
<circle cx="{n(I[0])}" cy="{n(I[1])}" r="{n(r)}" fill="{BLUSH}" fill-opacity="0.14" stroke="{BLUSH}" stroke-width="4.5"/>
{"".join(dot(fx, fy, 5.5, BLUSH, "#ffffff", 2) for fx, fy in feet)}
{dot(*oc, 7, TEAL)}{dot(*I, 8, GOLD)}
{"".join(dot(px, py, 7, INK, "#ffffff", 2.5) for px, py in (A, B, C))}
{sparkle(346, 336, 9, GOLD, 0.8)}
"""
    return thumb(body)


def probability():
    rnd = random.Random(5)
    mu, sigma, peak, base = 200, 48, 196, 320

    def Y(x):
        return base - peak * math.exp(-((x - mu) ** 2) / (2 * sigma ** 2))

    bars = []
    for x in range(56, 344, 18):
        h = (base - Y(x + 9)) * (1 + rnd.uniform(-0.12, 0.12))
        bars.append(f'<rect x="{x + 1}" y="{n(base - h)}" width="16" height="{n(h)}" rx="2"/>')
    curve = [(x, Y(x)) for x in range(40, 361, 2)]
    shade = [(x, Y(x)) for x in range(mu - sigma, mu + sigma + 1, 2)]
    defs = grad_v("hbar", TEAL, SKY, 0.45, 0.15)
    body = f"""
<path d="M{mu - sigma} {base}{''.join(f'L{n(x)} {n(y)}' for x, y in shade)}L{mu + sigma} {base}Z" fill="{BLUSH}" fill-opacity="0.2"/>
<g fill="url(#hbar)" stroke="{TEAL}" stroke-opacity="0.5" stroke-width="1.5">{"".join(bars)}</g>
<path d="M{mu} {base}V{base - peak - 14}" stroke="{GOLD}" stroke-width="3.5" stroke-dasharray="6 7"/>
<path d="M{mu - sigma} {base}V{n(Y(mu - sigma))}M{mu + sigma} {base}V{n(Y(mu + sigma))}" stroke="{BLUSH}" stroke-width="3" stroke-dasharray="4 6"/>
<path d="{poly_path(curve)}" fill="none" stroke="{INK}" stroke-width="5.5" stroke-linecap="round"/>
<path d="M36 {base}H364" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>
{dot(mu, base - peak, 9, GOLD)}
{sparkle(330, 90, 9, SKY, 0.9)}
"""
    return thumb(body, defs)


def differential_geometry():
    cx, cy, sx, sy, sz = 200, 204, 84, 60, 30  # 2 * sz <= sy keeps the outline from folding over

    def P(u, v):
        return cx + sx * (u - v), cy + sy * (u + v) - sz * (u * u - v * v)

    steps = [i / 20 - 1 for i in range(41)]
    grid = []
    for c in [i / 4 - 1 for i in range(9)]:
        grid.append(f'<path d="{poly_path([P(u, c) for u in steps])}"/>')
        grid.append(f'<path d="{poly_path([P(c, v) for v in steps])}"/>')
    edge = [P(u, -1) for u in steps] + [P(1, v) for v in steps] + [P(u, 1) for u in reversed(steps)] + [P(-1, v) for v in reversed(steps)]
    defs = grad_v("saddle", SKY, "#ffffff", 0.55, 0.5)
    body = f"""
<path d="{poly_path(edge)}Z" fill="url(#saddle)" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>
<g fill="none" stroke="{TEAL}" stroke-width="1.8" stroke-opacity="0.55">{"".join(grid)}</g>
<path d="{poly_path([P(u, 0) for u in steps])}" fill="none" stroke="{BLUSH}" stroke-width="5" stroke-linecap="round"/>
<path d="{poly_path([P(0, v) for v in steps])}" fill="none" stroke="{GOLD}" stroke-width="5" stroke-linecap="round"/>
{arrow(cx, cy, cx, cy - 66, INK, 4, 11)}
{dot(cx, cy, 8, INK)}
{sparkle(332, 96, 9, GOLD, 0.8)}{sparkle(66, 322, 8, SKY, 0.9)}
"""
    return thumb(body, defs)


def combinatorics():
    top, dy, dx, rows = 88, 44, 50, 6

    def pos(r, k):
        return 200 + (k - r / 2) * dx, top + r * dy

    edges = []
    for r in range(rows - 1):
        for k in range(r + 1):
            x, y = pos(r, k)
            for kk in (k, k + 1):
                x2, y2 = pos(r + 1, kk)
                edges.append(f'<path d="M{n(x)} {n(y)}L{n(x2)} {n(y2)}"/>')
    walk = [(0, 0), (1, 0), (2, 1), (3, 1), (4, 2), (5, 3)]
    on_walk = set(walk)
    nodes = []
    for r in range(rows):
        for k in range(r + 1):
            x, y = pos(r, k)
            if (r, k) in on_walk:
                continue
            size = 7 + 2.2 * math.log(math.comb(r, k))
            nodes.append(f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(size)}" fill="{CARD}" stroke="{TEAL}" stroke-width="3.5"/>')
    path = [pos(r, k) for r, k in walk]
    body = f"""
<g stroke="{MUTED}" stroke-width="2.5">{"".join(edges)}</g>
<path d="{poly_path(path)}" fill="none" stroke="{BLUSH}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
{"".join(nodes)}
{"".join(dot(x, y, 10, BLUSH, "#ffffff", 3) for x, y in path[:-1])}
{dot(*path[-1], 13, GOLD)}
{sparkle(70, 96, 9, GOLD, 0.8)}{sparkle(338, 110, 8, SKY, 0.9)}
"""
    return thumb(body)


def statistics():
    rnd = random.Random(11)
    ox, oy, x_end, y_end = 62, 318, 350, 76

    def line(x):
        return 286 - 0.62 * (x - 80)

    def half_width(x):
        return 16 + 0.0011 * (x - 205) ** 2

    xs = list(range(80, 331, 5))
    band = [(x, line(x) - half_width(x)) for x in xs] + [(x, line(x) + half_width(x)) for x in reversed(xs)]
    points = []
    for i in range(22):
        x = 88 + i * 11.4 + rnd.uniform(-5, 5)
        points.append((x, line(x) + rnd.gauss(0, 15)))
    rx, ry = points[13]
    body = f"""
<path d="{poly_path(band)}Z" fill="{SKY}" fill-opacity="0.32"/>
<path d="{poly_path(band[:len(xs)])}" fill="none" stroke="{TEAL}" stroke-width="2.5" stroke-dasharray="5 6"/>
<path d="{poly_path(band[len(xs):])}" fill="none" stroke="{TEAL}" stroke-width="2.5" stroke-dasharray="5 6"/>
<path d="M{n(rx)} {n(ry)}V{n(line(rx))}" stroke="{BLUSH}" stroke-width="3.5"/>
<path d="M80 {n(line(80))}L330 {n(line(330))}" stroke="{INK}" stroke-width="5.5" stroke-linecap="round"/>
{"".join(dot(x, y, 6.5, TEAL, "#ffffff", 2.5) for x, y in points if (x, y) != (rx, ry))}
{dot(rx, ry, 8.5, BLUSH)}
{axes(ox, oy, x_end, y_end)}
{sparkle(92, 104, 9, GOLD, 0.8)}
"""
    return thumb(body)


def topology():
    cx, cy = 200, 205
    outer = f"M{cx - 152} {cy}A152 92 0 1 1 {cx + 152} {cy}A152 92 0 1 1 {cx - 152} {cy}Z"
    hole = f"M{cx - 72} {cy - 4}Q{cx} {cy + 40} {cx + 72} {cy - 4}Q{cx} {cy - 30} {cx - 72} {cy - 4}Z"
    defs = (f'<radialGradient id="torus" cx="0.45" cy="0.3" r="0.8"><stop offset="0" stop-color="#ffffff"/>'
            f'<stop offset="0.55" stop-color="#d3e8ef"/><stop offset="1" stop-color="{SKY}"/></radialGradient>')
    body = f"""
<ellipse cx="{cx}" cy="{cy + 104}" rx="150" ry="18" fill="{INK}" opacity="0.06"/>
<path d="{outer}{hole}" fill="url(#torus)" fill-rule="evenodd" stroke="{INK}" stroke-width="5"/>
<path d="M{cx - 86} {cy + 4}Q{cx} {cy + 58} {cx + 86} {cy + 4}" fill="none" stroke="{INK}" stroke-width="4.5" stroke-linecap="round"/>
<ellipse cx="{cx}" cy="{cy}" rx="114" ry="56" fill="none" stroke="{BLUSH}" stroke-width="5"/>
<path d="M{cx} {cy + 31}A17 30 0 0 0 {cx} {cy + 91}" fill="none" stroke="{GOLD}" stroke-width="5" stroke-linecap="round"/>
<path d="M{cx} {cy + 31}A17 30 0 0 1 {cx} {cy + 91}" fill="none" stroke="{GOLD}" stroke-width="3" stroke-dasharray="5 6"/>
{dot(cx + 114, cy, 8, BLUSH)}{dot(cx, cy + 91, 8, GOLD)}
{sparkle(66, 82, 9, SKY, 0.9)}{sparkle(342, 324, 8, GOLD, 0.8)}
"""
    return thumb(body, defs)


def numerical_analysis():
    axis = 280

    def h(x):
        return 0.0045 * (x - 110) ** 2 - 40

    def hp(x):
        return 0.009 * (x - 110)

    curve = [(x, axis - h(x)) for x in range(70, 344, 2)]
    xs = [330]
    for _ in range(3):
        x = xs[-1]
        xs.append(x - h(x) / hp(x))
    steps = []
    for i in range(3):
        x0, x1 = xs[i], xs[i + 1]
        steps.append(f'<path d="M{n(x0)} {n(axis - h(x0))}L{n(x1)} {axis}" stroke="{BLUSH}" stroke-width="4" stroke-linecap="round"/>')
        steps.append(f'<path d="M{n(x1)} {axis}V{n(axis - h(x1))}" stroke="{MUTED}" stroke-width="3" stroke-dasharray="4 6"/>')
    root = 110 + math.sqrt(40 / 0.0045)
    body = f"""
<path d="M{xs[0]} {axis}V{n(axis - h(xs[0]))}" stroke="{MUTED}" stroke-width="3" stroke-dasharray="4 6"/>
<path d="M44 {axis}H360" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>
<path d="{poly_path(curve)}" fill="none" stroke="{INK}" stroke-width="5.5" stroke-linecap="round"/>
{"".join(steps)}
{"".join(dot(x, axis - h(x), r, GOLD) for x, r in zip(xs, (10, 8.5, 7, 6)))}
<circle cx="{n(root)}" cy="{axis}" r="12" fill="none" stroke="{TEAL}" stroke-width="4"/>
{sparkle(76, 92, 9, SKY, 0.9)}
"""
    return thumb(body)


def game_theory():
    payoffs = ((3, 3), (0, 5), (5, 0), (1, 1))
    labels = []
    for i, (first, second) in enumerate(payoffs):
        x, y = 141 + 119 * (i % 2), 157 + 94 * (i // 2)
        labels.append(f'<text x="{x - 21}" y="{y}" fill="{TEAL}">{first}</text>')
        labels.append(f'<text x="{x + 21}" y="{y}" fill="{INK}">{second}</text>')
    body = f"""
<rect x="80" y="100" width="240" height="188" rx="18" fill="{INK}" opacity="0.08" transform="translate(0 7)"/>
<rect x="80" y="100" width="240" height="188" rx="18" fill="{CARD}" stroke="{INK}" stroke-width="5"/>
<path d="M200 194H320V270Q320 288 302 288H200Z" fill="{GOLD}" opacity="0.28"/>
<path d="M200 101V287M81 194H319" fill="none" stroke="{TEAL}" stroke-width="3.5"/>
<g font-family="sans-serif" font-size="29" font-weight="600" text-anchor="middle">{''.join(labels)}</g>
{arrow(54, 138, 54, 257, TEAL)}{arrow(139, 317, 262, 317, BLUSH)}
{dot(309, 279, 11, GOLD)}{sparkle(331, 78, 10, SKY, 0.9)}
"""
    return thumb(body)


# =================================================================== physics
def mechanics():
    p0, p1 = (60, 318), (340, 150)
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dy)
    d = (dx / L, dy / L)
    nrm = (d[1], -d[0])
    ang = math.degrees(math.atan2(dy, dx))
    base = (p0[0] + dx * 0.5, p0[1] + dy * 0.5)
    C = (base[0] + 38 * nrm[0], base[1] + 38 * nrm[1])
    arc_end = (p0[0] + 62 * math.cos(math.radians(ang)), p0[1] + 62 * math.sin(math.radians(ang)))
    ticks = "".join(f'<path d="M{x} 318L{x - 12} 332"/>' for x in range(56, 361, 18))
    defs = grad_v("slope", "#e3eff3", "#bcd6e0") + (
        f'<linearGradient id="block" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f9e2e9"/>'
        f'<stop offset="1" stop-color="{BLUSH}"/></linearGradient>')
    body = f"""
<g stroke="{MUTED}" stroke-width="2.5">{ticks}</g>
<path d="M{p0[0]} {p0[1]}L{p1[0]} {p1[1]}L{p1[0]} {p0[1]}Z" fill="url(#slope)" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>
<path d="M40 318H364" stroke="{INK}" stroke-width="4.5" stroke-linecap="round"/>
<path d="M{p0[0] + 62} {p0[1]}A62 62 0 0 0 {n(arc_end[0])} {n(arc_end[1])}" fill="none" stroke="{GOLD}" stroke-width="4"/>
<rect x="-38" y="-38" width="76" height="76" rx="8" transform="translate({n(C[0])} {n(C[1])}) rotate({n(ang)})" fill="url(#block)" stroke="{INK}" stroke-width="4.5"/>
{arrow(C[0], C[1], C[0], C[1] + 104, TEAL, 5)}
{arrow(C[0], C[1], C[0] + 88 * nrm[0], C[1] + 88 * nrm[1], BLUSH, 5)}
{arrow(C[0], C[1], C[0] + 72 * d[0], C[1] + 72 * d[1], GOLD, 5)}
{dot(C[0], C[1], 6, INK, "#ffffff", 2.5)}
{sparkle(84, 86, 9, SKY, 0.9)}
"""
    return thumb(body, defs)


def electromagnetism():
    cx, cy = 200, 200
    lines = []
    for k, op in ((62, 0.95), (95, 0.85), (135, 0.7), (180, 0.55)):
        top, bottom = [], []
        for i in range(1, 200):
            th = math.pi * i / 200
            r = k * math.sin(th) ** 2
            top.append((cx + r * math.cos(th), cy - r * math.sin(th)))
            bottom.append((cx + r * math.cos(th), cy + r * math.sin(th)))
        lines.append(f'<path d="{poly_path(top)}" stroke-opacity="{op}"/><path d="{poly_path(bottom)}" stroke-opacity="{op}"/>')
        # Outside the magnet the field runs from N (left) round to S (right).
        top_y = min(p[1] for p in top)
        lines.append(head(cx + 7, top_y, 0, TEAL, 4, 11))
        lines.append(head(cx + 7, 2 * cy - top_y, 0, TEAL, 4, 11))
    defs = (f'<linearGradient id="north" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6d3de"/><stop offset="1" stop-color="{BLUSH}"/></linearGradient>'
            f'<linearGradient id="south" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfe6ee"/><stop offset="1" stop-color="{TEAL}"/></linearGradient>')
    body = f"""
<g fill="none" stroke="{TEAL}" stroke-width="3.5" stroke-linecap="round">{"".join(lines)}</g>
{arrow(128, cy, 44, cy, TEAL, 4)}{arrow(356, cy, 280, cy, TEAL, 4)}
<rect x="{cx - 68}" y="{cy - 22}" width="68" height="44" rx="9" fill="url(#north)" stroke="{INK}" stroke-width="4.5"/>
<rect x="{cx}" y="{cy - 22}" width="68" height="44" rx="9" fill="url(#south)" stroke="{INK}" stroke-width="4.5"/>
<path d="M{cx} {cy - 22}V{cy + 22}" stroke="{INK}" stroke-width="4.5"/>
{sparkle(340, 70, 9, GOLD, 0.8)}
"""
    return thumb(body, defs)


def thermodynamics():
    ox, oy = 62, 330

    def px(V, P):
        return ox + V * 150, oy - P * 100

    # gamma = 2 exaggerates the adiabats so the cycle reads at thumbnail size.
    g = 2.0
    hot, cold = 1.2, 0.7
    VA, VB = 0.5, 1.0
    kB = hot / VB * VB ** g
    VC = (kB / cold) ** (1 / (g - 1))
    kA = hot / VA * VA ** g
    VD = (kA / cold) ** (1 / (g - 1))

    def iso(c, v0, v1, k=40):
        return [px(v0 + (v1 - v0) * i / k, c / (v0 + (v1 - v0) * i / k)) for i in range(k + 1)]

    def adia(kk, v0, v1, k=40):
        return [px(v0 + (v1 - v0) * i / k, kk / (v0 + (v1 - v0) * i / k) ** g) for i in range(k + 1)]

    AB, BC, CD, DA = iso(hot, VA, VB), adia(kB, VB, VC), iso(cold, VC, VD), adia(kA, VD, VA)
    loop = AB + BC[1:] + CD[1:] + DA[1:]

    def mid_head(seg, color):
        i = len(seg) // 2
        (x0, y0), (x1, y1) = seg[i - 1], seg[i + 1]
        return head(seg[i][0], seg[i][1], math.degrees(math.atan2(y1 - y0, x1 - x0)), color, 4.5, 13)

    defs = (f'<linearGradient id="work" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BLUSH}" stop-opacity="0.32"/>'
            f'<stop offset="1" stop-color="{GOLD}" stop-opacity="0.2"/></linearGradient>')
    body = f"""
<path d="{poly_path(iso(hot, 0.42, 1.9))}" fill="none" stroke="{BLUSH}" stroke-width="2.5" stroke-opacity="0.45" stroke-dasharray="5 7"/>
<path d="{poly_path(iso(cold, 0.4, 1.95))}" fill="none" stroke="{TEAL}" stroke-width="2.5" stroke-opacity="0.45" stroke-dasharray="5 7"/>
{axes(ox, oy, 362, 50)}
<path d="{poly_path(loop)}Z" fill="url(#work)"/>
<path d="{poly_path(AB)}" fill="none" stroke="{BLUSH}" stroke-width="5.5" stroke-linecap="round"/>
<path d="{poly_path(CD)}" fill="none" stroke="{TEAL}" stroke-width="5.5" stroke-linecap="round"/>
<path d="{poly_path(BC)}M{poly_path(DA)[1:]}" fill="none" stroke="{INK}" stroke-width="4.5" stroke-linecap="round"/>
{mid_head(AB, BLUSH)}{mid_head(BC, INK)}{mid_head(CD, TEAL)}{mid_head(DA, INK)}
{"".join(dot(x, y, 7, CARD, INK, 3) for x, y in (AB[0], BC[0], CD[0], DA[0]))}
{sparkle(330, 84, 9, GOLD, 0.8)}
"""
    return thumb(body, defs)


def optics():
    T, Lv, Rv = (200, 88), (92, 290), (308, 290)

    def on(p, q, s):
        return p[0] + (q[0] - p[0]) * s, p[1] + (q[1] - p[1]) * s

    E = on(T, Lv, 0.48)
    rainbow = ["#e98a92", "#f0b07a", "#e8cf74", "#9cd09a", "#86bfd6", "#a597d6"]
    exits = [on(T, Rv, 0.5 + 0.04 * i) for i in range(6)]
    rays = "".join(
        f'<path d="M{n(x)} {n(y)}L392 {n(208 + i * 26)}" stroke="{c}" stroke-width="5.5" stroke-linecap="round"/>'
        for i, ((x, y), c) in enumerate(zip(exits, rainbow))
    )
    defs = (f'<linearGradient id="prism" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff" stop-opacity="0.85"/>'
            f'<stop offset="1" stop-color="#bcd8e2" stop-opacity="0.75"/></linearGradient>'
            f'<linearGradient id="inside" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffffff" stop-opacity="0.9"/>'
            f'<stop offset="1" stop-color="{BLUSH}" stop-opacity="0.45"/></linearGradient>')
    body = f"""
{rays}
<path d="M16 228L{n(E[0])} {n(E[1])}" stroke="{MUTED}" stroke-width="14" stroke-linecap="round"/>
<path d="M16 228L{n(E[0])} {n(E[1])}" stroke="#ffffff" stroke-width="9" stroke-linecap="round"/>
<path d="{poly_path([T, Lv, Rv])}Z" fill="url(#prism)" stroke="{INK}" stroke-width="5.5" stroke-linejoin="round"/>
<path d="{poly_path([E, exits[0], exits[-1]])}Z" fill="url(#inside)"/>
<path d="M{n(T[0] - 8)} {T[1] + 26}L{Lv[0] + 22} {Lv[1] - 14}" stroke="#ffffff" stroke-width="3" stroke-linecap="round" opacity="0.8"/>
{sparkle(66, 92, 9, GOLD, 0.8)}{sparkle(330, 74, 8, SKY, 0.9)}
"""
    return thumb(body, defs)


def solid_state():
    ox, oy, a, sx, sy, count = 92, 300, 76, 34, -30, 3

    def pos(i, j, k):
        return ox + i * a + k * sx, oy - j * a + k * sy

    bonds = {"back": [], "front": []}
    for i in range(count):
        for j in range(count):
            for k in range(2):
                layer = "front" if k == 0 else "back"
                x, y = pos(i, j, k)
                if i + 1 < count:
                    bonds[layer].append((x, y, *pos(i + 1, j, k)))
                if j + 1 < count:
                    bonds[layer].append((x, y, *pos(i, j + 1, k)))
                if k == 0:
                    bonds["back"].append((x, y, *pos(i, j, 1)))

    def lines(items):
        return "".join(f'<path d="M{n(x1)} {n(y1)}L{n(x2)} {n(y2)}"/>' for x1, y1, x2, y2 in items)

    cell = [pos(0, 0, 0), pos(1, 0, 0), pos(1, 1, 0), pos(0, 1, 0)]
    cell_top = [pos(0, 1, 0), pos(1, 1, 0), pos(1, 1, 1), pos(0, 1, 1)]
    cell_side = [pos(1, 0, 0), pos(1, 0, 1), pos(1, 1, 1), pos(1, 1, 0)]
    corners = {(i, j, k) for i in (0, 1) for j in (0, 1) for k in (0, 1)}

    def atoms(k):
        out = []
        for j in range(count):
            for i in range(count):
                x, y = pos(i, j, k)
                gold = (i, j, k) in corners
                out.append(dot(x, y, 11 if k == 0 else 8.5, GOLD if gold else (TEAL if k == 0 else SKY), "#ffffff", 3))
        return "".join(out)

    body = f"""
<g stroke="{MUTED}" stroke-width="2.5">{lines(bonds["back"])}</g>
{atoms(1)}
<path d="{poly_path(cell_top)}Z" fill="{BLUSH}" fill-opacity="0.16"/>
<path d="{poly_path(cell_side)}Z" fill="{BLUSH}" fill-opacity="0.1"/>
<path d="{poly_path(cell)}Z" fill="{BLUSH}" fill-opacity="0.2" stroke="{BLUSH}" stroke-width="4.5" stroke-linejoin="round"/>
<g stroke="{INK}" stroke-width="3.5" stroke-linecap="round">{lines(bonds["front"])}</g>
{atoms(0)}
{sparkle(338, 330, 8, GOLD, 0.8)}
"""
    return thumb(body)


def quantum():
    xl, xr, bottom = 90, 310, 330
    parts = []
    for mode, color in ((1, TEAL), (2, BLUSH), (3, GOLD)):
        level = bottom - 22 * mode * mode
        wave = [(xl + (xr - xl) * t / 100, level - 26 * math.sin(mode * math.pi * t / 100)) for t in range(101)]
        parts.append(f'<path d="M{xl} {level}H{xr}" stroke="{MUTED}" stroke-width="2.5" stroke-dasharray="5 7"/>')
        parts.append(f'<path d="{poly_path(wave)}L{xr} {level}L{xl} {level}Z" fill="{color}" fill-opacity="0.16"/>')
        parts.append(f'<path d="{poly_path(wave)}" fill="none" stroke="{color}" stroke-width="5" stroke-linecap="round"/>')
    hatch = "".join(f'<path d="M{xl} {y}L{xl - 16} {y + 16}M{xr} {y}L{xr + 16} {y + 16}"/>' for y in range(64, 330, 18))
    body = f"""
<g stroke="{MUTED}" stroke-width="2.5">{hatch}</g>
<path d="M{xl} 58V{bottom}H{xr}V58" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
{"".join(parts)}
{sparkle(352, 336, 9, GOLD, 0.8)}{sparkle(46, 48, 8, SKY, 0.9)}
"""
    return thumb(body)


def general_relativity():
    cx, cy = 200, 200

    def surface(r, theta):
        depth = 74 * math.exp(-((r / 67) ** 2))
        return cx + r * math.cos(theta), cy + 0.49 * r * math.sin(theta) + depth

    rim = [surface(150, i * math.tau / 120) for i in range(120)]
    rings = [
        '<path d="' + poly_path([surface(r, i * math.tau / 100) for i in range(100)]) + 'Z"/>'
        for r in (31, 52, 75, 100, 125)
    ]
    spokes = [
        '<path d="' + poly_path([surface(r, theta) for r in range(17, 151, 3)]) + '"/>'
        for theta in (i * math.tau / 14 for i in range(14))
    ]
    body = f"""
<path d="{poly_path(rim)}Z" fill="{SKY}" fill-opacity="0.17" stroke="{INK}" stroke-width="4.5"/>
<g fill="none" stroke="{TEAL}" stroke-opacity="0.65" stroke-width="2.2">{''.join(rings + spokes)}</g>
<path d="M51 145C130 142 160 112 216 128S283 172 351 157" fill="none" stroke="{GOLD}" stroke-width="5.5" stroke-linecap="round"/>
{head(351, 157, -11, GOLD)}
<circle cx="200" cy="204" r="34" fill="url(#mass)" stroke="{INK}" stroke-width="4.5"/>
<path d="M184 191A16 16 0 0 1 207 184" fill="none" stroke="white" stroke-width="4" stroke-linecap="round" opacity="0.85"/>
{sparkle(80, 108, 9, GOLD, 0.9)}{sparkle(319, 281, 9, BLUSH, 0.8)}
"""
    return thumb(body, grad_v("mass", "#f6d6e0", BLUSH))


# ========================================================== computer science
def node_grad():
    return f'<linearGradient id="node" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{SKY}"/><stop offset="1" stop-color="{TEAL}"/></linearGradient>'


def data_structures():
    nodes = {0: (200, 82), 1: (118, 160), 2: (282, 160), 3: (74, 242), 4: (160, 242), 5: (240, 242),
             6: (326, 242), 7: (132, 320), 8: (190, 320)}
    edges = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6), (4, 7), (4, 8)]
    path = [(0, 1), (1, 4), (4, 8)]

    def seg(a, b):
        return f"M{nodes[a][0]} {nodes[a][1]}L{nodes[b][0]} {nodes[b][1]}"

    circles = []
    for i, (x, y) in nodes.items():
        if i == 8:
            circles.append(f'<circle cx="{x}" cy="{y}" r="30" fill="{GOLD}" fill-opacity="0.2"/>' + dot(x, y, 19, GOLD, "#ffffff", 4))
        elif i in (0, 1, 4):
            circles.append(dot(x, y, 19, "url(#node)", "#ffffff", 4))
        else:
            circles.append(dot(x, y, 17, CARD, MUTED, 4))
    body = f"""
<g stroke="#b9ced6" stroke-width="3.5" stroke-linecap="round">{"".join(f'<path d="{seg(a, b)}"/>' for a, b in edges if (a, b) not in path)}</g>
<g stroke="{SKY}" stroke-opacity="0.45" stroke-width="16" stroke-linecap="round">{"".join(f'<path d="{seg(a, b)}"/>' for a, b in path)}</g>
<g stroke="{TEAL}" stroke-width="6" stroke-linecap="round">{"".join(f'<path d="{seg(a, b)}"/>' for a, b in path)}</g>
{"".join(circles)}
{sparkle(344, 74, 9, GOLD, 0.8)}
"""
    return thumb(body, node_grad())


def computer_organization():
    alu = "M300 135L354 172V228L300 265V218L316 200L300 182Z"
    regs = "".join(f'<path d="M224 {y}H270"/>' for y in range(170, 246, 18))
    clock = "M40 82" + "".join(f"H{x}V{64 if i % 2 == 0 else 82}" for i, x in enumerate(range(70, 371, 30)))
    defs = grad_v("imem", "#e6f2f6", "#bcd8e2") + grad_v("reg", "#fbe8ee", "#efc3d0") + grad_v("alu", "#fbecc9", GOLD)
    body = f"""
<path d="{clock}" fill="none" stroke="{GOLD}" stroke-width="3.5" stroke-linejoin="round" stroke-opacity="0.8"/>
<path d="M354 200H376V312H64V232" fill="none" stroke="{BLUSH}" stroke-width="4" stroke-linejoin="round" stroke-dasharray="7 7"/>
{head(64, 232, -90, BLUSH, 4, 12)}
<rect x="40" y="170" width="48" height="60" rx="9" fill="{CARD}" stroke="{INK}" stroke-width="4.5"/>
<rect x="50" y="182" width="28" height="7" rx="3.5" fill="{BLUSH}" fill-opacity="0.7"/>
<rect x="116" y="128" width="74" height="144" rx="11" fill="url(#imem)" stroke="{INK}" stroke-width="4.5"/>
<g fill="#ffffff" fill-opacity="0.75">{"".join(f'<rect x="128" y="{y}" width="50" height="9" rx="4.5"/>' for y in range(146, 260, 20))}</g>
<rect x="214" y="148" width="66" height="104" rx="11" fill="url(#reg)" stroke="{INK}" stroke-width="4.5"/>
<g stroke="#ffffff" stroke-width="3" stroke-linecap="round">{regs}</g>
<path d="{alu}" fill="url(#alu)" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>
{arrow(88, 200, 112, 200, TEAL, 5, 11)}{arrow(190, 200, 210, 200, TEAL, 5, 11)}
{arrow(280, 176, 298, 176, TEAL, 5, 10)}{arrow(280, 224, 298, 224, TEAL, 5, 10)}
{arrow(354, 200, 380, 200, TEAL, 5, 11)}
"""
    return thumb(body, defs)


def operating_system():
    cx, cy = 200, 202
    colors = [TEAL, BLUSH, GOLD, SKY, SLATE, BLUSH]
    apps = []
    for i, a in enumerate(range(0, 360, 60)):
        t = math.radians(a)
        x, y = cx + 148 * math.cos(t), cy + 140 * math.sin(t)
        ix, iy = cx + 108 * math.cos(t), cy + 108 * math.sin(t)
        ox, oy = cx + 124 * math.cos(t), cy + 120 * math.sin(t)
        apps.append(arrow(ox, oy, ix, iy, MUTED, 3, 8))
        apps.append(f'<g transform="translate({n(x)} {n(y)})"><rect x="-27" y="-21" width="54" height="42" rx="8" fill="#ffffff" stroke="{INK}" stroke-width="3.5"/>'
                    f'<path d="M-27 -9H27" stroke="{INK}" stroke-width="2"/><rect x="-27" y="-21" width="54" height="12" rx="6" fill="{colors[i]}" fill-opacity="0.75"/>'
                    f'<path d="M-16 3H14M-16 12H4" stroke="{MUTED}" stroke-width="3" stroke-linecap="round"/></g>')
    pins = "".join(f'<path d="M{x} {cy - 36}V{cy - 46}M{x} {cy + 36}V{cy + 46}M{cx - 36} {x - cx + cy}H{cx - 46}M{cx + 36} {x - cx + cy}H{cx + 46}"/>' for x in range(cx - 20, cx + 21, 13))
    defs = (f'<linearGradient id="chipbody" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#43798a"/><stop offset="1" stop-color="#244c58"/></linearGradient>'
            f'<radialGradient id="kernel" cx="0.5" cy="0.5" r="0.5"><stop offset="0.6" stop-color="{TEAL}" stop-opacity="0.05"/><stop offset="1" stop-color="{TEAL}" stop-opacity="0.25"/></radialGradient>')
    body = f"""
<circle cx="{cx}" cy="{cy}" r="100" fill="url(#kernel)" stroke="{TEAL}" stroke-width="4.5"/>
<circle cx="{cx}" cy="{cy}" r="70" fill="{CARD}" stroke="{MUTED}" stroke-width="2.5" stroke-dasharray="5 6"/>
<g stroke="{GOLD}" stroke-width="4" stroke-linecap="round">{pins}</g>
<rect x="{cx - 36}" y="{cy - 36}" width="72" height="72" rx="11" fill="url(#chipbody)" stroke="{INK}" stroke-width="3.5"/>
<rect x="{cx - 18}" y="{cy - 18}" width="36" height="36" rx="5" fill="{SKY}" fill-opacity="0.85"/>
{"".join(apps)}
"""
    return thumb(body, defs)


def computer_network():
    nodes = {"a": (130, 200), "b": (205, 118), "c": (205, 282), "d": (280, 200)}
    links = [("a", "b"), ("a", "c"), ("b", "d"), ("c", "d"), ("b", "c")]
    route = [("a", "b"), ("b", "d")]

    def seg(p, q):
        return f"M{nodes[p][0]} {nodes[p][1]}L{nodes[q][0]} {nodes[q][1]}"

    def packet(p, q, f):
        (x0, y0), (x1, y1) = nodes[p], nodes[q]
        x, y = x0 + (x1 - x0) * f, y0 + (y1 - y0) * f
        ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
        return (f'<g transform="translate({n(x)} {n(y)}) rotate({n(ang)})"><rect x="-17" y="-12" width="34" height="24" rx="4" fill="#fbecc9" stroke="{INK}" stroke-width="3"/>'
                f'<path d="M-17 -12L0 2L17 -12" fill="none" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/></g>')

    def router(x, y, on_route):
        fill = "url(#node)" if on_route else CARD
        stroke = "#ffffff" if on_route else INK
        icon = "#ffffff" if on_route else TEAL
        return (dot(x, y, 24, fill, stroke, 4) +
                f'<g stroke="{icon}" stroke-width="3" stroke-linecap="round"><path d="M{x - 10} {y}H{x + 10}M{x} {y - 10}V{y + 10}"/></g>')

    laptop = (f'<rect x="22" y="178" width="58" height="38" rx="5" fill="#ffffff" stroke="{INK}" stroke-width="4"/>'
              f'<rect x="30" y="186" width="42" height="22" rx="2" fill="{SKY}" fill-opacity="0.6"/>'
              f'<path d="M14 222H88L82 230H20Z" fill="{CARD}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
    server = "".join(
        f'<rect x="322" y="{y}" width="58" height="22" rx="5" fill="#ffffff" stroke="{INK}" stroke-width="4"/>'
        f'<circle cx="334" cy="{y + 11}" r="3.5" fill="{GOLD if i == 1 else TEAL}"/><path d="M346 {y + 11}H368" stroke="{MUTED}" stroke-width="3" stroke-linecap="round"/>'
        for i, y in enumerate((166, 192, 218))
    )
    body = f"""
<g stroke="#b9ced6" stroke-width="4" stroke-linecap="round">{"".join(f'<path d="{seg(p, q)}"/>' for p, q in links if (p, q) not in route)}
<path d="M80 200H106M304 200H322"/></g>
<g stroke="{SKY}" stroke-opacity="0.45" stroke-width="16" stroke-linecap="round">{"".join(f'<path d="{seg(p, q)}"/>' for p, q in route)}</g>
<g stroke="{TEAL}" stroke-width="6" stroke-linecap="round">{"".join(f'<path d="{seg(p, q)}"/>' for p, q in route)}<path d="M80 200H106M304 200H322"/></g>
{"".join(router(x, y, k in "abd") for k, (x, y) in nodes.items())}
{packet("a", "b", 0.5)}{packet("b", "d", 0.55)}
{laptop}{server}
{sparkle(70, 80, 9, GOLD, 0.8)}{sparkle(334, 322, 8, BLUSH, 0.8)}
"""
    return thumb(body, node_grad())


def artificial_intelligence():
    layers = [80, 163, 246, 329]
    counts = [3, 4, 4, 2]
    pos = [[(x, 200 + (i - (c - 1) / 2) * 64) for i in range(c)] for x, c in zip(layers, counts)]
    rnd = random.Random(4)
    thin, strong = [], []
    for li in range(3):
        for a in pos[li]:
            for b in pos[li + 1]:
                seg = f'<path d="M{n(a[0])} {n(a[1])}L{n(b[0])} {n(b[1])}"/>'
                r = rnd.random()
                if r < 0.22:
                    strong.append((seg, TEAL))
                elif r < 0.34:
                    strong.append((seg, BLUSH))
                else:
                    thin.append(seg)
    nodes = []
    for li, layer in enumerate(pos):
        for i, (x, y) in enumerate(layer):
            if li == 0:
                nodes.append(dot(x, y, 17, SKY, "#ffffff", 4))
            elif li == 3:
                nodes.append(dot(x, y, 19, GOLD if i == 0 else CARD, "#ffffff" if i == 0 else MUTED, 4))
            elif (li + i) % 2 == 0:
                nodes.append(dot(x, y, 17, "url(#node)", "#ffffff", 4))
            else:
                nodes.append(dot(x, y, 17, CARD, MUTED, 4))
    body = f"""
<g stroke="#c3d6dd" stroke-width="2">{"".join(thin)}</g>
{"".join(f'<g stroke="{c}" stroke-width="4" stroke-linecap="round" stroke-opacity="0.9">{s}</g>' for s, c in strong)}
<circle cx="{layers[3]}" cy="{n(pos[3][0][1])}" r="30" fill="{GOLD}" fill-opacity="0.18"/>
{"".join(nodes)}
{sparkle(330, 70, 9, BLUSH, 0.8)}
"""
    return thumb(body, node_grad())


def parallel_computing():
    lanes = [110, 170, 230, 290]
    tasks = [
        [(132, 80, TEAL), (220, 50, SKY)],
        [(132, 120, BLUSH), (260, 22, GOLD)],
        [(132, 52, GOLD), (192, 70, TEAL), (270, 12, BLUSH)],
        [(132, 140, SKY)],
    ]
    fork = "".join(f'<path d="M66 200C100 200 100 {y} 128 {y}"/>' for y in lanes)
    join = "".join(f'<path d="M290 {y}C318 {y} 318 200 334 200"/>' for y in lanes)
    blocks = "".join(
        f'<rect x="{x}" y="{y - 12}" width="{w}" height="24" rx="7" fill="{c}" fill-opacity="0.85" stroke="{INK}" stroke-width="2.5"/>'
        for y, row in zip(lanes, tasks) for x, w, c in row
    )
    body = f"""
<g fill="none" stroke="{MUTED}" stroke-width="4" stroke-linecap="round">{fork}{join}
{"".join(f'<path d="M128 {y}H290"/>' for y in lanes)}</g>
{blocks}
<path d="M290 78V322" stroke="{GOLD}" stroke-width="3.5" stroke-dasharray="6 7"/>
{dot(54, 200, 14, "url(#node)", "#ffffff", 4)}{dot(346, 200, 14, GOLD, "#ffffff", 4)}
{sparkle(74, 86, 9, SKY, 0.9)}{sparkle(340, 330, 8, BLUSH, 0.8)}
"""
    return thumb(body, node_grad())


def big_data_algorithms():
    colors = (TEAL, SKY, BLUSH, GOLD)
    records = "".join(
        f'<rect x="{47 + col * 24}" y="{118 + row * 25}" width="15" height="15" rx="3" '
        f'fill="{colors[(row * 3 + col * 2 + row // 2) % len(colors)]}"/>'
        for row in range(7) for col in range(4) if (row, col) not in {(0, 0), (6, 2)}
    )
    bars = "".join(
        f'<rect x="{x}" y="{280 - h}" width="22" height="{h}" rx="5" fill="{color}" '
        f'stroke="{INK}" stroke-width="2.8"/>'
        for x, h, color in ((257, 50, BLUSH), (288, 105, TEAL), (319, 76, GOLD))
    )
    body = f"""
<rect x="35" y="104" width="113" height="199" rx="18" fill="{CARD}" stroke="#bed6df" stroke-width="2.5"/>
{records}
<path d="M145 151H171M145 199H171M145 247H171" stroke="{MUTED}" stroke-width="3" stroke-dasharray="5 6"/>
<path d="M169 129H236L218 184V222L187 247V184Z" fill="url(#filter)" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>
<path d="M187 177H218" stroke="{TEAL}" stroke-width="3.5" stroke-linecap="round"/>
{arrow(221, 202, 249, 202, GOLD, 4.5, 10)}
<path d="M251 280H353M251 247H353M251 214H353M251 181H353" stroke="{SKY}" stroke-width="2" stroke-opacity="0.55"/>
{bars}
<path d="M249 281H354" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>
{sparkle(333, 132, 9, GOLD, 0.9)}
"""
    return thumb(body, grad_v("filter", CARD, SKY))


def compiler_principles():
    ends = ((76, 78, TEAL), (143, 48, BLUSH), (207, 52, GOLD), (275, 49, SKY))
    tokens = "".join(
        f'<rect x="{x}" y="94" width="{w - 12}" height="29" rx="8" fill="{color}" fill-opacity="0.75"/>'
        for x, w, color in ends
    )
    leaves = "".join(
        f'<rect x="{x - 22}" y="280" width="44" height="34" rx="8" fill="{color}" '
        f'fill-opacity="0.72" stroke="{INK}" stroke-width="3.3"/>'
        for x, color in ((78, TEAL), (156, SKY), (246, BLUSH), (324, GOLD))
    )
    body = f"""
<rect x="54" y="80" width="292" height="56" rx="17" fill="{CARD}" stroke="{INK}" stroke-width="4"/>
{tokens}
{arrow(200, 142, 200, 166, GOLD, 4.5, 9)}
<g fill="none" stroke="{MUTED}" stroke-width="4" stroke-linejoin="round">
<path d="M200 200V213H117V226M200 213H285V226M117 249V266H78V280M117 266H156V280M285 249V266H246V280M285 266H324V280"/>
</g>
<rect x="174" y="172" width="52" height="38" rx="9" fill="{TEAL}" stroke="{INK}" stroke-width="4"/>
<path d="M190 191H210M200 181V201" stroke="{CARD}" stroke-width="4" stroke-linecap="round"/>
<rect x="92" y="225" width="50" height="32" rx="8" fill="{CARD}" stroke="{TEAL}" stroke-width="4"/>
<rect x="260" y="225" width="50" height="32" rx="8" fill="{CARD}" stroke="{BLUSH}" stroke-width="4"/>
<path d="M108 241H126M278 235L292 247M292 235L278 247" stroke="{INK}" stroke-width="3.6" stroke-linecap="round"/>
{leaves}
{sparkle(346, 153, 8, SKY, 0.9)}
"""
    return thumb(body)


def computer_graphics():
    top = ((200, 82), (319, 140), (200, 198), (81, 140))
    bottom = ((200, 195), (319, 253), (200, 311), (81, 253))
    faces = (
        (top, "url(#top)"),
        ((top[3], top[2], bottom[2], bottom[3]), "url(#left)"),
        ((top[2], top[1], bottom[1], bottom[2]), "url(#right)"),
    )
    surfaces = "".join(f'<path d="{poly_path(points)}Z" fill="{fill}"/>' for points, fill in faces)
    body = f"""
<ellipse cx="202" cy="305" rx="138" ry="22" fill="{TEAL}" fill-opacity="0.12"/>
<g stroke="{INK}" stroke-width="4.8" stroke-linejoin="round">{surfaces}</g>
<g fill="none" stroke="{INK}" stroke-width="2.2" stroke-opacity="0.5" stroke-linejoin="round">
<path d="M200 82V198M81 140H319M81 140L200 311M81 253L200 198M319 140L200 311M319 253L200 198"/>
</g>
<path d="M198 119L253 146L198 173L142 146Z" fill="{CARD}" fill-opacity="0.35" stroke="{CARD}" stroke-width="2.6" stroke-dasharray="5 6"/>
{dot(200, 198, 8, GOLD)}{dot(319, 140, 6, BLUSH)}{dot(81, 253, 6, TEAL)}
{sparkle(338, 101, 9, GOLD, 0.9)}{sparkle(53, 286, 8, SKY, 0.9)}
"""
    defs = grad_v("top", CARD, SKY) + grad_v("left", "#f7e0e8", BLUSH) + grad_v("right", SKY, TEAL)
    return thumb(body, defs)


def computer_vision():
    body = f"""
<rect x="55" y="92" width="290" height="214" rx="19" fill="url(#display)" stroke="{INK}" stroke-width="4.8"/>
<path d="M73 281L143 189L183 240L234 169L327 281Z" fill="{SKY}" fill-opacity="0.64" stroke="{TEAL}" stroke-width="4" stroke-linejoin="round"/>
<circle cx="264" cy="143" r="19" fill="{GOLD}" fill-opacity="0.9"/>
<path d="M75 119V112H105M295 112H325V119M75 278V286H105M295 286H325V278" fill="none" stroke="{INK}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="109" y="174" width="80" height="94" rx="5" fill="none" stroke="{BLUSH}" stroke-width="4.6"/>
<rect x="239" y="118" width="50" height="50" rx="5" fill="none" stroke="{GOLD}" stroke-width="4.6"/>
<path d="M66 220H334" stroke="{CARD}" stroke-width="5" stroke-opacity="0.8"/>
<path d="M66 220H334" stroke="{TEAL}" stroke-width="2.6" stroke-dasharray="8 7"/>
{dot(109, 174, 5.5, BLUSH, CARD, 2)}{dot(289, 118, 5.5, GOLD, CARD, 2)}
{sparkle(321, 77, 8, SKY, 0.9)}
"""
    return thumb(body, grad_v("display", CARD, "#dceef3"))


def cryptography():
    body = f"""
<circle cx="164" cy="205" r="112" fill="{TEAL}" fill-opacity="0.07" stroke="{SKY}" stroke-width="3" stroke-dasharray="6 8"/>
<path d="M112 184V145A52 52 0 0 1 216 145V184" fill="none" stroke="{INK}" stroke-width="15" stroke-linecap="round"/>
<path d="M112 177V145A52 52 0 0 1 216 145V174" fill="none" stroke="{SKY}" stroke-width="7" stroke-linecap="round"/>
<rect x="88" y="171" width="152" height="111" rx="20" fill="url(#lock)" stroke="{INK}" stroke-width="5"/>
<path d="M153 234A14 14 0 1 1 175 234L179 253H149Z" fill="{INK}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>
<g transform="rotate(-29 282 246)">
<path d="M266 235H344V252H329V267H312V252H266Z" fill="url(#key)" stroke="{INK}" stroke-width="4.4" stroke-linejoin="round"/>
<circle cx="247" cy="244" r="28" fill="url(#key)" stroke="{INK}" stroke-width="4.4"/>
<circle cx="247" cy="244" r="9.5" fill="{CARD}" stroke="{INK}" stroke-width="3.3"/>
</g>
{sparkle(304, 119, 10, GOLD, 0.9)}{sparkle(66, 287, 9, SKY, 0.9)}
"""
    defs = grad_v("lock", "#e9f4f7", SKY) + grad_v("key", "#fbecc9", GOLD)
    return thumb(body, defs)


def database_systems():
    rows = "".join(
        f'<path d="M66 {y}C66 {y + 31} 201 {y + 31} 201 {y}"/>' for y in (157, 204, 250)
    )
    body = f"""
<path d="M66 116H201V254C201 286 66 286 66 254Z" fill="url(#storage)" stroke="{INK}" stroke-width="4.6"/>
<ellipse cx="133.5" cy="116" rx="67.5" ry="26" fill="{CARD}" stroke="{INK}" stroke-width="4.6"/>
<g fill="none" stroke="{TEAL}" stroke-width="3.6">{rows}</g>
{dot(87, 155, 5, BLUSH, CARD, 2)}{dot(87, 201, 5, GOLD, CARD, 2)}{dot(87, 247, 5, TEAL, CARD, 2)}
<path d="M201 207H227" fill="none" stroke="{MUTED}" stroke-width="3.5" stroke-dasharray="5 5"/>
<rect x="225" y="163" width="116" height="124" rx="11" fill="{CARD}" stroke="{INK}" stroke-width="4.5"/>
<path d="M227 179Q227 165 240 165H325Q339 165 339 179V192H227Z" fill="{TEAL}" fill-opacity="0.76"/>
<path d="M226 224H341V253H226Z" fill="{GOLD}" fill-opacity="0.34"/>
<path d="M226 192H341M226 224H341M226 253H341M262 192V287M303 192V287" stroke="{TEAL}" stroke-width="2.6"/>
<path d="M274 239H290M313 239H330" stroke="{INK}" stroke-width="3.4" stroke-linecap="round"/>
{dot(242, 239, 6, BLUSH, CARD, 2)}
{sparkle(313, 118, 9, GOLD, 0.9)}
"""
    return thumb(body, grad_v("storage", CARD, SKY))


def distributed_systems():
    devices = "".join(
        f'<g transform="translate({x} {y})">'
        f'<rect x="-43" y="-29" width="86" height="58" rx="9" fill="{CARD}" stroke="{INK}" stroke-width="4.4"/>'
        f'<path d="M-41 0H41" stroke="{MUTED}" stroke-width="3.2"/>'
        f'<path d="M-15 -14H23M-15 14H23" stroke="{SKY}" stroke-width="4" stroke-linecap="round"/>'
        f'{dot(-28, -14, 4, color, CARD, 1.5)}{dot(-28, 14, 4, color, CARD, 1.5)}</g>'
        for x, y, color in ((200, 111, GOLD), (98, 271, TEAL), (302, 271, BLUSH))
    )
    body = f"""
<path d="M200 109L90 271H310Z" fill="{TEAL}" fill-opacity="0.085" stroke="{TEAL}" stroke-width="4.6" stroke-linejoin="round"/>
<path d="M200 200L200 140M200 200L127 251M200 200L273 251" fill="none" stroke="{MUTED}" stroke-width="3.4" stroke-dasharray="6 6"/>
<circle cx="200" cy="200" r="28" fill="{CARD}" stroke="{TEAL}" stroke-width="4"/>
<path d="M187 199A14 14 0 0 1 211 189M213 201A14 14 0 0 1 189 211" fill="none" stroke="{TEAL}" stroke-width="3.5" stroke-linecap="round"/>
{head(211, 189, 43, TEAL, 3.5, 8)}{head(189, 211, 223, TEAL, 3.5, 8)}
{devices}
{dot(144, 192, 7, BLUSH)}{dot(256, 192, 7, GOLD)}{dot(200, 271, 7, TEAL)}
{sparkle(67, 131, 9, SKY, 0.9)}{sparkle(334, 136, 10, GOLD, 0.9)}
"""
    return thumb(body)


def natural_language_processing():
    tokens = "".join(
        f'<rect x="{x}" y="263" width="52" height="38" rx="8" fill="{color}" fill-opacity="0.6" stroke="{INK}" stroke-width="3"/>'
        f'<path d="M{x + 13} 283H{x + 39}" stroke="{INK}" stroke-width="3" stroke-opacity="0.72" stroke-linecap="round"/>'
        for x, color in ((57, SKY), (135, TEAL), (213, BLUSH), (291, GOLD))
    )
    body = f"""
<path d="M68 113Q68 92 89 92H259Q281 92 281 113V163Q281 184 259 184H155L113 208L124 184H89Q68 184 68 163Z" fill="url(#speech)" stroke="{INK}" stroke-width="4.8" stroke-linejoin="round"/>
<path d="M101 124H164M180 124H246M101 149H199M216 149H246" stroke="{TEAL}" stroke-width="7" stroke-linecap="round"/>
<path d="M82 263C82 214 315 214 315 263M160 263C160 224 237 224 237 263" fill="none" stroke="{BLUSH}" stroke-width="3.6" stroke-linecap="round"/>
{tokens}
{arrow(291, 163, 323, 201, GOLD, 4, 10)}
{sparkle(318, 109, 10, GOLD, 0.9)}
"""
    return thumb(body, grad_v("speech", CARD, "#d9ebf0"))


def pattern_recognition():
    group_one = ((89, 193), (112, 166), (130, 203), (97, 237), (138, 240), (153, 176), (128, 272))
    group_two = ((238, 162), (261, 133), (292, 141), (270, 184), (312, 177), (293, 213), (316, 238))
    diamonds = "".join(
        f'<path d="M{x} {y - 10}L{x + 10} {y}L{x} {y + 10}L{x - 10} {y}Z" fill="{BLUSH}" stroke="{CARD}" stroke-width="3"/>'
        for x, y in group_two
    )
    body = f"""
<path d="M50 104H349V300H50Z" fill="{CARD}" fill-opacity="0.76" stroke="#b9d1db" stroke-width="2.5"/>
<path d="M50 152H349M50 201H349M50 250H349M107 104V300M165 104V300M223 104V300M281 104V300" fill="none" stroke="{SKY}" stroke-width="1.7" stroke-opacity="0.42"/>
<ellipse cx="121" cy="219" rx="58" ry="72" transform="rotate(19 121 219)" fill="{TEAL}" fill-opacity="0.12" stroke="{TEAL}" stroke-width="3.4"/>
<ellipse cx="278" cy="179" rx="55" ry="73" transform="rotate(-31 278 179)" fill="{BLUSH}" fill-opacity="0.15" stroke="{BLUSH}" stroke-width="3.4"/>
<path d="M187 104C145 185 238 218 216 300" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="7 7"/>
{"".join(dot(x, y, 8, TEAL, CARD, 3) for x, y in group_one)}
{diamonds}
{dot(197, 217, 12, GOLD, CARD, 3)}
{sparkle(335, 87, 9, GOLD, 0.9)}
"""
    return thumb(body)


def software_engineering():
    body = f"""
<path d="M85 264H315M138 264C161 264 149 222 178 222H231C258 222 242 264 270 264" fill="none" stroke="{TEAL}" stroke-width="5.5" stroke-linecap="round"/>
<path d="M108 204V245M286 204V245" stroke="{MUTED}" stroke-width="3.5" stroke-dasharray="5 6"/>
<rect x="50" y="94" width="131" height="105" rx="13" fill="{CARD}" stroke="{INK}" stroke-width="4.6"/>
<path d="M52 108Q52 96 64 96H167Q179 96 179 108V117H52Z" fill="{SKY}"/>
<path d="M96 136L80 150L96 164M134 136L150 150L134 164M122 130L109 169" fill="none" stroke="{INK}" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="221" y="94" width="129" height="105" rx="13" fill="{CARD}" stroke="{INK}" stroke-width="4.6"/>
<path d="M223 108Q223 96 235 96H336Q348 96 348 108V117H223Z" fill="{BLUSH}" fill-opacity="0.68"/>
<circle cx="285" cy="154" r="24" fill="{TEAL}" fill-opacity="0.17"/>
<path d="M273 154L281 162L299 144" fill="none" stroke="{TEAL}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
{arrow(188, 148, 213, 148, GOLD, 4.5, 9)}
{dot(86, 264, 10, TEAL)}{dot(138, 264, 10, TEAL)}{dot(185, 222, 10, BLUSH)}{dot(224, 222, 10, BLUSH)}{dot(270, 264, 10, TEAL)}{dot(315, 264, 12, GOLD)}
{sparkle(333, 288, 9, GOLD, 0.9)}
"""
    return thumb(body)


# ================================================================ geoscience
def astronomy():
    rnd = random.Random(9)
    cx, cy = 200, 210
    stars = "".join(
        f'<circle cx="{rnd.randint(14, 386)}" cy="{rnd.randint(14, 386)}" r="{rnd.choice((1, 1.4, 1.9))}" fill="{INK}" fill-opacity="{rnd.choice((0.2, 0.3, 0.45))}"/>'
        for _ in range(40)
    )
    const = [(52, 92), (92, 70), (128, 96), (112, 136)]
    defs = (f'<linearGradient id="planet" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbe9d6"/><stop offset="0.3" stop-color="#f3c9a8"/>'
            f'<stop offset="0.45" stop-color="#fbe2cf"/><stop offset="0.62" stop-color="#eeb39c"/><stop offset="0.8" stop-color="#f6d6c4"/>'
            f'<stop offset="1" stop-color="#e59f86"/></linearGradient>'
            f'<radialGradient id="shade" cx="0.35" cy="0.3" r="0.85"><stop offset="0.5" stop-color="#ffffff" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="{INK}" stop-opacity="0.35"/></radialGradient>')
    ring = f'transform="translate({cx} {cy}) rotate(-16)"'
    body = f"""
{stars}
<path d="{poly_path(const)}" fill="none" stroke="{SKY}" stroke-width="2.5"/>
{"".join(dot(x, y, 4.5, SKY, "#ffffff", 2) for x, y in const)}
<ellipse cx="0" cy="0" rx="172" ry="62" {ring} fill="none" stroke="{MUTED}" stroke-width="2.5" stroke-dasharray="3 8"/>
<ellipse cx="0" cy="0" rx="118" ry="30" {ring} fill="none" stroke="{GOLD}" stroke-opacity="0.55" stroke-width="13"/>
<ellipse cx="0" cy="0" rx="118" ry="30" {ring} fill="none" stroke="{INK}" stroke-width="2.5"/>
<circle cx="{cx}" cy="{cy}" r="62" fill="url(#planet)" stroke="{INK}" stroke-width="4.5"/>
<circle cx="{cx}" cy="{cy}" r="62" fill="url(#shade)"/>
<path d="M-118 0A118 30 0 0 0 118 0" {ring} fill="none" stroke="{GOLD}" stroke-opacity="0.75" stroke-width="13"/>
<path d="M-118 0A118 30 0 0 0 118 0" {ring} fill="none" stroke="{INK}" stroke-width="2.5"/>
{dot(cx + 165 * math.cos(math.radians(-16)) - 0, cy + 165 * math.sin(math.radians(-16)) + 0, 9, SKY, "#ffffff", 3)}
{sparkle(330, 330, 11, GOLD, 0.85)}{sparkle(340, 86, 8, BLUSH, 0.8)}
"""
    return thumb(body, defs)


def geology():
    top, bottom, left, right = 112, 322, 40, 360
    colors = ["#f4e2d7", "#e7c3b2", "#d8e9ef", "#bcd8e2", "#f2dfb0", "#e5b9a9", "#cfe3ea", "#efd0c0", "#d9e8ee"]

    def boundary(i, x, shift=0.0):
        return 118 + i * 34 - 50 * math.exp(-((x - 175) / 92) ** 2) + shift

    def bands(shift):
        out = []
        xs = list(range(left, right + 1, 4))
        for i in range(len(colors)):
            upper = [(x, boundary(i, x, shift)) for x in xs]
            lower = [(x, boundary(i + 1, x, shift)) for x in reversed(xs)]
            out.append(f'<path d="{poly_path(upper + lower)}Z" fill="{colors[i]}"/>')
            out.append(f'<path d="{poly_path(upper)}" fill="none" stroke="#ffffff" stroke-opacity="0.7" stroke-width="1.5"/>')
        return "".join(out)

    f_top, f_bot = (262, top), (306, bottom)
    defs = (f'<clipPath id="box"><rect x="{left}" y="{top}" width="{right - left}" height="{bottom - top}" rx="10"/></clipPath>'
            f'<clipPath id="west"><path d="M{left} {top}H{f_top[0]}L{f_bot[0]} {bottom}H{left}Z"/></clipPath>'
            f'<clipPath id="east"><path d="M{f_top[0]} {top}H{right}V{bottom}H{f_bot[0]}Z"/></clipPath>')
    spiral = [(118 + 0.9 * t * math.cos(t), 262 + 0.9 * t * math.sin(t)) for t in [i * 0.2 for i in range(60)]]
    fx, fy = f_bot[0] - f_top[0], f_bot[1] - f_top[1]
    L = math.hypot(fx, fy)
    ux, uy = fx / L, fy / L
    body = f"""
<g clip-path="url(#box)">
<g clip-path="url(#west)">{bands(0)}</g>
<g clip-path="url(#east)">{bands(28)}</g>
</g>
<path d="{poly_path(spiral)}" fill="none" stroke="{INK}" stroke-width="2.5" stroke-linecap="round" opacity="0.7"/>
<path d="M{f_top[0]} {top}L{f_bot[0]} {bottom}" stroke="{INK}" stroke-width="4" stroke-dasharray="9 6"/>
{arrow(f_top[0] - 14 + ux * 70, top + uy * 70, f_top[0] - 14 + ux * 30, top + uy * 30, BLUSH, 4, 10)}
{arrow(f_top[0] + 18 + ux * 110, top + uy * 110, f_top[0] + 18 + ux * 150, top + uy * 150, BLUSH, 4, 10)}
<rect x="{left}" y="{top}" width="{right - left}" height="{bottom - top}" rx="10" fill="none" stroke="{INK}" stroke-width="4.5"/>
{sparkle(186, 74, 9, GOLD, 0.8)}
"""
    return thumb(body, defs)


def geomagnetism():
    cx, cy, R = 200, 200, 70
    tilt = math.radians(11)

    def rot(x, y):
        return cx + x * math.cos(tilt) - y * math.sin(tilt), cy + x * math.sin(tilt) + y * math.cos(tilt)

    lines = []
    for k, op in ((105, 0.95), (150, 0.85), (215, 0.7), (300, 0.5)):
        th0 = math.asin(math.sqrt(R / k))
        for side in (1, -1):
            pts_ = []
            for i in range(121):
                th = th0 + (math.pi - 2 * th0) * i / 120
                r = k * math.sin(th) ** 2
                pts_.append(rot(side * r * math.sin(th), -r * math.cos(th)))
            lines.append(f'<path d="{poly_path(pts_)}" stroke-opacity="{op}"/>')
            apex = rot(side * k, 0)
            lines.append(head(apex[0], apex[1], -90 + 11, TEAL, 4, 11))
    a1, a2 = rot(0, -112), rot(0, 112)
    defs = (f'<radialGradient id="earth" cx="0.38" cy="0.32" r="0.8"><stop offset="0" stop-color="#e3f1f5"/>'
            f'<stop offset="0.6" stop-color="{SKY}"/><stop offset="1" stop-color="{TEAL}"/></radialGradient>'
            f'<clipPath id="globe"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath>')
    body = f"""
<g fill="none" stroke="{TEAL}" stroke-width="3.5" stroke-linecap="round">{"".join(lines)}</g>
<path d="M{cx} {cy - 100}V{cy + 100}" stroke="{MUTED}" stroke-width="2.5" stroke-dasharray="4 7"/>
<circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#earth)" stroke="{INK}" stroke-width="4.5"/>
<g clip-path="url(#globe)" fill="#ffffff" fill-opacity="0.38">
<path d="M150 166C170 150 196 158 204 176S190 206 172 204 140 184 150 166Z"/>
<path d="M214 214C232 204 258 212 262 232S244 262 226 256 204 228 214 214Z"/>
</g>
<path d="M{n(a1[0])} {n(a1[1])}L{n(a2[0])} {n(a2[1])}" stroke="{GOLD}" stroke-width="4" stroke-dasharray="7 6" stroke-linecap="round"/>
{dot(*a1, 7, GOLD)}{dot(*a2, 7, GOLD)}
{sparkle(66, 74, 9, BLUSH, 0.8)}
"""
    return thumb(body, defs)


def seismology():
    p_at, s_at = 138, 214

    def trace(y, seed, amp_p, amp_s):
        r = random.Random(seed)
        out = []
        for x in range(60, 341, 2):
            v = r.uniform(-1.6, 1.6)
            if x >= p_at:
                v += amp_p * math.exp(-(x - p_at) / 26) * math.sin((x - p_at) * 0.55)
            if x >= s_at:
                v += amp_s * math.exp(-(x - s_at) / 42) * math.sin((x - s_at) * 0.38)
            out.append((x, y - v))
        return poly_path(out)

    body = f"""
<rect x="38" y="82" width="324" height="236" rx="16" fill="#ffffff" fill-opacity="0.72" stroke="#d3e3e9"/>
<g stroke="#e2edf1" stroke-width="1.5">{"".join(f'<path d="M{x} 92V308"/>' for x in range(80, 341, 40))}</g>
<path d="M{p_at} 96V304" stroke="{GOLD}" stroke-width="3.5" stroke-dasharray="6 6"/>
<path d="M{s_at} 96V304" stroke="{BLUSH}" stroke-width="3.5" stroke-dasharray="6 6"/>
<path d="M{p_at} 96l12 8l-12 8Z" fill="{GOLD}"/><path d="M{s_at} 96l12 8l-12 8Z" fill="{BLUSH}"/>
<g fill="none" stroke-width="3.2" stroke-linejoin="round">
<path d="{trace(150, 1, 16, 24)}" stroke="{INK}"/>
<path d="{trace(210, 2, 10, 30)}" stroke="{TEAL}"/>
<path d="{trace(268, 3, 9, 28)}" stroke="{SLATE}"/>
</g>
{sparkle(346, 344, 9, GOLD, 0.8)}{sparkle(54, 56, 8, SKY, 0.9)}
"""
    return thumb(body)


def gravity_tides():
    ex, ey, R = 160, 200, 62
    mx, my = 336, 200
    defs = (f'<radialGradient id="earth" cx="0.38" cy="0.32" r="0.8"><stop offset="0" stop-color="#e3f1f5"/>'
            f'<stop offset="0.6" stop-color="{SKY}"/><stop offset="1" stop-color="{TEAL}"/></radialGradient>'
            f'<radialGradient id="moon" cx="0.38" cy="0.32" r="0.8"><stop offset="0" stop-color="#ffffff"/>'
            f'<stop offset="1" stop-color="#c5d3d8"/></radialGradient>'
            f'<clipPath id="globe"><circle cx="{ex}" cy="{ey}" r="{R}"/></clipPath>')
    body = f"""
<ellipse cx="{ex}" cy="{ey}" rx="104" ry="76" fill="{SKY}" fill-opacity="0.3" stroke="{TEAL}" stroke-width="3.5" stroke-dasharray="7 6"/>
<path d="M{ex} {ey}H{mx}" stroke="{MUTED}" stroke-width="2.5" stroke-dasharray="4 7"/>
<circle cx="{ex}" cy="{ey}" r="{R}" fill="url(#earth)" stroke="{INK}" stroke-width="4.5"/>
<g clip-path="url(#globe)" fill="#ffffff" fill-opacity="0.38">
<path d="M118 172C136 158 160 166 166 184S150 212 134 208 108 188 118 172Z"/>
<path d="M170 216C188 206 210 214 214 232S196 258 180 252 162 228 170 216Z"/>
</g>
{arrow(ex + R + 6, ey, ex + R + 46, ey, BLUSH, 5)}
{arrow(ex - R - 6, ey, ex - R - 46, ey, BLUSH, 5)}
{arrow(ex, ey - R - 36, ex, ey - R - 8, BLUSH, 4.5, 11)}
{arrow(ex, ey + R + 36, ex, ey + R + 8, BLUSH, 4.5, 11)}
<circle cx="{mx}" cy="{my}" r="26" fill="url(#moon)" stroke="{INK}" stroke-width="4"/>
<circle cx="{mx - 8}" cy="{my - 6}" r="5" fill="#b9c8ce"/><circle cx="{mx + 9}" cy="{my + 8}" r="3.5" fill="#b9c8ce"/>
{arrow(mx - 32, my - 40, ex + 70, ey - 52, GOLD, 4, 11)}
{sparkle(330, 90, 9, GOLD, 0.8)}{sparkle(60, 330, 8, SKY, 0.9)}
"""
    return thumb(body, defs)


def geodynamics():
    left, right, top, plate, bottom = 44, 356, 96, 136, 318
    mid = (left + right) / 2
    defs = (grad_v("mantle", "#f6dcc9", "#e9a98f") + grad_v("plate", "#dfeef3", SKY)
            + f'<clipPath id="slab"><rect x="{left}" y="{top}" width="{right - left}" height="{bottom - top}" rx="12"/></clipPath>')

    def cell(cx, direction):
        rx, ry, cy = 58, 62, 232
        start, sweep = (-60 if direction > 0 else -120), 300  # mirror images of each other
        points = [(cx + rx * math.cos(math.radians(start + direction * sweep * t / 60)),
                   cy + ry * math.sin(math.radians(start + direction * sweep * t / 60))) for t in range(61)]
        (x1, y1), (x2, y2) = points[-2], points[-1]
        return (f'<path d="{poly_path(points)}" fill="none" stroke="{INK}" stroke-width="4.5" stroke-linecap="round"/>'
                + head(x2, y2, math.degrees(math.atan2(y2 - y1, x2 - x1)), INK, 4.5, 12))

    body = f"""
<g clip-path="url(#slab)">
<rect x="{left}" y="{top}" width="{right - left}" height="{bottom - top}" fill="url(#mantle)"/>
<path d="M{n(mid - 26)} {bottom}C{n(mid - 22)} 250 {n(mid - 12)} 190 {n(mid)} {plate}C{n(mid + 12)} 190 {n(mid + 22)} 250 {n(mid + 26)} {bottom}Z" fill="{GOLD}" fill-opacity="0.55"/>
<rect x="{left}" y="{top}" width="{right - left}" height="{plate - top}" fill="url(#plate)"/>
<path d="M{left} {plate}H{right}" stroke="{INK}" stroke-width="3.5"/>
<path d="M{n(mid)} {top}V{plate}" stroke="{INK}" stroke-width="3.5" stroke-dasharray="6 5"/>
</g>
{cell(mid - 82, -1)}{cell(mid + 82, 1)}
{arrow(mid - 22, top - 20, mid - 86, top - 20, BLUSH, 4.5, 12)}
{arrow(mid + 22, top - 20, mid + 86, top - 20, BLUSH, 4.5, 12)}
<rect x="{left}" y="{top}" width="{right - left}" height="{bottom - top}" rx="12" fill="none" stroke="{INK}" stroke-width="4.5"/>
{sparkle(338, 348, 8, GOLD, 0.8)}
"""
    return thumb(body, defs)


def remote_sensing():
    cx, cy, R = 200, 560, 290
    sx, sy = 132, 112
    fx, fw = 226, 54
    ground = cy - math.sqrt(R * R - (fx - cx) ** 2)
    defs = (grad_v("land", "#e3f1f5", SKY) + grad_v("beam", GOLD, GOLD, 0.42, 0.06)
            + f'<clipPath id="frame"><rect x="30" y="60" width="340" height="280" rx="14"/></clipPath>')
    swath = [(x, cy - math.sqrt(R * R - (x - cx) ** 2)) for x in range(fx - fw, fx + fw + 1, 4)]
    panels = "".join(f'<rect x="{n(x)}" y="-9" width="30" height="18" rx="2" fill="{SKY}" stroke="{INK}" stroke-width="3"/>'
                     f'<path d="M{n(x + 10)} -9V9M{n(x + 20)} -9V9" stroke="{INK}" stroke-width="1.5"/>' for x in (-48, 18))
    waves = "".join(f'<path d="M{n(fx - 60 - 9 * k)} {n(ground - 34 - 20 * k)}q{n(8 + 5 * k)} {n(-11 - 6 * k)} {n(26 + 14 * k)} {n(-3 - 2 * k)}" '
                    f'fill="none" stroke="{BLUSH}" stroke-width="3.5" stroke-linecap="round" opacity="{n(1 - 0.25 * k)}"/>' for k in range(3))
    body = f"""
<g clip-path="url(#frame)">
<circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#land)" stroke="{INK}" stroke-width="4.5"/>
<path d="M{sx} {sy}{''.join(f'L{n(x)} {n(y)}' for x, y in swath)}Z" fill="url(#beam)"/>
<path d="M{sx} {sy}L{n(swath[0][0])} {n(swath[0][1])}M{sx} {sy}L{n(swath[-1][0])} {n(swath[-1][1])}" stroke="{GOLD}" stroke-width="3" stroke-dasharray="6 6"/>
<path d="{poly_path(swath)}" fill="none" stroke="{BLUSH}" stroke-width="6" stroke-linecap="round"/>
</g>
{waves}
<g transform="translate({sx} {sy}) rotate(-24)">
{panels}
<rect x="-18" y="-15" width="36" height="30" rx="6" fill="{CARD}" stroke="{INK}" stroke-width="4"/>
<circle cx="0" cy="22" r="7" fill="{GOLD}" stroke="{INK}" stroke-width="3"/>
</g>
{sparkle(322, 104, 9, GOLD, 0.8)}{sparkle(286, 152, 6, SKY, 0.9)}
"""
    return thumb(body, defs)


def astrophysics():
    defs = (grad_v("accretion", "#fbebd2", BLUSH, 0.95, 0.9)
            + grad_v("horizon", INK, "#183340"))
    body = f"""
<g transform="rotate(-20 200 200)">
<ellipse cx="200" cy="200" rx="155" ry="63" fill="{BLUSH}" fill-opacity="0.1"/>
<ellipse cx="200" cy="200" rx="153" ry="61" fill="none" stroke="{BLUSH}" stroke-opacity="0.55" stroke-width="3"/>
<ellipse cx="200" cy="200" rx="129" ry="44" fill="url(#accretion)" stroke="{GOLD}" stroke-width="3.5"/>
<path d="M107 183C125 133 168 110 200 110S275 133 293 183" fill="none" stroke="{BLUSH}" stroke-width="4.5" stroke-linecap="round"/>
<circle cx="200" cy="200" r="56" fill="url(#horizon)" stroke="{GOLD}" stroke-width="5"/>
<path d="M74 200C81 231 144 248 200 248S319 231 326 200" fill="none" stroke="{GOLD}" stroke-width="9" stroke-linecap="round"/>
<path d="M86 211C110 231 154 240 200 240S290 231 314 211" fill="none" stroke="#fff5db" stroke-width="3" stroke-linecap="round"/>
{dot(94, 226, 6, GOLD)}{dot(318, 234, 5, BLUSH)}
</g>
{sparkle(77, 112, 11, TEAL, 0.7)}{sparkle(330, 102, 13, GOLD, 0.9)}
{sparkle(306, 291, 10, SKY, 0.9)}{sparkle(98, 287, 6, BLUSH, 0.8)}
"""
    return thumb(body, defs)


def atmospheric_science():
    defs = grad_v("air", "#edf7fa", SKY, 0.82, 0.46) + glass("balloon")
    body = f"""
<rect x="52" y="80" width="296" height="238" rx="16" fill="url(#air)" stroke="{INK}" stroke-width="4.5"/>
<path d="M55 157H345V223H55Z" fill="{BLUSH}" fill-opacity="0.13"/>
<path d="M64 157H336M64 223H336" stroke="{TEAL}" stroke-opacity="0.56" stroke-width="2.5" stroke-dasharray="7 8"/>
<path d="M62 286Q100 279 123 294T201 286V302Q201 313 191 314H65Z" fill="{TEAL}" fill-opacity="0.17"/>
<path d="M67 254Q62 238 80 234Q82 214 106 217Q125 216 131 235Q151 232 156 247Q158 256 146 257H79Z" fill="{CARD}" stroke="{TEAL}" stroke-width="3.5"/>
<path d="M103 129A27 27 0 1 1 156 129C156 149 142 163 130 177C116 163 103 149 103 129Z" fill="url(#balloon)" stroke="{INK}" stroke-width="4.5"/>
<path d="M119 116Q111 129 123 149" fill="none" stroke="white" stroke-width="3.5" stroke-linecap="round"/>
<path d="M130 177V192" stroke="{INK}" stroke-width="3.5"/>
<rect x="122" y="191" width="16" height="15" rx="3" fill="{GOLD}" stroke="{INK}" stroke-width="3"/>
<path d="M198 99V296H327" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>
<path d="M306 296L234 223L282 157L250 104" fill="none" stroke="{BLUSH}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>
{dot(234, 223, 7, TEAL)}{dot(282, 157, 7, GOLD)}
{sparkle(322, 111, 9, GOLD)}
"""
    return thumb(body, defs)


def geochemistry():
    defs = grad_v("mineral", "#e9f4f6", "#a2cbd9") + grad_v("facet", "#f8e5ed", BLUSH, 0.9, 0.65)
    body = f"""
<ellipse cx="123" cy="297" rx="80" ry="13" fill="{INK}" fill-opacity="0.08"/>
<path d="M48 219L79 170L129 183L176 162L195 218L167 277L118 294L63 275Z" fill="url(#mineral)" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>
<path d="M48 219L116 225L129 183M116 225L118 294M116 225L195 218L167 277" fill="none" stroke="{TEAL}" stroke-width="3.5" stroke-linejoin="round"/>
<path d="M74 227L95 193L129 183L148 200L124 229Z" fill="url(#facet)" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>
<path d="M95 193L112 209L148 200M112 209L106 226" fill="none" stroke="{BLUSH}" stroke-width="3"/>
{dot(149, 246, 7, GOLD)}{dot(88, 254, 5, BLUSH)}
{arrow(120, 116, 103, 187, GOLD, 4.5, 11)}
<path d="M128 194C164 121 196 116 222 117" fill="none" stroke="{GOLD}" stroke-width="3.5" stroke-dasharray="6 7"/>
{head(228, 117, 0, GOLD, 4.5, 11)}
<rect x="230" y="91" width="127" height="160" rx="12" fill="{CARD}" stroke="{INK}" stroke-width="4.5"/>
<path d="M246 222V118M246 222H343" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>
<path d="M250 219H255L262 178L268 219H275L287 126L299 219H308L318 158L326 219H340" fill="none" stroke="{TEAL}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
{dot(287, 126, 7, BLUSH)}
{sparkle(336, 285, 10, SKY, 0.85)}
"""
    return thumb(body, defs)


def geophysical_inversion():
    grid = "".join(
        f'<path d="M{x} 205V313"/>' for x in range(77, 337, 26)
    ) + "".join(
        f'<path d="M51 {y}H349"/>' for y in (232, 259, 286)
    )
    readings = [(68, 143), (103, 136), (135, 104), (170, 89), (202, 112),
                (230, 131), (260, 153), (290, 147), (324, 140)]
    defs = (grad_v("model", "#edf6f8", "#d5e8ef")
            + '<clipPath id="model-grid"><rect x="51" y="205" width="298" height="108" rx="12"/></clipPath>')
    body = f"""
<path d="M51 145H349" fill="none" stroke="{MUTED}" stroke-width="3" stroke-dasharray="5 7"/>
<path d="M68 142C120 144 132 89 170 91S245 160 271 152S310 139 324 140" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
{"".join(dot(x, y, 5.5, GOLD, CARD, 2.5) for x, y in readings)}
<g clip-path="url(#model-grid)">
<rect x="51" y="205" width="298" height="108" fill="url(#model)"/>
<ellipse cx="159" cy="252" rx="76" ry="28" fill="{BLUSH}" fill-opacity="0.48" transform="rotate(-14 159 252)"/>
<ellipse cx="159" cy="252" rx="48" ry="17" fill="{BLUSH}" fill-opacity="0.75" transform="rotate(-14 159 252)"/>
<ellipse cx="159" cy="252" rx="22" ry="8" fill="{GOLD}" transform="rotate(-14 159 252)"/>
<ellipse cx="265" cy="279" rx="56" ry="24" fill="{TEAL}" fill-opacity="0.38" transform="rotate(19 265 279)"/>
<ellipse cx="265" cy="279" rx="31" ry="12" fill="{TEAL}" fill-opacity="0.55" transform="rotate(19 265 279)"/>
<g stroke="{INK}" stroke-opacity="0.24" stroke-width="1.8">{grid}</g>
</g>
<rect x="51" y="205" width="298" height="108" rx="12" fill="none" stroke="{INK}" stroke-width="4.5"/>
{arrow(158, 165, 158, 194, BLUSH, 4.5, 11)}
{arrow(264, 193, 264, 166, TEAL, 4.5, 11)}
{sparkle(328, 93, 10, SKY, 0.9)}
"""
    return thumb(body, defs)


def oceanography_and_hydrology():
    defs = grad_v("sea", "#d8eef3", SKY) + grad_v("land", "#eff4ea", "#a7c6bd")
    body = f"""
<path d="M41 235H359V305Q359 316 348 316H53Q41 316 41 304Z" fill="url(#sea)" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>
<path d="M41 305V244L76 206L108 216L148 164L194 223L227 235Q205 254 191 316H53Q41 316 41 305Z" fill="url(#land)" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>
<path d="M123 196L148 164L172 194L159 190L149 200L138 188Z" fill="{CARD}" stroke="{TEAL}" stroke-width="2.5" stroke-linejoin="round"/>
<path d="M149 199C148 219 184 217 178 233S210 241 228 238" fill="none" stroke="{TEAL}" stroke-width="6" stroke-linecap="round"/>
<path d="M69 267C93 255 119 265 125 276S162 301 195 284" fill="none" stroke="{TEAL}" stroke-opacity="0.58" stroke-width="3" stroke-dasharray="5 7"/>
<path d="M229 274Q259 257 284 275Q311 287 336 265" fill="none" stroke="{TEAL}" stroke-width="4.5" stroke-linecap="round"/>
{head(336, 265, -40, TEAL, 4.5, 12)}
<path d="M295 218C314 150 277 103 221 110C210 112 195 118 184 123" fill="none" stroke="{GOLD}" stroke-width="4" stroke-dasharray="6 8" stroke-linecap="round"/>
{head(184, 123, 154, GOLD, 4.5, 12)}
<path d="M98 136Q89 123 103 118Q105 99 126 96Q145 92 153 111Q173 108 176 122Q180 137 167 139H108Z" fill="{CARD}" stroke="{INK}" stroke-width="4"/>
<path d="M111 151L103 168M130 151L122 168M148 151L142 163" fill="none" stroke="{TEAL}" stroke-width="3.5" stroke-linecap="round"/>
<path d="M248 248Q257 244 266 248T284 248M306 246Q315 242 324 246T342 246" fill="none" stroke="white" stroke-width="3.5" stroke-linecap="round"/>
{sparkle(326, 112, 12, GOLD, 0.88)}
"""
    return thumb(body, defs)


def plasma_physics():
    def trajectory(start, end, cycles, amplitude, y, phase):
        return [(start + (end - start) * step / 104,
                 y + amplitude * math.sin(cycles * math.tau * step / 104 + phase))
                for step in range(105)]

    ions = trajectory(58, 338, 2.2, 62, 201, 0)
    electrons = trajectory(58, 338, 4.4, 34, 201, math.pi)
    field = "".join(
        f'<path d="M46 {y}H350" stroke="{MUTED}" stroke-width="2.5" stroke-dasharray="7 8"/>'
        + head(355, y, 0, TEAL, 3, 10) for y in (112, 200, 288)
    )
    body = f"""
<path d="M54 200C69 125 160 114 205 122S336 153 347 200C335 249 255 294 178 280S70 253 54 200Z" fill="{SKY}" fill-opacity="0.16"/>
{field}
<path d="{poly_path(ions)}" fill="none" stroke="{BLUSH}" stroke-width="5" stroke-linecap="round"/>
<path d="{poly_path(electrons)}" fill="none" stroke="{TEAL}" stroke-width="4" stroke-linecap="round"/>
{dot(*ions[33], 13, BLUSH)}{dot(*electrons[79], 9, TEAL)}
<path d="M{n(ions[33][0] - 4)} {n(ions[33][1])}h8m-4 -4v8" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>
<path d="M{n(electrons[79][0] - 3)} {n(electrons[79][1])}h6" stroke="white" stroke-width="2.4" stroke-linecap="round"/>
{dot(*ions[-1], 6, GOLD)}{dot(*electrons[12], 5, TEAL)}
{sparkle(73, 284, 10, GOLD, 0.8)}
"""
    return thumb(body)


def seismic_exploration():
    defs = (grad_v("sediment", "#f4e6d4", "#e4c7ad")
            + grad_v("bedrock", "#d5e7ed", SKY))
    receivers = "".join(
        f'<path d="M{x - 10} 142L{x} 126L{x + 10} 142Z" fill="{CARD}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
        for x in (154, 208, 262, 316)
    )
    body = f"""
<path d="M44 142H356V300Q356 316 341 316H59Q44 316 44 300Z" fill="url(#sediment)" stroke="{INK}" stroke-width="4.5"/>
<path d="M46 240C105 223 152 222 205 233S310 252 354 232V301Q354 314 340 314H60Q46 314 46 301Z" fill="url(#bedrock)"/>
<path d="M46 240C105 223 152 222 205 233S310 252 354 232" fill="none" stroke="{INK}" stroke-width="4.5"/>
<path d="M46 281C111 263 176 265 228 273S321 291 354 275" fill="none" stroke="{TEAL}" stroke-opacity="0.55" stroke-width="3.5"/>
<path d="M82 146L134 225L208 145M82 146L174 227L262 145M82 146L212 235L316 145" fill="none" stroke="{BLUSH}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
{head(201, 153, -47, BLUSH, 4, 10)}{head(253, 153, -43, BLUSH, 4, 10)}
{head(306, 154, -41, BLUSH, 4, 10)}
{dot(134, 225, 6, GOLD)}{dot(174, 227, 6, GOLD)}{dot(212, 235, 6, GOLD)}
{receivers}
<path d="M82 101V132M67 109L76 132M97 109L88 132" fill="none" stroke="{GOLD}" stroke-width="3.6" stroke-linecap="round"/>
{dot(82, 143, 9, GOLD, INK, 3)}
{sparkle(335, 98, 10, SKY, 0.9)}
"""
    return thumb(body, defs)


def space_particle_and_field_detection_payload():
    defs = grad_v("housing", "#eef7f9", "#abcbd5")
    body = f"""
<g transform="rotate(24 201 200)">
<path d="M124 188H263L282 209V252L262 280H124Z" fill="url(#housing)" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>
<path d="M132 194H244V273H132Z" fill="{CARD}" fill-opacity="0.56"/>
<path d="M150 194V274M188 194V274M231 194V274" fill="none" stroke="{SKY}" stroke-width="3" stroke-dasharray="5 6"/>
<ellipse cx="265" cy="234" rx="14" ry="45" fill="{TEAL}" fill-opacity="0.28" stroke="{INK}" stroke-width="4"/>
<ellipse cx="122" cy="234" rx="20" ry="46" fill="{CARD}" stroke="{INK}" stroke-width="4.5"/>
<ellipse cx="122" cy="234" rx="10" ry="31" fill="{SKY}" fill-opacity="0.65" stroke="{TEAL}" stroke-width="3"/>
<path d="M44 205L121 221L183 225L248 227M43 261L121 241L185 246L248 250" fill="none" stroke="{BLUSH}" stroke-width="4" stroke-linecap="round"/>
{head(247, 227, 2, BLUSH, 4, 10)}{head(247, 250, 3, BLUSH, 4, 10)}
{dot(185, 246, 6, GOLD)}{dot(183, 225, 6, GOLD)}
</g>
<path d="M243 222L301 146V114M262 235L326 163V130" fill="none" stroke="{TEAL}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
{dot(301, 113, 7, GOLD, INK, 2.5)}{dot(326, 129, 7, SKY, INK, 2.5)}
<path d="M286 102Q309 82 334 103M298 88Q325 70 350 96" fill="none" stroke="{BLUSH}" stroke-width="3" stroke-linecap="round"/>
{sparkle(69, 127, 9, GOLD, 0.85)}
"""
    return thumb(body, defs)


def space_physics():
    defs = (glass("planet")
            + grad_v("cavity", "#d3e9ef", "#bbdce6", 0.55, 0.52)
            + '<clipPath id="planet-disk"><circle cx="160" cy="204" r="38"/></clipPath>')
    body = f"""
<path d="M348 132C248 131 205 102 152 119C77 145 76 262 152 286C212 307 270 274 348 275Z" fill="url(#cavity)" stroke="{TEAL}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M130 100C12 129 10 280 129 305" fill="none" stroke="{BLUSH}" stroke-width="4" stroke-dasharray="7 7" stroke-linecap="round"/>
<g fill="none" stroke="{TEAL}" stroke-width="3.3" stroke-linecap="round">
<path d="M160 172C121 145 105 180 115 203C124 226 135 240 155 234"/>
<path d="M154 172C177 147 212 142 249 161C283 178 317 180 346 178"/>
<path d="M153 235C193 273 220 257 255 243C294 225 319 228 346 228"/>
<path d="M171 177C209 170 233 177 263 191C289 203 320 205 347 204"/>
</g>
<circle cx="160" cy="204" r="38" fill="url(#planet)" stroke="{INK}" stroke-width="4.5"/>
<g clip-path="url(#planet-disk)" fill="{TEAL}" fill-opacity="0.39">
<path d="M130 177L151 174L159 188L178 191L169 207L150 213L144 194L132 191Z"/>
<path d="M163 223L180 214L196 222L190 239H166Z"/>
</g>
{arrow(34, 141, 70, 141, GOLD, 4, 11)}{arrow(25, 182, 59, 182, GOLD, 4, 11)}
{arrow(25, 223, 59, 223, GOLD, 4, 11)}{arrow(34, 263, 72, 263, GOLD, 4, 11)}
{sparkle(319, 101, 11, BLUSH, 0.8)}
"""
    return thumb(body, defs)


def spacecraft_orbit_and_attitude_control():
    defs = glass("orbital-body") + grad_v("panel", "#d3eaf0", SKY)
    body = f"""
<ellipse cx="187" cy="209" rx="153" ry="70" fill="{TEAL}" fill-opacity="0.08" stroke="{TEAL}" stroke-width="3.5" stroke-dasharray="7 7" transform="rotate(-27 187 209)"/>
<circle cx="173" cy="212" r="63" fill="url(#orbital-body)" stroke="{INK}" stroke-width="4.5"/>
<path d="M113 215Q174 231 233 209M137 169Q170 184 209 170M136 250Q174 259 213 244" fill="none" stroke="{TEAL}" stroke-width="2.5" stroke-opacity="0.5"/>
<ellipse cx="174" cy="212" rx="30" ry="60" fill="none" stroke="{TEAL}" stroke-width="2.5" stroke-opacity="0.5"/>
<g transform="rotate(-27 187 209)">
<path d="M34 209A153 70 0 0 0 340 209" fill="none" stroke="{TEAL}" stroke-width="4" stroke-linecap="round"/>
{head(240, 275, -10, TEAL, 4, 12)}
</g>
<g transform="translate(271 116) rotate(-16)">
<path d="M-51 0H51" stroke="{INK}" stroke-width="4"/>
<rect x="-63" y="-12" width="43" height="24" rx="3" fill="url(#panel)" stroke="{INK}" stroke-width="3.5"/>
<rect x="20" y="-12" width="43" height="24" rx="3" fill="url(#panel)" stroke="{INK}" stroke-width="3.5"/>
<path d="M-49 -11V11M-34 -11V11M34 -11V11M49 -11V11" stroke="{TEAL}" stroke-width="2"/>
<rect x="-19" y="-19" width="38" height="38" rx="7" fill="{CARD}" stroke="{INK}" stroke-width="4"/>
{dot(0, 0, 6, GOLD, INK, 2)}
</g>
{arrow(271, 116, 271, 76, TEAL, 3.6, 10)}
{arrow(271, 116, 319, 149, GOLD, 3.6, 10)}
{arrow(271, 116, 245, 155, BLUSH, 3.6, 10)}
<path d="M310 80Q326 90 329 109" fill="none" stroke="{BLUSH}" stroke-width="3.6" stroke-linecap="round"/>
{head(329, 111, 77, BLUSH, 3.6, 10)}
{sparkle(69, 127, 11, SKY, 0.9)}
"""
    return thumb(body, defs)


def synoptic_meteorology():
    defs = '<clipPath id="weather-map"><rect x="43" y="80" width="314" height="240" rx="15"/></clipPath>'
    body = f"""
<rect x="43" y="80" width="314" height="240" rx="15" fill="{CARD}" stroke="{INK}" stroke-width="4.5"/>
<g clip-path="url(#weather-map)">
<path d="M194 79L179 112L193 144L184 176L225 195L258 178L263 214L302 229L301 274L324 299L355 312V79Z" fill="{SKY}" fill-opacity="0.28" stroke="{TEAL}" stroke-opacity="0.4" stroke-width="3.5"/>
<g fill="none" stroke="{SLATE}" stroke-width="2.7" stroke-opacity="0.78">
<path d="M21 245C35 147 142 92 250 105C303 111 351 138 378 174"/>
<path d="M25 281C42 181 140 117 238 128C288 134 334 159 359 192"/>
<path d="M30 319C52 210 140 146 225 155C273 160 319 180 348 229"/>
<path d="M56 330C76 228 154 173 216 181C263 187 305 206 327 253"/>
<path d="M104 307C118 240 173 204 217 208C253 211 279 229 289 263"/>
<path d="M152 287C167 233 218 224 241 247C263 269 245 294 215 297C191 300 168 291 171 271C174 254 199 246 218 255"/>
</g>
<path d="M157 173C141 199 124 220 110 243S86 280 61 304" fill="none" stroke="{TEAL}" stroke-width="5" stroke-linecap="round"/>
<path d="M136 203L156 206L146 189ZM118 230L138 233L128 215ZM100 258L121 259L109 242ZM80 283L101 284L90 269Z" fill="{TEAL}"/>
<path d="M157 173C190 160 230 166 264 153Q302 139 334 119" fill="none" stroke="{BLUSH}" stroke-width="5" stroke-linecap="round"/>
<path d="M181 166A11 11 0 0 1 203 165M220 162A11 11 0 0 1 242 159M256 155A11 11 0 0 1 277 148M293 142A11 11 0 0 1 313 132" fill="{BLUSH}"/>
{dot(157, 173, 7, GOLD)}
</g>
{sparkle(318, 278, 9, GOLD, 0.88)}
"""
    return thumb(body, defs)


# ==================================================== electronic engineering
def signals():
    def s(x):
        w = (x - 56) / 288 * 4 * math.pi
        return 26 * math.sin(w) + 13 * math.sin(3 * w) + 7 * math.sin(5 * w)

    wave = [(x, 140 - s(x)) for x in range(56, 345, 2)]
    stems = "".join(
        f'<path d="M{x} 316V{316 - h}" stroke="{c}" stroke-width="6" stroke-linecap="round"/>{dot(x, 316 - h, 9, c)}'
        for x, h, c in ((120, 74, TEAL), (200, 38, BLUSH), (280, 21, GOLD))
    )
    body = f"""
<rect x="38" y="78" width="324" height="124" rx="16" fill="#ffffff" fill-opacity="0.72" stroke="#d3e3e9"/>
<path d="M52 140H348" stroke="#d3e3e9" stroke-width="2"/>
<path d="{poly_path(wave)}" fill="none" stroke="{INK}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
{arrow(200, 210, 200, 240, GOLD, 5, 11)}
<path d="M60 316H340" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>
{stems}
{sparkle(346, 52, 8, SKY, 0.9)}
"""
    return thumb(body)


def zigzag(x0, x1, y, teeth=6, amp=11):
    step = (x1 - x0) / (teeth * 2)
    pts_ = [(x0, y)] + [(x0 + step * (2 * i + 1), y + (amp if i % 2 else -amp)) for i in range(teeth * 2 - 1)] + [(x1, y)]
    return poly_path(pts_)


def analog_circuits():
    tri = [(165, 125), (165, 275), (295, 200)]
    sine_in = [(40 + t, 118 - 9 * math.sin(t / 60 * 2 * math.pi)) for t in range(0, 61, 2)]
    sine_out = [(304 + t, 262 + 16 * math.sin(t / 66 * 2 * math.pi)) for t in range(0, 67, 2)]
    defs = grad_v("amp", "#eef6f9", "#c3dce5")
    body = f"""
<g fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">
<path d="M34 160H64"/><path d="{zigzag(64, 124, 160)}"/><path d="M124 160H165"/>
<path d="M165 240H134V292"/><path d="M116 292H152M123 302H145M131 312H137"/>
<path d="M145 160V88H196"/><path d="{zigzag(196, 266, 88)}"/><path d="M266 88H322V200"/>
<path d="M295 200H366"/>
</g>
<path d="{poly_path(tri)}Z" fill="url(#amp)" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>
<path d="M176 160H192M176 240H192M184 232V248" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/>
{dot(145, 160, 6.5, INK, "#ffffff", 2)}{dot(322, 200, 6.5, INK, "#ffffff", 2)}{dot(34, 160, 7, CARD, INK, 3)}{dot(366, 200, 7, CARD, INK, 3)}
<path d="{poly_path(sine_in)}" fill="none" stroke="{BLUSH}" stroke-width="4" stroke-linecap="round"/>
<path d="{poly_path(sine_out)}" fill="none" stroke="{TEAL}" stroke-width="4.5" stroke-linecap="round"/>
{sparkle(330, 330, 9, GOLD, 0.8)}
"""
    return thumb(body, defs)


def digital_circuits():
    def and_gate(x, y):
        return f"M{x} {y}H{x + 36}A35 35 0 0 1 {x + 36} {y + 70}H{x}Z"

    def or_gate(x, y):
        return f"M{x} {y}Q{x + 26} {y + 35} {x} {y + 70}Q{x + 52} {y + 70} {x + 86} {y + 35}Q{x + 52} {y} {x} {y}Z"

    clock = "M40 344" + "".join(f"H{x}V{326 if i % 2 == 0 else 344}" for i, x in enumerate(range(72, 361, 32)))
    defs = grad_v("gate", "#ffffff", "#cfe3ea")
    body = f"""
<g fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">
<path d="M44 122H92M44 158H92M44 242H104M44 278H104"/>
<path d="M163 140H206V182H236M180 260H214V218H236"/>
<path d="M307 200H332"/>
</g>
<path d="{and_gate(92, 105)}" fill="url(#gate)" stroke="{INK}" stroke-width="4.5"/>
<path d="{or_gate(94, 225)}" fill="url(#gate)" stroke="{INK}" stroke-width="4.5"/>
<path d="{and_gate(236, 165)}" fill="url(#gate)" stroke="{INK}" stroke-width="4.5"/>
{dot(44, 122, 7.5, GOLD, "#ffffff", 2.5)}{dot(44, 158, 7.5, GOLD, "#ffffff", 2.5)}{dot(44, 242, 7.5, CARD, INK, 3)}{dot(44, 278, 7.5, GOLD, "#ffffff", 2.5)}
<circle cx="348" cy="200" r="26" fill="{GOLD}" fill-opacity="0.22"/>{dot(348, 200, 14, GOLD, "#ffffff", 4)}
<path d="{clock}" fill="none" stroke="{TEAL}" stroke-width="3.5" stroke-linejoin="round" stroke-opacity="0.85"/>
{sparkle(340, 76, 9, BLUSH, 0.8)}
"""
    return thumb(body, defs)


def antenna_engineering():
    cx, cy = 200, 200
    lobes = []
    for direction, color in ((-1, BLUSH), (1, TEAL)):
        points = []
        for step in range(61):
            angle = -math.pi / 2 + math.pi * step / 60
            radius = 132 * max(0, math.cos(angle)) ** 0.8
            points.append((cx + direction * radius * math.cos(angle), cy + radius * math.sin(angle)))
        lobes.append(
            f'<path d="{poly_path(points)}Z" fill="{color}" fill-opacity="0.20" '
            f'stroke="{color}" stroke-width="5" stroke-linejoin="round"/>'
        )
    rings = "".join(f'<circle cx="200" cy="200" r="{radius}"/>' for radius in (38, 76, 114, 128))
    body = f"""
<g fill="none" stroke="{MUTED}" stroke-width="1.6" stroke-opacity="0.45">{rings}</g>
<path d="M57 200H343M200 72V328M110 110L290 290M110 290L290 110" stroke="{MUTED}" stroke-opacity="0.5" stroke-width="2" stroke-dasharray="5 6"/>
{"".join(lobes)}
<path d="M200 123V182M200 218V277" stroke="{CARD}" stroke-width="17" stroke-linecap="round"/>
<path d="M200 123V182M200 218V277" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>
{dot(200, 200, 10, GOLD, CARD, 3.5)}
{dot(68, 200, 7, BLUSH)}{dot(332, 200, 7, TEAL)}
{sparkle(321, 111, 9, GOLD, 0.9)}
"""
    return thumb(body)


def digital_image_processing():
    pixels = (
        "sssssss",
        "sggssss",
        "sggstss",
        "ssstttk",
        "sstttkk",
        "stttkkk",
        "tttkkkk",
    )
    colors = {"s": "#d9edf3", "g": GOLD, "t": SKY, "k": TEAL}
    tiles = "".join(
        f'<rect x="{44 + 18 * column}" y="{137 + 18 * row}" width="18" height="18" '
        f'fill="{colors[pixel]}" stroke="{CARD}" stroke-width="1.1"/>'
        for row, line in enumerate(pixels)
        for column, pixel in enumerate(line)
    )
    defs = (grad_v("sky", "#eef8fb", "#c1e1ea")
            + '<clipPath id="image"><rect x="230" y="137" width="126" height="126" rx="5"/></clipPath>')
    body = f"""
<rect x="38" y="131" width="138" height="138" rx="11" fill="{CARD}" stroke="{INK}" stroke-width="4"/>
{tiles}
{arrow(185, 200, 215, 200, GOLD, 4.5, 12)}
<rect x="224" y="131" width="138" height="138" rx="11" fill="{CARD}" stroke="{INK}" stroke-width="4"/>
<g clip-path="url(#image)">
<rect x="230" y="137" width="126" height="126" fill="url(#sky)"/>
<circle cx="265" cy="171" r="18" fill="{GOLD}" fill-opacity="0.86"/>
<path d="M225 245L294 180L351 244V268H225Z" fill="{SKY}"/>
<path d="M265 269L332 200L362 232V269Z" fill="{TEAL}"/>
<path d="M230 240L294 180L314 202M277 257L332 200L356 225" fill="none" stroke="{INK}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>
</g>
{sparkle(347, 105, 9, BLUSH, 0.9)}{sparkle(61, 298, 8, SKY, 0.9)}
"""
    return thumb(body, defs)


def information_theory():
    leaves = (
        (73, 187, 22, TEAL, (0,)),
        (160, 253, 18, BLUSH, (1, 0)),
        (253, 283, 15, SKY, (1, 1, 0)),
        (335, 283, 13, GOLD, (1, 1, 1)),
    )
    symbols = []
    for x, y, radius, color, code in leaves:
        symbols.append(dot(x, y, radius, color, CARD, 4))
        for index, bit in enumerate(code):
            px = x + (index - (len(code) - 1) / 2) * 13
            symbols.append(dot(px, y + radius + 17, 4.2, INK if bit else CARD, INK, 1.8))
    body = f"""
<g fill="none" stroke-linecap="round" stroke-linejoin="round">
<path d="M181 103C143 112 105 141 73 187" stroke="{TEAL}" stroke-opacity="0.65" stroke-width="12"/>
<path d="M181 103C205 118 228 139 240 165" stroke="{INK}" stroke-opacity="0.52" stroke-width="10"/>
<path d="M240 165Q189 186 160 253" stroke="{BLUSH}" stroke-opacity="0.75" stroke-width="8"/>
<path d="M240 165Q272 183 292 220" stroke="{INK}" stroke-opacity="0.60" stroke-width="6"/>
<path d="M292 220L253 283" stroke="{SKY}" stroke-width="5"/>
<path d="M292 220L335 283" stroke="{GOLD}" stroke-width="4"/>
</g>
{dot(181, 103, 16, CARD, INK, 4.5)}
{dot(240, 165, 11, CARD, INK, 4)}{dot(292, 220, 9, CARD, INK, 3.5)}
{"".join(symbols)}
{sparkle(81, 112, 9, SKY, 0.9)}{sparkle(331, 155, 9, GOLD, 0.8)}
"""
    return thumb(body)


def microwave_engineering():
    # A cutaway shows the field inside a rectangular waveguide.
    wave = [(118 + 151 * step / 100,
             230 - 68 * step / 100 - 31 * math.sin(4 * math.pi * step / 100))
            for step in range(101)]
    defs = grad_v("wall", "#eef7fa", SKY, 0.72, 0.42)
    body = f"""
<path d="M60 175L211 107H329L178 175Z" fill="{SKY}" fill-opacity="0.14"/>
<path d="M178 175L329 107V217L178 285Z" fill="url(#wall)"/>
<path d="M60 285L211 217H329L178 285Z" fill="{TEAL}" fill-opacity="0.20"/>
<path d="M60 175L211 107H329V217L178 285H60ZM178 175L329 107M178 175V285" fill="none" stroke="{INK}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M211 107V217L60 285M211 217H329" fill="none" stroke="{MUTED}" stroke-opacity="0.72" stroke-width="2.5" stroke-dasharray="7 6"/>
<path d="M118 230L269 162" fill="none" stroke="{INK}" stroke-opacity="0.45" stroke-width="2.5" stroke-dasharray="5 6"/>
<path d="{poly_path(wave)}" fill="none" stroke="{CARD}" stroke-width="11" stroke-opacity="0.82" stroke-linecap="round" stroke-linejoin="round"/>
<path d="{poly_path(wave)}" fill="none" stroke="{GOLD}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>
{arrow(268, 161, 293, 150, TEAL, 4, 11)}
<path d="M60 175H178V285H60ZM72 187V273H166V187Z" fill="{CARD}" fill-rule="evenodd" stroke="{INK}" stroke-width="3.3" stroke-linejoin="round"/>
{sparkle(316, 258, 8, GOLD, 0.9)}{sparkle(91, 115, 9, BLUSH, 0.8)}
"""
    return thumb(body, defs)


def principles_of_communication():
    phases = ((45, TEAL), (135, BLUSH), (315, GOLD), (225, SKY))
    constellation = []
    pulses = []
    for index, (angle, color) in enumerate(phases):
        phase = math.radians(angle)
        x = 110 + 47 * math.cos(phase)
        y = 200 - 47 * math.sin(phase)
        constellation.append(dot(x, y, 10, color, CARD, 3))
        start = 230 + 31 * index
        wave = [(start + step, 212 - 28 * math.cos(math.pi * step / 15 + phase)) for step in range(31)]
        pulses.append(f'<path d="{poly_path(wave)}" fill="none" stroke="{color}" stroke-width="4.7" stroke-linecap="round" stroke-linejoin="round"/>')
        pulses.append(dot(start + 15, 157, 6, color, CARD, 2))
    body = f"""
<rect x="40" y="130" width="140" height="140" rx="14" fill="{CARD}" fill-opacity="0.85" stroke="{INK}" stroke-width="3.5"/>
<path d="M57 200H163M110 147V253" stroke="{MUTED}" stroke-width="2.6"/>
<circle cx="110" cy="200" r="47" fill="none" stroke="{MUTED}" stroke-opacity="0.6" stroke-width="2" stroke-dasharray="4 6"/>
{"".join(constellation)}
{arrow(188, 200, 212, 200, INK, 4, 11)}
<rect x="220" y="130" width="140" height="140" rx="14" fill="{CARD}" fill-opacity="0.85" stroke="{INK}" stroke-width="3.5"/>
<path d="M230 212H352M261 169V250M292 169V250M323 169V250" stroke="{MUTED}" stroke-width="2" stroke-opacity="0.58" stroke-dasharray="4 5"/>
{"".join(pulses)}
{sparkle(347, 98, 9, SKY, 0.9)}{sparkle(59, 300, 8, GOLD, 0.9)}
"""
    return thumb(body)


def speech_signal_processing():
    def envelope(t):
        return sum(scale * math.exp(-((t - center) / spread) ** 2)
                   for center, spread, scale in ((0.22, 0.13, 0.84), (0.53, 0.10, 1.0), (0.78, 0.11, 0.74)))

    waveform = []
    for step in range(191):
        t = step / 190
        voice = math.sin(48 * math.pi * t) + 0.34 * math.sin(104 * math.pi * t + 1.2)
        waveform.append((60 + 280 * t, 128 - 27 * envelope(t) * voice))

    bins = []
    for column in range(28):
        t = column / 27
        formants = (2.3 + 1.0 * math.sin(9 * t), 6.3 + 1.6 * math.sin(6 * t), 11 + 1.2 * math.cos(7 * t))
        for row in range(13):
            band = sum(gain * math.exp(-((row - center) / width) ** 2)
                       for center, gain, width in zip(formants, (1, 0.8, 0.59), (1.1, 1.3, 1.5)))
            intensity = min(1, envelope(t) * band)
            if intensity > 0.10:
                color = GOLD if intensity > 0.68 else BLUSH if intensity > 0.39 else TEAL
                bins.append(f'<rect x="{60 + 10 * column}" y="{291 - 8 * row}" width="9.3" height="7.3" rx="1.3" '
                            f'fill="{color}" opacity="{n(0.3 + 0.7 * intensity)}"/>')
    body = f"""
<rect x="49" y="93" width="302" height="68" rx="12" fill="{CARD}" fill-opacity="0.84" stroke="{INK}" stroke-width="3.5"/>
<path d="M60 128H340" stroke="{MUTED}" stroke-width="2" stroke-opacity="0.5"/>
<path d="{poly_path(waveform)}" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M75 167V176M325 167V176" stroke="{MUTED}" stroke-width="2.4" stroke-dasharray="2 4"/>
<rect x="49" y="182" width="302" height="128" rx="12" fill="{INK}" stroke="{INK}" stroke-width="3.5"/>
{"".join(bins)}
{sparkle(350, 75, 8, GOLD, 0.9)}
"""
    return thumb(body)


THUMBS = {
    "math/mathematical-analysis.svg": analysis,
    "math/complex-analysis.svg": complex_analysis,
    "math/equations-of-mathematical-physics.svg": math_physics,
    "math/algebra.svg": algebra,
    "math/number-theory.svg": number_theory,
    "math/functional-analysis.svg": functional_analysis,
    "math/classical-geometry.svg": geometry,
    "math/probability-theory.svg": probability,
    "math/mathematical-statistics.svg": statistics,
    "math/combinatorics.svg": combinatorics,
    "math/differential-geometry.svg": differential_geometry,
    "math/topology.svg": topology,
    "math/numerical-analysis.svg": numerical_analysis,
    "math/game-theory.svg": game_theory,
    "physics/mechanics.svg": mechanics,
    "physics/electromagnetism.svg": electromagnetism,
    "physics/thermodynamics.svg": thermodynamics,
    "physics/optics.svg": optics,
    "physics/quantum-physics.svg": quantum,
    "physics/solid-state-physics.svg": solid_state,
    "physics/general-relativity.svg": general_relativity,
    "cs/data-structures.svg": data_structures,
    "cs/computer-organization.svg": computer_organization,
    "cs/operating-system.svg": operating_system,
    "cs/computer-network.svg": computer_network,
    "cs/artificial-intelligence.svg": artificial_intelligence,
    "cs/parallel-computing.svg": parallel_computing,
    "cs/big-data-algorithms.svg": big_data_algorithms,
    "cs/compiler-principles.svg": compiler_principles,
    "cs/computer-graphics.svg": computer_graphics,
    "cs/computer-vision.svg": computer_vision,
    "cs/cryptography.svg": cryptography,
    "cs/database-systems.svg": database_systems,
    "cs/distributed-systems.svg": distributed_systems,
    "cs/natural-language-processing.svg": natural_language_processing,
    "cs/pattern-recognition.svg": pattern_recognition,
    "cs/software-engineering.svg": software_engineering,
    "geoscience/astronomy.svg": astronomy,
    "geoscience/geology.svg": geology,
    "geoscience/geomagnetism.svg": geomagnetism,
    "geoscience/seismology.svg": seismology,
    "geoscience/gravity-and-tides.svg": gravity_tides,
    "geoscience/geodynamics.svg": geodynamics,
    "geoscience/remote-sensing.svg": remote_sensing,
    "geoscience/astrophysics.svg": astrophysics,
    "geoscience/atmospheric-science.svg": atmospheric_science,
    "geoscience/geochemistry.svg": geochemistry,
    "geoscience/geophysical-inversion.svg": geophysical_inversion,
    "geoscience/oceanography-and-hydrology.svg": oceanography_and_hydrology,
    "geoscience/plasma-physics.svg": plasma_physics,
    "geoscience/seismic-exploration.svg": seismic_exploration,
    "geoscience/space-particle-and-field-detection-payload.svg": space_particle_and_field_detection_payload,
    "geoscience/space-physics.svg": space_physics,
    "geoscience/spacecraft-orbit-and-attitude-control.svg": spacecraft_orbit_and_attitude_control,
    "geoscience/synoptic-meteorology.svg": synoptic_meteorology,
    "electronic_engineering/signals-and-systems.svg": signals,
    "electronic_engineering/analog-circuits.svg": analog_circuits,
    "electronic_engineering/digital-circuits.svg": digital_circuits,
    "electronic_engineering/antenna-engineering.svg": antenna_engineering,
    "electronic_engineering/digital-image-processing.svg": digital_image_processing,
    "electronic_engineering/information-theory.svg": information_theory,
    "electronic_engineering/microwave-engineering.svg": microwave_engineering,
    "electronic_engineering/principles-of-communication.svg": principles_of_communication,
    "electronic_engineering/speech-signal-processing.svg": speech_signal_processing,
    "chemistry/analytical-chemistry.svg": analytical_chemistry,
    "chemistry/inorganic-chemistry.svg": inorganic_chemistry,
    "chemistry/organic-chemistry.svg": organic_chemistry,
    "chemistry/physical-chemistry.svg": physical_chemistry,
    "chemistry/polymer-chemistry.svg": polymer_chemistry,
    "chemistry/structural-chemistry.svg": structural_chemistry,
}


def main() -> None:
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else THUMBS_DIR
    for name, make in THUMBS.items():
        path = out / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(make())
    print(f"{len(THUMBS)} thumbnails written to {out}")


if __name__ == "__main__":
    main()
