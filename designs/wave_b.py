"""Wave B designs: Fantasy, Machined, Terrarium, Samurai, Winter, Baroque.

Every scene is composed on the avatar: the object is worn by it or placed on
it, hugging the disc edge (centre 256,256, radius 225) inside the 43px band,
overlapping the rim where it rests. Nothing is clipped by the canvas edges.
Each element goes through piece(): contact shadow, base gradient, upper-left
highlight, occlusion. One light source, upper left.

MANIFEST (paste into frames/themes.js at merge):
  fantasy:  { label: 'Fantasy',  dir: 'assets/fantasy/',  anim: 'runes',
              light: 'assets/fantasy/light.png',
              motions: ['runes', 'flicker', 'sheen', 'glint', 'dust'] }
  machined: { label: 'Machined', dir: 'assets/machined/', anim: 'iris',
              light: 'assets/machined/light.png',
              motions: ['iris', 'sheen', 'glint', 'runes'] }
  terrarium:{ label: 'Terrarium', dir: 'assets/terrarium/', anim: 'dust',
              light: 'assets/terrarium/light.png',
              motions: ['dust', 'drift', 'sheen', 'glint'] }
  samurai:  { label: 'Samurai',  dir: 'assets/samurai/',  anim: 'sheen',
              light: 'assets/samurai/light.png',
              motions: ['sheen', 'glint', 'drift', 'dust'] }
  winter:   { label: 'Winter',   dir: 'assets/winter/',   anim: 'drift',
              light: 'assets/winter/light.png',
              motions: ['drift', 'dust', 'sheen', 'glint', 'flicker'] }
  baroque:  { label: 'Baroque',  dir: 'assets/baroque/',  anim: 'glint',
              light: 'assets/baroque/light.png',
              motions: ['glint', 'sheen', 'drift', 'dust'] }
"""
import math
import random
from base import *
from geo import pol, band, ragged, ink_arc, f, C, R_DISC, MARGIN, CANVAS

C, R = 256.0, 225.0


# ------------------------------------------------------------------ helpers
def rivet(x, y, r=4.4, gid='steel'):
    return (f"<g filter='url(#b3)' opacity='.38'><circle cx='{f(x+1)}' cy='{f(y+2)}' r='{f(r)}' fill='#000'/></g>"
            f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(r)}' fill='url(#{gid})'/>"
            f"<circle cx='{f(x-r*.32)}' cy='{f(y-r*.32)}' r='{f(r*.32)}' fill='#ffffff' opacity='.8'/>")


def rivets(a0, a1, rr, n, r=4.4, gid='steel'):
    out = ''
    for i in range(n):
        a = a0 + (a1 - a0) * i / max(1, n - 1)
        x, y = pol(a, rr)
        out += rivet(x, y, r, gid)
    return out


def runes(a0, a1, rr, size=10.0, seed=3, op=.8, col='#05070a', light=True):
    """Short angular glyphs cut into metal: dark cut, thin lit lower lip."""
    rnd = random.Random(seed)
    out = ''
    n = max(3, int(abs(a1 - a0) / 8))
    for i in range(n):
        a = a0 + (a1 - a0) * (i + .5) / n
        x, y = pol(a, rr)
        g = ''
        for k in range(3):
            ax, ay = rnd.uniform(-.55, .55) * size, rnd.uniform(-.5, .5) * size
            bx, by = rnd.uniform(-.55, .55) * size, rnd.uniform(-.5, .5) * size
            g += f"M{f(x+ax)} {f(y+ay)} L{f(x+bx)} {f(y+by)} "
        out += f"<path d='{g}' stroke='{col}' stroke-width='1.9' opacity='{op}' fill='none' stroke-linecap='round'/>"
        if light:
            out += (f"<path d='{g}' stroke='#ffffff' stroke-width='.9' opacity='.22' fill='none' "
                    f"stroke-linecap='round' transform='translate(.8,1.2)'/>")
    return out


def seam(a0, a1, rr, w=2.4, op=.55):
    """Dark joint line with a lit lip on the light side."""
    d = ''
    steps = 40
    for i in range(steps + 1):
        t = i / steps
        x, y = pol(a0 + (a1 - a0) * t, rr)
        d += ("M" if i == 0 else " L") + f"{f(x)} {f(y)}"
    return (f"<path d='{d}' fill='none' stroke='#000' stroke-width='{w}' opacity='{op}' stroke-linecap='round'/>"
            f"<path d='{d}' fill='none' stroke='#ffffff' stroke-width='{w*.5}' opacity='{op*.5}' "
            f"stroke-linecap='round' transform='translate(0,1.6)'/>")


def taper(a0, a1, r0, r1, w0, w1, steps=40, curve=0.0):
    """A blade sweeping between two radii, tapering from w0 to w1."""
    out_o, out_i = [], []
    for i in range(steps + 1):
        t = i / steps
        a = a0 + (a1 - a0) * t
        rr = r0 + (r1 - r0) * t + curve * math.sin(math.pi * t)
        w = w0 + (w1 - w0) * t
        xo, yo = pol(a, rr + w / 2)
        xi, yi = pol(a, rr - w / 2)
        out_o.append((xo, yo))
        out_i.append((xi, yi))
    d = "M" + f"{f(out_o[0][0])} {f(out_o[0][1])}"
    for p in out_o[1:]:
        d += f" L{f(p[0])} {f(p[1])}"
    for p in reversed(out_i):
        d += f" L{f(p[0])} {f(p[1])}"
    return d + " Z"


def branch(x, y, ang, ln, w, depth, seed=1.0, frost=True):
    """Frost dendrite: recursive tapered strokes creeping inward."""
    rnd = random.Random(seed)
    out = ''
    x2, y2 = x + ln * math.cos(math.radians(ang)), y + ln * math.sin(math.radians(ang))
    out += (f"<path d='M{f(x)} {f(y)} L{f(x2)} {f(y2)}' stroke='url(#{'frost' if frost else 'snow'})' "
            f"stroke-width='{f(w)}' stroke-linecap='round' fill='none'/>")
    out += (f"<path d='M{f(x)} {f(y)} L{f(x2)} {f(y2)}' stroke='#ffffff' stroke-width='{f(w*.35)}' "
            f"opacity='.75' stroke-linecap='round' fill='none'/>")
    if depth > 0:
        for k in (-1, 1):
            out += branch(x2, y2, ang + k * rnd.uniform(26, 44), ln * rnd.uniform(.5, .68),
                          w * .6, depth - 1, seed + 3.1 * k, frost)
    return out


def fold(x0, y0, x1, y1, x2, y2, w=3.0, op=.35, col='#000'):
    return f"<path d='M{f(x0)} {f(y0)} C{f(x1)} {f(y1)} {x1} {y1} {f(x2)} {f(y2)}' fill='none' stroke='{col}' stroke-width='{w}' opacity='{op}' stroke-linecap='round'/>"


def ell(cx, cy, rx, ry):
    """Ellipse path, 4 cubic arcs."""
    k = .5523
    return (f"M{f(cx+rx)} {f(cy)} "
            f"C{f(cx+rx)} {f(cy+k*ry)} {f(cx+k*rx)} {f(cy+ry)} {f(cx)} {f(cy+ry)} "
            f"C{f(cx-k*rx)} {f(cy+ry)} {f(cx-rx)} {f(cy+k*ry)} {f(cx-rx)} {f(cy)} "
            f"C{f(cx-rx)} {f(cy-k*ry)} {f(cx-k*rx)} {f(cy-ry)} {f(cx)} {f(cy-ry)} "
            f"C{f(cx+k*rx)} {f(cy-ry)} {f(cx+rx)} {f(cy-k*ry)} {f(cx+rx)} {f(cy)} Z")


def plate(cx, cy, rx, ry, rot=0.0, gid='iron', thick=8, tcol='#070a0c', **kw):
    """A solid armour plate: dark side wall under it for thickness, then
    piece() for shadow, base, highlight, occlusion."""
    p = ell(cx, cy, rx, ry)
    s = ''
    if thick:
        s += (f"<path d='{p}' fill='{tcol}' opacity='.9' transform='translate(0,{thick})'/>")
    s += piece(p, gid, **kw)
    if rot:
        s = f"<g transform='rotate({f(rot)} {f(cx)} {f(cy)})'>{s}</g>"
    return s


def quad_band(p0, p1, p2, w, w2=None):
    """Band following a quadratic curve p0-p1-p2, thickness w at the top edge
    and w2 (default w) at the bottom."""
    w2 = w if w2 is None else w2
    top = f"M{f(p0[0])} {f(p0[1])} Q{f(p1[0])} {f(p1[1])} {f(p2[0])} {f(p2[1])}"
    bot = f"M{f(p2[0])} {f(p2[1]+w2)} Q{f(p1[0])} {f(p1[1]+w2)} {f(p0[0])} {f(p0[1]+w2)}"
    return top + " L" + f"{f(p2[0])} {f(p2[1]+w2)} " + "Q" + f"{f(p1[0])} {f(p1[1]+w2)} {f(p0[0])} {f(p0[1]+w2)} Z"


def curve_pts(p0, p1, p2, n=20, off=0.0):
    """Sample a quadratic curve, offset vertically by off."""
    out = []
    for i in range(n + 1):
        t = i / n
        x = (1-t)**2*p0[0] + 2*t*(1-t)*p1[0] + t*t*p2[0]
        y = (1-t)**2*p0[1] + 2*t*(1-t)*p1[1] + t*t*p2[1] + off
        out.append((x, y))
    return out


# ------------------------------------------------------- extra line helpers
def ell_arc(cx, cy, rx, ry, a0, a1, n=26):
    pts = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        pts.append((cx + rx * math.cos(a), cy + ry * math.sin(a)))
    return "M" + " L".join(f"{f(x)} {f(y)}" for x, y in pts)


def glyphs(pts, size=8.0, seed=3, op=.8, col='#05070a'):
    rnd = random.Random(seed)
    out = ''
    for (x, y) in pts:
        g = ''
        for k in range(3):
            ax, ay = rnd.uniform(-.55, .55) * size, rnd.uniform(-.5, .5) * size
            bx, by = rnd.uniform(-.55, .55) * size, rnd.uniform(-.5, .5) * size
            g += f"M{f(x+ax)} {f(y+ay)} L{f(x+bx)} {f(y+by)} "
        out += f"<path d='{g}' stroke='{col}' stroke-width='1.9' opacity='{op}' fill='none' stroke-linecap='round'/>"
        out += (f"<path d='{g}' stroke='#ffffff' stroke-width='.9' opacity='.22' fill='none' "
                f"stroke-linecap='round' transform='translate(.8,1.2)'/>")
    return out


# =============================================================== 1. FANTASY
def fantasy():
    """An engraved iron pauldron on the left shoulder, a circlet across the
    brow, runes cut into the metal, embers banked low."""
    d = palette()
    d += lg("iron2", 40, 30, 470, 470, [(0, "#7d858d", None), (.26, "#565e66", None),
                                        (.62, "#333a41", None), (1, "#151a1e", None)])
    b = head(d)
    b += "</svg>"

    d2 = palette()
    d2 += lg("iron2", 40, 30, 470, 470, [(0, "#7d858d", None), (.26, "#565e66", None),
                                         (.62, "#333a41", None), (1, "#151a1e", None)])
    fr = head(d2)
    # ---- pauldron: a steel cap over the left shoulder, two lames under it
    dome = ("M100 450 C90 400 112 356 154 342 C190 330 216 346 218 378 "
            "C220 402 216 430 210 450 Z")
    fr += shade(dome, op=.45, blur='b10', dy=10)
    fr += piece(dome, 'iron2', shadow=8, occ=.55, hi=.6, lo=.42, sw=11)
    # rolled edge and the raised spine
    fr += (f"<path d='M100 450 C90 400 112 356 154 342 C190 330 216 346 218 378' fill='none' "
           f"stroke='#ffffff' stroke-width='3.4' opacity='.75'/>")
    # two lame grooves and a flared lower lip
    fr += (f"<path d='M104 404 C126 384 176 372 214 386' fill='none' stroke='#05070a' stroke-width='3.4' "
           f"opacity='.5'/>")
    fr += (f"<path d='M104 406 C126 386 176 374 214 388' fill='none' stroke='#9aa3ab' stroke-width='1.4' "
           f"opacity='.35'/>")
    fr += (f"<path d='M102 432 C130 414 186 406 214 420' fill='none' stroke='#05070a' stroke-width='3.4' "
           f"opacity='.5'/>")
    fr += (f"<path d='M102 434 C130 416 186 408 214 422' fill='none' stroke='#9aa3ab' stroke-width='1.4' "
           f"opacity='.35'/>")
    fr += piece("M96 448 C120 466 190 466 216 446 L214 462 C186 478 122 478 98 462 Z", 'iron2',
                shadow=6, occ=.5, hi=.5, lo=.4, sw=7)
    fr += (f"<path d='M116 446 C108 404 126 366 160 354' fill='none' stroke='#2b3138' stroke-width='4' "
           f"opacity='.35'/>")
    fr += (f"<path d='M124 442 C116 404 132 370 162 358' fill='none' stroke='#ffffff' stroke-width='1.6' "
           f"opacity='.3'/>")
    # three overlapping lames over the cap, each with a shadow beneath it
    for i, (yb, wdt, gid2) in enumerate(((396, 5.6, 'iron2'), (416, 5.0, 'iron2'), (434, 4.4, 'iron2'))):
        lam = (f"M102 {yb} C126 {yb-20} 178 {yb-30} 216 {yb-16} L216 {yb-4} "
               f"C178 {yb-18} 126 {yb-8} 102 {yb+12} Z")
        fr += f"<g filter='url(#b6)' opacity='.45'><path d='{lam}' fill='#05070a' transform='translate(0,5)'/></g>"
        fr += piece(lam, gid2, shadow=0, occ=.45, hi=.55, lo=.4, sw=wdt)
        fr += (f"<path d='M104 {yb+2} C128 {yb-16} 178 {yb-26} 214 {yb-12}' fill='none' "
               f"stroke='#c8d1d8' stroke-width='1.6' opacity='.45'/>")
        fr += glyphs([(126 + k * 22, yb - 12 - k * 4) for k in range(3)], size=7.0, seed=20 + i)
    # rim light along the top edge of the cap
    fr += ("<path d='M104 446 C96 402 116 358 156 344 C190 332 214 346 217 376' fill='none' "
           "stroke='#ffffff' stroke-width='2.6' opacity='.55' filter='url(#b3)'/>")
    # runes cut into the cap
    fr += glyphs([(140 + k * 18, 392 - k * 8) for k in range(4)], size=8.6, seed=11)
    fr += glyphs([(160 + k * 16, 418 - k * 5) for k in range(3)], size=7.2, seed=12)
    # rivets round the cap
    for k in range(6):
        t = k / 5
        fr += rivet(108 + 104 * t, 356 + 44 * t + 34 * t * t, 4.2, 'steel')
    # gold inlay along the cap's lower edge
    fr += (f"<path d='M100 448 C96 420 104 396 116 380' fill='none' stroke='url(#gold)' "
           f"stroke-width='3' opacity='.85'/>")
    # two ember coals caught under the lames
    for (x, y, s2) in ((190, 436, 5.0), (176, 452, 4.0)):
        fr += f"<ellipse cx='{f(x)}' cy='{f(y)}' rx='{f(s2*1.5)}' ry='{f(s2)}' fill='#1b120a'/>"
        fr += f"<ellipse cx='{f(x)}' cy='{f(y)}' rx='{f(s2*1.15)}' ry='{f(s2*.7)}' fill='url(#amber)'/>"
        fr += (f"<path d='M{f(x-s2*.7)} {f(y-s2*.1)} Q{f(x)} {f(y-s2*.8)} {f(x+s2*.7)} {f(y-s2*.1)}' "
               f"fill='none' stroke='#fff6dc' stroke-width='1.1' opacity='.75'/>")
    # ---- circlet across the brow
    circ = quad_band((164, 196), (256, 134), (348, 196), 42)
    fr += shade(circ, op=.55, blur='b6', dy=9)
    fr += piece(circ, 'iron2', shadow=5, occ=.45, hi=.5, lo=.3, sw=6)
    fr += (f"<path d='M168 188 Q256 140 344 188' fill='none' stroke='#ffffff' stroke-width='2.4' opacity='.5'/>")
    fr += (f"<path d='M168 210 Q256 162 344 210' fill='none' stroke='#000000' stroke-width='3' opacity='.4'/>")
    fr += (f"<path d='M172 198 Q256 150 340 198' fill='none' stroke='url(#gold)' stroke-width='2.4' opacity='.75'/>")
    fr += glyphs(curve_pts((184, 194), (256, 148), (328, 194), n=6, off=0), size=7.2, seed=5)
    fr += glyphs(curve_pts((196, 204), (256, 158), (316, 204), n=6, off=0), size=6.4, seed=6)
    for (x, y) in curve_pts((176, 194), (256, 146), (336, 194), n=8, off=16):
        fr += rivet(x, y, 3.2, 'steel')
    boss = "M256 142 L272 166 L256 192 L240 166 Z"
    fr += piece(boss, 'steel', shadow=5, occ=.4, hi=.6, lo=.3, sw=5)
    fr += "<path d='M256 148 L266 166 L256 184 L246 166 Z' fill='url(#amber)' opacity='.9'/>"
    fr += "<path d='M256 148 L262 166 L256 176' fill='none' stroke='#fff6dc' stroke-width='1.4' opacity='.85'/>"
    fr += "</svg>"
    return dict(back=b, front=fr)


# ============================================================== 2. MACHINED
def machined():
    """A segmented bezel machined to the disc edge with brackets bolted into
    the disc, engraved glyphs, and one small amber indicator in the bottom
    housing. No glow."""
    defs = palette()
    defs += lg("alu", 40, 30, 470, 470, [(0, "#eef3f7", None), (.24, "#c6ced6", None),
                                         (.54, "#98a1aa", None), (.8, "#6d757d", None), (1, "#414850", None)])
    defs += lg("aluD", 40, 30, 470, 470, [(0, "#8b939b", None), (.5, "#5e666d", None), (1, "#2b3136", None)])
    b = head(defs)
    b += "</svg>"

    d2 = palette()
    d2 += lg("alu", 40, 30, 470, 470, [(0, "#eef3f7", None), (.24, "#c6ced6", None),
                                       (.54, "#98a1aa", None), (.8, "#6d757d", None), (1, "#414850", None)])
    d2 += lg("aluD", 40, 30, 470, 470, [(0, "#8b939b", None), (.5, "#5e666d", None), (1, "#2b3136", None)])
    fr = head(d2)
    for i in range(8):
        a0, a1 = i * 45 + 2.6, (i + 1) * 45 - 2.6
        if 56 <= a0 <= 128:
            continue
        p = band(a0, a1, 220, 243)
        fr += piece(p, 'alu', shadow=6, occ=.5, hi=.5, lo=.32, sw=8)
        fr += f"<path d='{band(a0 + 1, a1 - 1, 216, 221)}' fill='#7f878f' opacity='.95'/>"
        fr += f"<path d='{band(a0 + 1, a1 - 1, 216, 217.4)}' fill='#ffffff' opacity='.35'/>"
        for k in range(3):
            fr += f"<path d='{band(a0 + 3, a1 - 3, 231 + 6 * k, 232.1 + 6 * k)}' fill='#ffffff' opacity='.12'/>"
        fr += seam(a0, a1, 243, w=2.2, op=.5)
        fr += rivets(a0 + (a1 - a0) * .2, a0 + (a1 - a0) * .8, 237, 2, 3.4, 'aluD')
    for a in (46, 136, 226, 316):
        tab = band(a - 8, a + 8, 210, 245)
        fr += shade(tab, op=.4, blur='b6', dy=6)
        fr += piece(tab, 'aluD', shadow=4, occ=.42, hi=.5, lo=.3, sw=5)
        for rr in (218, 240):
            x, y = pol(a, rr)
            fr += rivet(x, y, 3.8, 'steel')
    for base in (8, 142, 278):
        pts = [pol(base + k * 7, 238) for k in range(4)]
        fr += glyphs(pts, size=7.4, seed=base)
    hx, hy = 256, 464
    fr += (f"<g filter='url(#b6)' opacity='.4'><rect x='{hx-70}' y='{hy-18}' width='140' height='40' "
           f"rx='12' fill='#000'/></g>")
    house = (f"M{hx-78} {hy-24} L{hx+78} {hy-24} Q{hx+88} {hy-24} {hx+88} {hy-12} "
             f"L{hx+88} {hy+10} Q{hx+88} {hy+22} {hx+78} {hy+22} L{hx-78} {hy+22} "
             f"Q{hx-88} {hy+22} {hx-88} {hy+10} L{hx-88} {hy-12} Q{hx-88} {hy-24} {hx-78} {hy-24} Z")
    fr += piece(house, 'aluD', shadow=8, occ=.5, hi=.5, lo=.3, sw=8)
    fr += (f"<path d='M{hx-70} {hy-16} L{hx+70} {hy-16}' stroke='#ffffff' stroke-width='2' opacity='.28'/>")
    fr += (f"<circle cx='{hx}' cy='{hy-2}' r='11' fill='#241a0c'/>"
           f"<circle cx='{hx}' cy='{hy-2}' r='8' fill='url(#amber)'/>"
           f"<circle cx='{hx-2.6}' cy='{hy-4.6}' r='2.6' fill='#fff6dc' opacity='.9'/>")
    for k in (-1, 1):
        fr += (f"<path d='M{hx+k*34} {hy-10} L{hx+k*52} {hy-10}' stroke='#2b3136' stroke-width='2.4' "
               f"opacity='.5'/>")
        fr += (f"<path d='M{hx+k*34} {hy-6} L{hx+k*52} {hy-6}' stroke='#ffffff' stroke-width='1.2' "
               f"opacity='.2'/>")
        fr += rivet(hx + k * 74, hy - 12, 3.6, 'steel')
    fr += "</svg>"
    return dict(back=b, front=fr)


# ============================================================= 3. TERRARIUM
def terrarium():
    """Moss and small plants growing over a stone base, one firefly, the glass
    reflection arc across the top."""
    d = palette()
    d += lg("glass2", 60, 40, 460, 480, [(0, "#ffffff", None), (.5, "#eaf5fb", None), (1, "#c3dcea", None)])
    b = head(d)
    b += f"<path d='{band(18, 162, 206, 224)}' fill='#14181a' opacity='.26' filter='url(#b3)'/>"
    b += (f"<path d='{band(-128, -52, 238, 250)}' fill='url(#glass2)' opacity='.22' filter='url(#b6)'/>")
    b += "</svg>"

    d2 = palette()
    d2 += lg("glass2", 60, 40, 460, 480, [(0, "#ffffff", None), (.5, "#eaf5fb", None), (1, "#c3dcea", None)])
    d2 += rg("mossL", 0, 0, 1, [(0, "#b7d287", None), (.4, "#7ea355", None), (.8, "#4d6c33", None), (1, "#2c3f1d", None)])
    fr = head(d2)
    # ---- stone base, thick and broken, hugging the bottom of the disc
    for (a0, a1, half, sd) in ((18, 74, 18, 1.4), (78, 118, 19, 2.9), (122, 158, 16, 4.3), (162, 186, 13, 5.7)):
        p = ragged(a0, a1, 221, half - 6, seed=sd, steps=46, amp=2.6)
        fr += piece(p, 'stone', shadow=6, occ=.5, hi=.42, lo=.36, sw=6)
        fr += (f"<path d='{ragged(a0 + 1, a1 - 1, 235, 1.8, seed=sd + .5, steps=30, amp=1.2)}' fill='#ffffff' opacity='.28'/>")
        for k in range(3):
            aa = a0 + (a1 - a0) * (k + .5) / 3
            x0, y0 = pol(aa, 220)
            x1, y1 = pol(aa + 2, 236)
            fr += (f"<path d='M{f(x0)} {f(y0)} L{f(x1)} {f(y1)}' stroke='#221f1a' stroke-width='2.2' "
                   f"opacity='.4'/>")
            fr += (f"<path d='M{f(x0+2)} {f(y0)} L{f(x1+2)} {f(y1)}' stroke='#d8d2c6' stroke-width='1' "
                   f"opacity='.25'/>")
    # ---- moss carpet over the top edge of the stone
    for (a0, a1, sd) in ((24, 96, 3.1), (100, 156, 5.3), (158, 190, 7.1)):
        fr += piece(ragged(a0, a1, 226, 11, seed=sd, steps=40, amp=2.6), 'mossL',
                    shadow=4, occ=.4, hi=.4, lo=.34, sw=6)
    # ---- moss clumps growing over the stone
    for (a, rr, rad, sd) in ((34, 226, 30, 1), (62, 224, 34, 2), (96, 222, 30, 3), (128, 224, 28, 4), (154, 228, 24, 5)):
        x, y = pol(a, rr)
        fr += piece(blob(x, y, rad, n=24, wob=.24, seed=sd), 'mossL', shadow=5, occ=.42, hi=.4, lo=.34, sw=6)
        rnd = random.Random(sd)
        for k in range(14):
            ang = rnd.uniform(0, 6.283)
            ln = rnd.uniform(5, 12)
            x0 = x + math.cos(ang) * rad * .5
            y0 = y + math.sin(ang) * rad * .5
            x1, y1 = x0 + math.cos(ang) * ln, y0 + math.sin(ang) * ln
            fr += (f"<path d='M{f(x0)} {f(y0)} Q{f((x0+x1)/2)} {f((y0+y1)/2-2)} {f(x1)} {f(y1)}' "
                   f"stroke='{rnd.choice(['#9dc06e','#6f9048','#45602c','#c2d79a'])}' stroke-width='1.7' "
                   f"opacity='.8' stroke-linecap='round' fill='none'/>")
    # ---- plants: two sprigs and one fern, big enough to read at 32
    for (a, n, sc, sd) in ((56, 6, 1.9, 11), (122, 6, 1.7, 12), (90, 5, 1.5, 13)):
        bx, by = pol(a, 226)
        tipa = a - 96
        fr += (f"<path d='M{f(bx)} {f(by)} C{f(bx+5)} {f(by-20)} {f(bx+3)} {f(by-38)} {f(bx-2)} {f(by-52)}' "
               f"fill='none' stroke='#4a6630' stroke-width='3.6' stroke-linecap='round'/>")
        for k in range(n):
            t = (k + .5) / n
            ang = tipa + (t - .5) * 70
            ln = 30 * sc * (1 - abs(t - .5) * .55)
            x1 = bx - 2 + ln * math.cos(math.radians(ang)) * .9
            y1 = by - 50 * t + ln * math.sin(math.radians(ang)) * .9
            fr += piece(leafd(x1, y1, 22 * sc, 9.5 * sc), 'plant', shadow=3, occ=.3, hi=.42, lo=.28, sw=4)
    # ---- one firefly resting on the moss
    fx, fy = pol(40, 214)
    fr += (f"<g filter='url(#b3)' opacity='.4'><ellipse cx='{f(fx+2)}' cy='{f(fy+5)}' rx='11' ry='7' "
           f"fill='#000'/></g>")
    fr += (f"<ellipse cx='{f(fx)}' cy='{f(fy)}' rx='9.5' ry='7' fill='url(#amber)'/>"
           f"<ellipse cx='{f(fx-3)}' cy='{f(fy-2)}' rx='3.4' ry='2.6' fill='#fff6dc' opacity='.9'/>")
    for sgn in (-1, 1):
        fr += (f"<ellipse cx='{f(fx+1)}' cy='{f(fy+sgn*7)}' rx='7' ry='3.2' fill='#eaf7ff' opacity='.45' "
               f"transform='rotate({sgn*20} {f(fx)} {f(fy)})'/>")
    fr += (f"<path d='M{f(fx-7)} {f(fy-4)} L{f(fx-13)} {f(fy-8)} M{f(fx-7)} {f(fy+4)} L{f(fx-13)} {f(fy+8)}' "
           f"stroke='#2a2f22' stroke-width='1.4' opacity='.75'/>")
    # ---- the glass reflection arc across the top
    fr += (f"<path d='{band(-128, -52, 238, 250)}' fill='url(#glass2)' opacity='.4' filter='url(#b3)'/>")
    fr += (f"<path d='{band(-120, -60, 232, 235)}' fill='#ffffff' opacity='.62' filter='url(#b3)'/>")
    fr += (f"<path d='{band(-128, -52, 240, 241.2)}' fill='#ffffff' opacity='.5'/>")
    fr += (f"<path d='{band(-124, -56, 249, 249.8)}' fill='#ffffff' opacity='.3'/>")
    fr += "</svg>"
    return dict(back=b, front=fr)


# =============================================================== 4. SAMURAI
def samurai():
    """A lacquered helmet crest arcing over the crown, a shoulder plate on the
    right, a silk cord knotted at the side of the brim."""
    d = palette()
    b = head(d)
    b += "</svg>"

    d2 = palette()
    d2 += lg("lacR", 40, 30, 470, 470, [(0, "#6d3236", None), (.3, "#4a2024", None),
                                        (.72, "#2b1214", None), (1, "#130809", None)])
    fr = head(d2)
    # ---- shoulder plate (sode) on the right, three lacquered lames
    fr += plate(356, 434, 66, 30, 22, 'lacR', thick=9, shadow=8, occ=.5, hi=.55, lo=.34, sw=8)
    fr += plate(368, 456, 54, 24, 26, 'lacR', thick=8, shadow=7, occ=.5, hi=.5, lo=.34, sw=7)
    dome = ("M412 452 C422 402 400 358 358 344 C322 332 296 348 294 380 "
            "C292 404 296 432 302 452 Z")
    fr += shade(dome, op=.42, blur='b10', dy=8)
    fr += piece(dome, 'lacR', shadow=8, occ=.5, hi=.6, lo=.3, sw=9)
    fr += (f"<path d='M412 452 C422 402 400 358 358 344 C322 332 296 348 294 380' fill='none' "
           f"stroke='#ffffff' stroke-width='3' opacity='.5'/>")
    fr += (f"<path d='M410 448 C418 408 398 370 362 356' fill='none' stroke='#f2e2c8' stroke-width='1.6' "
           f"opacity='.3'/>")
    # gold lacing across the plate
    for k in range(6):
        t = k / 5
        fr += (f"<path d='M{f(306 + 96 * t)} {f(452 - 96 * t + 30 * t * t)} "
               f"L{f(316 + 92 * t)} {f(432 - 88 * t + 30 * t * t)}' stroke='url(#gold)' stroke-width='3.4' "
               f"opacity='.9'/>")
        fr += (f"<path d='M{f(306 + 96 * t)} {f(452 - 96 * t + 30 * t * t)} "
               f"L{f(316 + 92 * t)} {f(432 - 88 * t + 30 * t * t)}' stroke='#fff0c4' stroke-width='1' "
               f"opacity='.45'/>")
    for k in range(5):
        t = k / 4
        fr += rivet(310 + 88 * t, 448 - 88 * t + 28 * t * t, 3.6, 'brass')
    for k in (1, 2):
        y0 = 344 + 34 * k
        fr += (f"<path d='M{f(296 + 6*k)} {f(y0)} C{f(330 + 4*k)} {f(y0-14)} {f(378 - 4*k)} {f(y0-10)} "
               f"{f(410 - 2*k)} {f(y0+18)}' fill='none' stroke='#0d0607' stroke-width='3.4' opacity='.55'/>")
        fr += (f"<path d='M{f(296 + 6*k)} {f(y0+3)} C{f(330 + 4*k)} {f(y0-11)} {f(378 - 4*k)} {f(y0-7)} "
               f"{f(410 - 2*k)} {f(y0+21)}' fill='none' stroke='#f2d9a8' stroke-width='1.4' opacity='.3'/>")
    # ---- brim across the brow, resting on the head
    brim = quad_band((166, 194), (256, 148), (346, 194), 28)
    fr += shade(brim, op=.4, blur='b6', dy=6)
    fr += piece(brim, 'lacR', shadow=4, occ=.45, hi=.6, lo=.3, sw=7)
    fr += (f"<path d='M166 194 Q256 148 346 194' fill='none' stroke='#ffffff' stroke-width='2.6' opacity='.55'/>")
    fr += (f"<path d='M170 206 Q256 160 342 206' fill='none' stroke='url(#gold)' stroke-width='2.6' opacity='.8'/>")
    fr += (f"<path d='M166 220 Q256 174 346 220' fill='none' stroke='#000000' stroke-width='3.4' opacity='.45'/>")
    # hard lacquer specular
    fr += (f"<path d='M196 190 Q256 154 300 168' fill='none' stroke='#ffffff' stroke-width='5' opacity='.3' "
           f"filter='url(#b3)'/>")
    # ---- the helmet bowl: a solid lacquered dome over the crown
    bowl = ("M132 208 C132 140 178 92 256 92 C334 92 380 140 380 208 "
            "C346 196 304 190 256 190 C208 190 166 196 132 208 Z")
    fr += shade(bowl, op=.45, blur='b6', dy=7)
    fr += piece(bowl, 'lacR', shadow=0, occ=.5, hi=.62, lo=.3, sw=12)
    fr += "<path d='M186 202 C186 152 214 116 256 110' fill='none' stroke='#8a4a4e' stroke-width='3' opacity='.4'/>"
    fr += "<path d='M326 202 C326 152 298 116 256 110' fill='none' stroke='#0d0507' stroke-width='4' opacity='.45'/>"
    fr += ("<g filter='url(#b3)' opacity='.45'><path d='M170 186 C176 144 208 108 244 100' fill='none' "
           "stroke='#ffffff' stroke-width='9'/></g>")
    fr += ("<path d='M132 208 C166 196 208 190 256 190 C304 190 346 196 380 208' fill='none' "
           "stroke='url(#gold)' stroke-width='5' opacity='.9'/>")
    fr += ("<path d='M132 212 C166 200 208 194 256 194 C304 194 346 200 380 212' fill='none' "
           "stroke='#1a0a0b' stroke-width='3' opacity='.5'/>")
    # ---- the crest fin rising from the front of the bowl
    fin = ("M242 100 C240 74 244 52 250 36 L262 36 C268 54 272 76 270 100 "
           "C262 96 250 96 242 100 Z")
    fr += shade(fin, op=.4, blur='b3', dy=4)
    fr += piece(fin, 'gold', shadow=0, occ=.45, hi=.65, lo=.3, sw=6)
    fr += "<path d='M247 98 C246 74 249 56 253 42' fill='none' stroke='#fff6dc' stroke-width='2.4' opacity='.7'/>"
    fr += "<path d='M264 98 C266 76 264 56 260 42' fill='none' stroke='#6d5218' stroke-width='2' opacity='.5'/>"
    # ---- maedate in front of the brow
    fr += piece("M256 150 L274 168 L256 190 L238 168 Z", 'brass', shadow=0, occ=.4, hi=.6, lo=.3, sw=5)
    fr += "<circle cx='256' cy='168' r='6' fill='url(#gold)'/>"
    fr += "<circle cx='254' cy='166' r='2.2' fill='#fff6dc' opacity='.95'/>"
    fr += "<path d='M256 190 C250 196 246 200 244 204' fill='none' stroke='#1a0a0b' stroke-width='3' opacity='.5'/>"
    # ---- silk cord knotted at the side of the brim
    kx, ky = 336, 400
    fr += (f"<g filter='url(#b3)' opacity='.4'><ellipse cx='{kx+2}' cy='{ky+7}' rx='24' ry='12' fill='#000'/></g>")
    for sgn in (-1, 1):
        fr += (f"<ellipse cx='{f(kx + sgn*15)}' cy='{f(ky - 5)}' rx='15' ry='9' fill='url(#clothR)' "
               f"transform='rotate({sgn*26} {f(kx + sgn*15)} {f(ky-5)})' stroke='#5e1613' stroke-width='1.2'/>")
        fr += (f"<ellipse cx='{f(kx + sgn*15)}' cy='{f(ky - 6)}' rx='9' ry='4.4' fill='#3d1210' "
               f"transform='rotate({sgn*26} {f(kx + sgn*15)} {f(ky-6)})' opacity='.55'/>")
    fr += (f"<ellipse cx='{kx}' cy='{ky}' rx='11' ry='9' fill='url(#clothR)'/>")
    fr += (f"<path d='M{kx-6} {ky-4} C{kx-1} {ky-8} {kx+4} {ky-7} {kx+6} {ky-2}' fill='none' stroke='#fff6f2' "
           f"stroke-width='2' opacity='.85'/>")
    for (dx, ln) in ((-4, 34), (5, 28)):
        fr += (f"<path d='M{kx+dx} {ky+7} C{kx+dx+7} {ky+20} {kx+dx-3} {ky+ln*.6} {kx+dx+3} {ky+ln}' "
               f"fill='none' stroke='url(#clothR)' stroke-width='7' stroke-linecap='round'/>")
        fr += (f"<path d='M{kx+dx} {ky+7} C{kx+dx+7} {ky+20} {kx+dx-3} {ky+ln*.6} {kx+dx+3} {ky+ln}' "
               f"fill='none' stroke='#ffb9a8' stroke-width='1.8' opacity='.6' stroke-linecap='round'/>")
    fr += "</svg>"
    return dict(back=b, front=fr)


# ================================================================ 5. WINTER
def frost_fan(cx, cy, ang, ln=34.0, n=6, spread=34.0, seed=1.0):
    """A crystal fan: tapered spikes with barbs, creeping in from the rim."""
    rnd = random.Random(seed)
    out = ''
    for k in range(n):
        a = ang + (k - (n - 1) / 2) * (spread / (n - 1))
        l = ln * (1 - abs(k - (n - 1) / 2) / n)
        x1 = cx + l * math.cos(math.radians(a))
        y1 = cy + l * math.sin(math.radians(a))
        w = 3.4 * (l / ln) + .8
        out += (f"<path d='M{f(cx)} {f(cy)} L{f(x1)} {f(y1)}' stroke='#cfe8f6' stroke-width='{f(w*1.9)}' "
                f"opacity='.55' stroke-linecap='round' fill='none'/>")
        out += (f"<path d='M{f(cx)} {f(cy)} L{f(x1)} {f(y1)}' stroke='#ffffff' stroke-width='{f(w*.8)}' "
                f"opacity='.9' stroke-linecap='round' fill='none'/>")
        for b in (.5, .76):
            bx, by = cx + l * b * math.cos(math.radians(a)), cy + l * b * math.sin(math.radians(a))
            for sgn in (-1, 1):
                ba = a + sgn * rnd.uniform(22, 30)
                bl = l * .18
                out += (f"<path d='M{f(bx)} {f(by)} L{f(bx+bl*math.cos(math.radians(ba)))} "
                        f"{f(by+bl*math.sin(math.radians(ba)))}' stroke='#ffffff' stroke-width='{f(w*.6)}' "
                        f"opacity='.8' stroke-linecap='round' fill='none'/>")
    return out


def winter():
    """Frost creeping in from the rim, snow sitting on the ledge, a scarf
    across the shoulders with one end lifting."""
    d = palette()
    d += lg("woolD", 40, 30, 470, 470, [(0, "#e2705f", None), (.3, "#c94a3d", None),
                                        (.7, "#a33129", None), (1, "#74211c", None)])
    b = head(d)
    for (a, ln, sd) in ((246, 30, 2), (272, 36, 5), (300, 26, 8)):
        x, y = pol(a, 244)
        b += frost_fan(x, y, a + 180, ln, 5, 90, sd)
    b += "</svg>"

    d2 = palette()
    d2 += lg("woolD", 40, 30, 470, 470, [(0, "#e2705f", None), (.3, "#c94a3d", None),
                                         (.7, "#a33129", None), (1, "#74211c", None)])
    d2 += lg("icefilm", 40, 30, 470, 470, [(0, "#ffffff", None), (.5, "#e6f4fc", None), (1, "#b9d8ea", None)])
    fr = head(d2)
    # ---- frost creeping in from the rim: fans on an ice film
    for (a0, a1) in ((152, 208), (330, 30)):
        fr += (f"<path d='{band(a0, a1, 224, 246)}' fill='url(#icefilm)' opacity='.34' filter='url(#b3)'/>")
        teeth = ''
        n = 14
        for k in range(n + 1):
            a = a0 + (a1 - a0) * k / n
            r = 220 if k % 2 == 0 else 234
            x, y = pol(a, 245 if k == 0 else r)
            teeth += ('M' if k == 0 else ' L') + f'{f(x)} {f(y)}'
        fr += (f"<path d='{teeth}' fill='none' stroke='#ffffff' stroke-width='2.6' opacity='.55'/>")
    for (a, ln, sd, n, sp) in ((198, 46, 11, 6, 30), (180, 30, 12, 5, 22),
                               (14, 34, 15, 5, 22), (346, 30, 14, 6, 22), (312, 30, 16, 4, 20)):
        x, y = pol(a, 230)
        fr += frost_fan(x, y, a + 180, ln, n, sp, sd)
    # ---- snow bank sitting on the ledge
    fr += (f"<g filter='url(#b10)' opacity='.28'><path d='{band(30, 152, 198, 232)}' fill='#6f8fa3'/></g>")
    bank = ("M52 472 C58 436 92 414 138 410 C182 398 226 396 268 398 "
            "C318 400 366 408 400 420 C440 430 456 450 458 472 Z")
    fr += ("<g filter='url(#b10)' opacity='.30'><path d='"
           + bank + "' fill='#5f7f92' transform='translate(0,8)'/></g>")
    fr += piece(bank, 'snow', shadow=0, occ=.30, hi=.55, lo=.24, sw=14)
    fr += ("<path d='M56 468 C62 436 94 416 138 412 C182 400 226 398 268 400 "
           "C316 402 364 410 398 422 C436 432 452 450 454 468' fill='none' "
           "stroke='#ffffff' stroke-width='7' opacity='.55' filter='url(#b3)'/>")
    fr += ("<path d='M60 458 C68 430 98 422 140 418 C184 408 226 406 268 408 "
           "C314 410 360 416 396 428 C432 438 448 452 450 462' fill='none' "
           "stroke='#cfe4f2' stroke-width='5' opacity='.45'/>")
    # ---- the scarf across the shoulders, one end lifting
    sc = ("M108 410 C144 378 196 364 256 364 C316 364 368 378 404 410 "
          "L404 448 C366 414 314 400 256 400 C198 400 146 414 108 448 Z")
    fr += shade(sc, op=.4, blur='b6', dy=7)
    fr += piece(sc, 'woolD', shadow=4, occ=.45, hi=.5, lo=.32, sw=7)
    n = 22
    for i in range(n):
        t = (i + .5) / n
        x = 108 + 296 * t
        ytop = 410 - 92 * t * (1 - t)
        fr += (f"<path d='M{f(x-4)} {f(ytop+5)} L{f(x+4)} {f(ytop+38)}' stroke='#7d1d1a' stroke-width='3' "
               f"opacity='.55' stroke-linecap='round'/>")
        fr += (f"<path d='M{f(x-6)} {f(ytop+5)} L{f(x+2)} {f(ytop+38)}' stroke='#f7a08f' stroke-width='1.4' "
               f"opacity='.4' stroke-linecap='round'/>")
    # the cream stripe
    fr += (f"<path d='M126 420 C160 392 206 380 256 380 C306 380 352 392 386 420' fill='none' "
           f"stroke='#f3e6d2' stroke-width='7' opacity='.5'/>")
    # a fold where it crosses, and the lifting end at the left
    fr += fold(232, 366, 246, 392, 240, 420, w=4, op=.45)
    end = "M118 414 C110 386 106 356 112 330 C124 338 134 350 138 366 L136 404 Z"
    fr += shade(end, op=.35, blur='b3', dy=4)
    fr += piece(end, 'woolD', shadow=3, occ=.4, hi=.55, lo=.3, sw=6)
    for i in range(5):
        t = (i + .5) / 5
        fr += (f"<path d='M{f(82 + 40*t)} {f(332 + 72*t)} L{f(90 + 40*t)} {f(346 + 72*t)}' "
               f"stroke='#7d1d1a' stroke-width='2.2' opacity='.5'/>")
    fr += (f"<path d='M108 330 L104 312 M114 330 L114 310 M120 330 L124 312' stroke='#d05a4c' "
           f"stroke-width='2.6' opacity='.9' stroke-linecap='round'/>")
    fr += "</svg>"
    return dict(back=b, front=fr)


# =============================================================== 6. BAROQUE
def _acanthus():
    """One carved gilt acanthus cluster in local coords: leaves fan inward
    (-y), a scroll curls at the outer end (+y)."""
    s = ''
    s += piece("M0 6 C-14 -2 -26 -20 -18 -40 C-6 -30 3 -14 4 2 Z", 'brass', shadow=6, occ=.42, hi=.7, lo=.38, sw=6)
    s += piece("M-6 2 C-24 0 -40 -10 -42 -28 C-28 -27 -13 -15 -4 0 Z", 'brass', shadow=6, occ=.42, hi=.62, lo=.38, sw=6)
    s += piece("M6 2 C24 0 40 -10 42 -28 C28 -27 13 -15 4 0 Z", 'brass', shadow=6, occ=.42, hi=.62, lo=.38, sw=6)
    s += piece("M-2 10 C-16 14 -22 30 -13 38 C-4 46 10 41 12 31 C13 25 8 21 5 25 C2 28 4 32 8 31",
               'brass', shadow=6, occ=.42, hi=.7, lo=.4, sw=5)
    s += "<path d='M0 6 C-5 -12 -10 -26 -15 -36' stroke='#7d5c17' stroke-width='2' opacity='.6' fill='none'/>"
    s += "<path d='M-6 2 C-16 -8 -27 -16 -36 -24' stroke='#7d5c17' stroke-width='1.8' opacity='.55' fill='none'/>"
    s += "<path d='M6 2 C16 -8 27 -16 36 -24' stroke='#7d5c17' stroke-width='1.8' opacity='.55' fill='none'/>"
    s += "<path d='M-2 8 C-8 20 -12 28 -13 34' stroke='#fff3cc' stroke-width='1.6' opacity='.5' fill='none'/>"
    return s


def baroque():
    """Gilded corner pieces carved with acanthus, a velvet mantle across the
    shoulders, warm rim light on the fold."""
    d = palette()
    d += lg("velD", 40, 30, 470, 470, [(0, "#a83b50", None), (.28, "#7d2638", None),
                                       (.64, "#511626", None), (1, "#280a12", None)])
    b = head(d)
    b += f"<path d='{band(10, 170, 208, 226)}' fill='url(#velD)' opacity='.45' filter='url(#b3)'/>"
    b += "</svg>"

    d2 = palette()
    d2 += lg("velD", 40, 30, 470, 470, [(0, "#a83b50", None), (.28, "#7d2638", None),
                                        (.64, "#511626", None), (1, "#280a12", None)])
    fr = head(d2)
    # ---- four gilded corner pieces, anchored on the rim
    for a in (44, 136, 224, 316):
        x, y = pol(a, 216)
        fr += (f"<g transform='translate({f(x)},{f(y)}) rotate({f(a-90)}) scale(1.62)'>{_acanthus()}</g>")
    # ---- velvet mantle across the shoulders
    drape = ("M78 398 Q256 428 434 398 C434 452 402 478 348 478 L164 478 "
             "C110 478 78 452 78 398 Z")
    fr += shade(drape, op=.42, blur='b6', dy=6)
    fr += piece(drape, 'velD', shadow=5, occ=.5, hi=.5, lo=.36, sw=10)
    # nap: fine vertical strokes, and four folds
    for i in range(40):
        x = 96 + i * 8
        fr += (f"<path d='M{x} 418 L{x} 474' stroke='#c9586c' stroke-width='1.4' opacity='.12'/>")
    for (x0, x1) in ((150, 138), (214, 206), (298, 306), (362, 374)):
        fr += (f"<path d='M{x0} 412 C{x0-8} 442 {x1-6} 472 {x1} 490' fill='none' stroke='#280a12' "
               f"stroke-width='10' opacity='.42' filter='url(#b3)'/>")
        fr += (f"<path d='M{x0+11} 414 C{x0+3} 442 {x1+5} 472 {x1+11} 490' fill='none' stroke='#d97b8a' "
               f"stroke-width='2.6' opacity='.35'/>")
    # warm rim light riding the top fold, then the gold braid
    fr += (f"<path d='M92 404 Q256 432 420 404' fill='none' stroke='#ffd9a8' stroke-width='4' "
           f"opacity='.4' filter='url(#b3)'/>")
    fr += (f"<path d='M88 404 Q256 434 424 404' fill='none' stroke='url(#gold)' stroke-width='6' opacity='.95'/>")
    for i in range(34):
        t = i / 33
        x = 88 + 336 * t
        y = 404 + 30 * math.sin(math.pi * t)
        fr += (f"<path d='M{f(x-3)} {f(y+3)} L{f(x+3)} {f(y-3)}' stroke='#7a5a18' stroke-width='1.5' "
               f"opacity='.55'/>")
    # the gather at the centre of the braid
    fr += piece("M238 412 L274 412 L270 440 L242 440 Z", 'gold', shadow=5, occ=.42, hi=.6, lo=.3, sw=5)
    for k in (-1, 1):
        fr += (f"<path d='M{256+k*8} 440 C{256+k*12} 458 {256+k*6} 470 {256+k*10} 484' fill='none' "
               f"stroke='url(#brass)' stroke-width='5' stroke-linecap='round'/>")
    fr += "</svg>"
    return dict(back=b, front=fr)


SCENES = {
    "fantasy": fantasy,
    "tech": machined,
    "terrarium": terrarium,
    "samurai": samurai,
    "winter": winter,
    "baroque": baroque,
}
