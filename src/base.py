"""Twelve composed frames. Every element is complete inside the 512 square and
hugs the avatar disc (centre 256,256, radius 225)."""
import math
from geo import pol, ink_arc, f, band, ragged, C, R_DISC, MARGIN, CANVAS
from parts import head, blurs, grainy, lg, rg

C, R = 256.0, 225.0

# ------------------------------------------------------------------ palette
def palette():
    d = blurs()
    d += grainy('gGrain', 1.5, 7, .12, 4)
    d += ("<filter id='soft1' x='-8%' y='-8%' width='116%' height='116%'>"
          "<feGaussianBlur stdDeviation='.85'/></filter>")
    d += ("<filter id='soft2' x='-8%' y='-8%' width='116%' height='116%'>"
          "<feGaussianBlur stdDeviation='1.4'/></filter>")
    d += lg("stone", 60, 40, 460, 480, [(0, "#9a958b", None), (.3, "#7c776e", None), (.7, "#5a564f", None), (1, "#3b3833", None)])
    d += lg("iron", 60, 40, 460, 480, [(0, "#454b52", None), (.32, "#2b3138", None), (.72, "#171c21", None), (1, "#0a0d10", None)])
    d += lg("steel", 60, 40, 460, 480, [(0, "#f2f6f9", None), (.3, "#d3dae0", None), (.66, "#a3acb5", None), (1, "#6f777e", None)])
    d += lg("brass", 60, 40, 460, 480, [(0, "#f0d59a", None), (.28, "#cfae66", None), (.62, "#a8842f", None), (1, "#5e4514", None)])
    d += lg("gold", 60, 40, 460, 480, [(0, "#fbecc2", None), (.3, "#e6c37a", None), (.66, "#b58f3e", None), (1, "#6d5218", None)])
    d += lg("clothR", 60, 40, 460, 480, [(0, "#d4554a", None), (.34, "#b03a31", None), (.72, "#8a251f", None), (1, "#5e1613", None)])
    d += lg("clothW", 60, 40, 460, 480, [(0, "#ffffff", None), (.34, "#eceff2", None), (.72, "#cfd5da", None), (1, "#a8b0b7", None)])
    d += lg("wool", 60, 40, 460, 480, [(0, "#dd5a4f", None), (.34, "#c33c33", None), (.72, "#a52c26", None), (1, "#7d1d1a", None)])
    d += lg("silk", 60, 40, 460, 480, [(0, "#fdeee8", None), (.36, "#e8b7b0", None), (.72, "#c87d80", None), (1, "#95505b", None)])
    d += lg("moss", 60, 40, 460, 480, [(0, "#8fae66", None), (.4, "#5f7f3f", None), (.76, "#3d5628", None), (1, "#26371a", None)])
    d += lg("leaf", 60, 40, 460, 480, [(0, "#d99a45", None), (.4, "#a76a24", None), (1, "#6b3f12", None)])
    d += lg("lacquer", 60, 40, 460, 480, [(0, "#3a4048", None), (.4, "#22262c", None), (1, "#0d1013", None)])
    d += lg("velvet", 60, 40, 460, 480, [(0, "#8a2b3d", None), (.4, "#5d1a29", None), (1, "#33101a", None)])
    d += lg("frost", 60, 40, 460, 480, [(0, "#ffffff", None), (.4, "#dceffa", None), (1, "#a8cde2", None)])
    d += lg("pumpkin", 60, 40, 460, 480, [(0, "#f0963a", None), (.36, "#d3722a", None), (.74, "#a9501a", None), (1, "#7a3610", None)])
    d += lg("bone", 60, 40, 460, 480, [(0, "#f7f0dc", None), (.4, "#ded0b0", None), (1, "#b8a683", None)])
    d += lg("wax", 60, 40, 460, 480, [(0, "#fbf2da", None), (.5, "#e2cfa6", None), (1, "#b59a6c", None)])
    d += rg("pearl", 0, 0, 1, [(0, "#fffdf8", None), (.34, "#f4ebdd", None), (.7, "#d8c8b2", None), (1, "#a08a72", None)])
    d += rg("amber", 0, 0, 1, [(0, "#fff0c4", None), (.4, "#ffc65e", None), (.75, "#e08b1f", None), (1, "#a34f0c", None)])
    d += lg("snow", 60, 40, 460, 480, [(0, "#ffffff", None), (.45, "#f2fafe", None), (1, "#cfe4f2", None)])
    d += lg("plant", 60, 40, 460, 480, [(0, "#b6d488", None), (.42, "#7ea352", None), (1, "#45602c", None)])
    return d

_pid = [0]

def piece(path, gid, shadow=0, occ=.42, hi=.5, lo=.32, sw=8, dx=-2.5, dy=-2.5, grain=True, soft=1):
    """Four layers: contact shadow, base gradient, upper-left highlight, lower-right occlusion."""
    _pid[0] += 1
    cid = "cp%d" % _pid[0]
    s = f"<clipPath id='{cid}'><path d='{path}'/></clipPath>"
    if shadow:
        s += f"<g filter='url(#b6)' opacity='{occ}'><path d='{path}' fill='#000' transform='translate(2,{shadow})'/></g>"
    s += f"<path d='{path}' fill='url(#{gid})'" + (" filter='url(#gGrain)'" if grain else "") + "/>"
    s += (f"<g clip-path='url(#{cid})'>"
          f"<path d='{path}' fill='none' stroke='#ffffff' stroke-width='{sw}' opacity='{hi}' "
          f"transform='translate({dx},{dy})'/>"
          f"<path d='{path}' fill='none' stroke='#000000' stroke-width='{sw}' opacity='{lo}' "
          f"transform='translate({-dx*1.1},{-dy*1.1})'/></g>")
    if soft:
        s = f"<g filter='url(#soft{soft})'>" + s + "</g>"
    return s

def shade(path, op=.28, blur='b10', dx=0, dy=10, fill='#000'):
    return f"<g filter='url(#{blur})' opacity='{op}'><path d='{path}' fill='{fill}' transform='translate({dx},{dy})'/></g>"

def rim_light(path, w=3, op=.6, col='#ffffff', dy=-2):
    return (f"<path d='{path}' fill='none' stroke='{col}' stroke-width='{w}' opacity='{op}' "
            f"transform='translate(0,{dy})'/>")

def blob(cx, cy, r, n=26, wob=.12, seed=1.0):
    import random
    rnd = random.Random(seed)
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        rr = r * (1 + (rnd.random() - .5) * 2 * wob)
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d = "M" + f"{f(pts[0][0])} {f(pts[0][1])}"
    for i in range(1, n + 1):
        p, q = pts[i % n], pts[(i + 1) % n]
        d += f" Q{f(p[0])} {f(p[1])} {f((p[0]+q[0])/2)} {f((p[1]+q[1])/2)}"
    return d + " Z"

def leafd(cx, cy, L, W):
    return (f"M{f(cx)} {f(cy)} C{f(cx-L*.4)} {f(cy-W)} {f(cx-L*.8)} {f(cy-W*.6)} {f(cx-L)} {f(cy)} "
            f"C{f(cx-L*.8)} {f(cy+W*.6)} {f(cx-L*.4)} {f(cy+W)} {f(cx)} {f(cy)} Z")



def scale_about_center(svg, k):
    """Scale a finished layer about the canvas centre (used to fit art to the disc)."""
    i = svg.index('</defs>') + len('</defs>')
    return (svg[:i] + f"<g transform='translate(256,256) scale({k}) translate(-256,-256)'>"
            + svg[i:].replace('</svg>', '</g></svg>'))
