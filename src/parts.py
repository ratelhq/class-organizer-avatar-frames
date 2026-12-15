import math, random
from geo import band, pol, ink_arc, ragged, f

W = H = 512

def head(defs):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}"><defs>{defs}</defs>')

def blurs():
    return ("<filter id='b3' x='-30%' y='-30%' width='160%' height='160%'><feGaussianBlur stdDeviation='3'/></filter>"
            "<filter id='b6' x='-30%' y='-30%' width='160%' height='160%'><feGaussianBlur stdDeviation='6'/></filter>"
            "<filter id='b10' x='-40%' y='-40%' width='180%' height='180%'><feGaussianBlur stdDeviation='10'/></filter>"
            "<filter id='b16' x='-40%' y='-40%' width='180%' height='180%'><feGaussianBlur stdDeviation='16'/></filter>")

def grain_filter(freq=0.85, oct=4, seed=7):
    return (f"<filter id='grain' x='0' y='0' width='100%' height='100%'>"
            f"<feTurbulence type='fractalNoise' baseFrequency='{freq}' numOctaves='{oct}' seed='{seed}' stitchTiles='stitch'/>"
            "<feColorMatrix type='saturate' values='0'/></filter>")

def grainy(fid, freq=0.9, seed=7, amp=0.42, oct=4):
    """Texture baked into the shape's own alpha: overlay noise, no extra layers."""
    lo, sl = 0.5 - amp / 2, amp
    return (f"<filter id='{fid}' x='-8%' y='-8%' width='116%' height='116%'>"
            f"<feTurbulence type='fractalNoise' baseFrequency='{freq}' numOctaves='{oct}' seed='{seed}' stitchTiles='stitch' result='n'/>"
            "<feColorMatrix in='n' type='saturate' values='0' result='g'/>"
            f"<feComponentTransfer in='g' result='gc'><feFuncR type='linear' slope='{sl}' intercept='{lo}'/>"
            f"<feFuncG type='linear' slope='{sl}' intercept='{lo}'/>"
            f"<feFuncB type='linear' slope='{sl}' intercept='{lo}'/></feComponentTransfer>"
            "<feComposite in='gc' in2='SourceGraphic' operator='in' result='gm'/>"
            "<feBlend in='SourceGraphic' in2='gm' mode='overlay'/></filter>")

def wet_filter(scale=13, freq='0.03 0.055', seed=5):
    return (f"<filter id='wet' x='-25%' y='-25%' width='150%' height='150%'>"
            f"<feTurbulence type='fractalNoise' baseFrequency='{freq}' numOctaves='3' seed='{seed}' result='t'/>"
            f"<feDisplacementMap in='SourceGraphic' in2='t' scale='{scale}' xChannelSelector='R' yChannelSelector='G'/></filter>")

def rgo(i, stops, cx=0.42, cy=0.36, r=0.62):
    ss = "".join(f"<stop offset='{o}' stop-color='{c}'" + (f" stop-opacity='{a}'" if a is not None else "") + "/>"
                 for o, c, a in stops)
    return f"<radialGradient id='{i}' cx='{cx}' cy='{cy}' r='{r}'>{ss}</radialGradient>"

def lg(i, x1, y1, x2, y2, stops):
    s = "".join(f"<stop offset='{o}' stop-color='{c}'" + (f" stop-opacity='{a}'" if a is not None else "") + "/>"
                for o, c, a in stops)
    return f"<linearGradient id='{i}' x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' gradientUnits='userSpaceOnUse'>{s}</linearGradient>"

def rg(i, cx, cy, r, stops, fx=None, fy=None):
    s = "".join(f"<stop offset='{o}' stop-color='{c}'" + (f" stop-opacity='{a}'" if a is not None else "") + "/>"
                for o, c, a in stops)
    foc = f" fx='{fx}' fy='{fy}'" if fx is not None else ""
    return f"<radialGradient id='{i}' cx='{cx}' cy='{cy}' r='{r}'{foc} gradientUnits='userSpaceOnUse'>{s}</radialGradient>"

def blob(cx, cy, lobes, n=72, thr=1.0):
    """Star-shaped metaball outline through lobes [(dx,cy,r),...]."""
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        lo, hi = 1.0, 400.0
        for _ in range(40):
            m = (lo + hi) / 2
            x, y = cx + m * math.cos(a), cy + m * math.sin(a)
            v = sum(r * r / max(1e-6, (x - (cx + dx)) ** 2 + (y - (cy + dy)) ** 2) for dx, dy, r in lobes)
            if v > thr:
                lo = m
            else:
                hi = m
        pts.append((cx + lo * math.cos(a), cy + lo * math.sin(a)))
    d = f"M{f(pts[0][0])} {f(pts[0][1])}"
    for i in range(1, n + 1):
        p, q = pts[i % n], pts[(i + 1) % n]
        d += f" Q{f(p[0])} {f(p[1])} {f((p[0]+q[0])/2)} {f((p[1]+q[1])/2)}"
    return d + " Z"

# ---------------------------------------------------------------- GOTHAM
def g_out(a):
    return 238 + 5 * math.cos((a - 270) * math.pi / 90)

def portal_poly(dro=0.0, dri=0.0, yi=366.0, yo=372.0, n=44):
    """Portal arch: semicircular head on two vertical legs, outer edge tapered."""
    lo, li = 256 - g_out(180) + dro, 256 - 197 - dri
    pts = [(lo, yo)]
    for i in range(n + 1):
        a = 180 + 180 * i / n
        pts.append(pol(a, g_out(a) - dro))
    pts.append((512 - lo, yo))
    pts.append((512 - li, yi))
    for i in range(n + 1):
        a = 360 - 180 * i / n
        pts.append(pol(a, 197 + dri))
    pts.append((li, yi))
    return pts

def poly(pts):
    d = "M" + f"{f(pts[0][0])} {f(pts[0][1])}"
    for p in pts[1:]:
        d += f" L{f(p[0])} {f(p[1])}"
    return d + " Z"

def arch_band(ao, ai):
    return poly(portal_poly(ao, ai) + list(reversed(portal_poly(0, 0))))

def outline_of(ao=0.0, ai=0.0):
    p = portal_poly(ao, ai)
    d = "M" + f"{f(p[0][0])} {f(p[0][1])}"
    for q in p[1:]:
        d += f" L{f(q[0])} {f(q[1])}"
    return d

ARCH = poly(portal_poly())
PLINTH_L = "M12 336 L64 336 L64 372 L12 372 Z"
PLINTH_R = "M448 336 L500 336 L500 372 L448 372 Z"
KS = ("M219 3 L232 1 L272 2 L291 3 L288 18 L284 32 L277 50 L266 57 L256 59 "
      "L246 57 L235 50 L228 32 L224 18 Z")

def gotham():
    d = blurs() + grainy('gIron', 0.42, 11, 0.085) + grainy('gRock', 0.55, 5, 0.13)
    d += lg("face", 20, 0, 470, 400, [(0, "#2a333b", None), (0.3, "#1d242b", None), (0.7, "#12181d", None), (1, "#080b0e", None)])
    d += lg("bead", 16, 0, 460, 390, [(0, "#a7b9c6", None), (0.2, "#69767f", None), (0.5, "#2e373f", None), (1, "#0c1115", None)])
    d += lg("hi", 10, 0, 400, 320, [(0, "#f2f9fe", "1"), (0.28, "#b3c4d0", "0.5"), (1, "#3a4753", "0")])
    d += rg("rivet", 250, 250, 11, [(0, "#c1cfda", None), (0.42, "#78858f", None), (0.78, "#363f47", None), (1, "#131920", None)])
    d += lg("lime", 208, 0, 306, 66, [(0, "#cdc6b5", None), (0.3, "#b3ab98", None), (0.62, "#8d8574", None), (1, "#6a6355", None)])
    d += f"<clipPath id='av'><circle cx='256' cy='256' r='195'/></clipPath>"
    b = head(d)
    b += (f"<g clip-path='url(#av)'><g filter='url(#b10)' opacity='.8'>"
          f"<path d='{ARCH}' fill='#000' transform='translate(2,10)'/></g></g>")
    for sh in (ARCH, PLINTH_L, PLINTH_R):
        b += f"<g filter='url(#b16)' opacity='.5'><path d='{sh}' fill='#000' transform='translate(5,14)'/></g>"
    b += f"<path d='{ARCH}' fill='url(#face)' filter='url(#gIron)'/>"
    b += f"<path d='{outline_of()}' fill='none' stroke='url(#bead)' stroke-width='7'/>"
    b += f"<path d='{outline_of()}' fill='none' stroke='#04060a' stroke-width='1.5' opacity='.9'/>"
    b += f"<path d='{arch_band(0,0) if False else outline_of(7,7)}' fill='none' stroke='#04060a' stroke-width='2.2' opacity='.45'/>"
    b += f"<path d='{outline_of(7,7)}' fill='none' stroke='url(#hi)' stroke-width='1.3' opacity='.3'/>"
    b += f"<path d='{outline_of(0,0)}' fill='none' stroke='url(#hi)' stroke-width='1.7' opacity='.7'/>"
    for sh in (PLINTH_L, PLINTH_R):
        b += f"<path d='{sh}' fill='url(#face)' filter='url(#gIron)'/>"
        b += f"<path d='{sh}' fill='none' stroke='url(#bead)' stroke-width='5'/>"
        b += f"<path d='{sh}' fill='none' stroke='#04060a' stroke-width='1.4' opacity='.8'/>"
        b += f"<path d='{sh}' fill='none' stroke='url(#hi)' stroke-width='1.3' opacity='.6' transform='translate(0,-2)'/>"
    for a in (214, 232, 250, 290, 308, 326):
        x, y = pol(a, 216)
        b += (f"<g filter='url(#b3)' opacity='.55'><circle cx='{f(x+1)}' cy='{f(y+2.5)}' r='6.4' fill='#000'/></g>"
              f"<circle cx='{f(x)}' cy='{f(y)}' r='6.4' fill='url(#rivet)'/>"
              f"<circle cx='{f(x-1.6)}' cy='{f(y-1.9)}' r='1.9' fill='#e6f1f8' opacity='.7'/>")
    b += "</svg>"

    d2 = blurs() + grainy('gRock', 0.55, 5, 0.14)
    d2 += lg("lime", 219, 0, 291, 60, [(0, "#bcb5a4", None), (0.34, "#a7a08e", None), (0.68, "#867e6d", None), (1, "#655e51", None)])
    d2 += lg("limeL", 214, 0, 250, 58, [(0, "#cbc4b2", None), (1, "#aca492", None)])
    d2 += lg("limeR", 268, 0, 296, 58, [(0, "#8a8271", None), (1, "#5a5347", None)])
    d2 += f"<clipPath id='ks'><path d='{KS}'/></clipPath>"
    f2 = head(d2)
    # shadow in the joint: the stone sits into the arch, not on top
    f2 += f"<g filter='url(#b6)' opacity='.8'><path d='{KS}' fill='#000' transform='translate(1,8)'/></g>"
    f2 += f"<g filter='url(#b3)' opacity='.5'><path d='M226 44 Q256 56 288 44' stroke='#000' stroke-width='6' fill='none'/></g>"
    f2 += f"<path d='{KS}' fill='url(#lime)' filter='url(#gRock)'/>"
    f2 += "<g clip-path='url(#ks)'>"
    # three chiselled planes, light from upper left
    f2 += "<path d='M219 3 L232 1 L246 2 L246 58 L235 50 L228 32 L224 18 Z' fill='url(#limeL)'/>"
    f2 += "<path d='M266 2 L272 2 L291 3 L288 18 L284 32 L277 50 L266 57 Z' fill='url(#limeR)'/>"
    f2 += "<path d='M246 2 L246 58' stroke='#5c5548' stroke-width='1.8' opacity='.4'/>"
    f2 += "<path d='M266 2 L266 57' stroke='#5c5548' stroke-width='1.8' opacity='.5'/>"
    f2 += "<path d='M248 2 L248 56' stroke='#d6cfbd' stroke-width='1.2' opacity='.3'/>"
    # recessed panel, taller than wide
    f2 += "<path d='M240 13 L272 13 L268 43 L244 43 Z' fill='#8d8574' opacity='.55'/>"
    f2 += "<path d='M240 13 L272 13' stroke='#443e33' stroke-width='2.6' opacity='.6'/>"
    f2 += "<path d='M240 15 L272 15' stroke='#d9d2c0' stroke-width='1.2' opacity='.28'/>"
    f2 += "<path d='M244 43 L268 43' stroke='#dfd8c6' stroke-width='1.8' opacity='.34'/>"
    f2 += "<path d='M244 41 L268 41' stroke='#443e33' stroke-width='1.4' opacity='.4'/>"
    # chips
    f2 += "<path d='M291 3 L285 9 L292 11 Z' fill='#4a4438' opacity='.6'/>"
    f2 += "<path d='M219 3 L226 8 L218 10 Z' fill='#4a4438' opacity='.5'/>"
    f2 += "<path d='M277 50 L270 57 L280 55 Z' fill='#4a4438' opacity='.45'/>"
    f2 += "<path d='M232 1 L238 6 L230 6 Z' fill='#e0d9c7' opacity='.35'/>"
    f2 += "</g>"
    f2 += f"<path d='{KS}' fill='none' stroke='#37312a' stroke-width='1.7' opacity='.55'/>"
    f2 += "</svg>"
    return b, f2

# -------------------------------------------------------------- AKATSUKI
def cloud(cx, cy, sc=1.0, rot=-25.0):
    """Painted cloud: central mass, scalloped lobes that pinch back in, two tendrils."""
    rx, ry = 50.0, 24.0
    angs = [180, 210, 240, 270, 300, 330, 360, 30, 60, 90, 120, 150]
    fac = [1.30, 1.34, 1.32, 1.34, 1.32, 1.26, 1.12, 1.10, 1.10, 1.10, 1.10, 1.18]
    P = [(rx * math.cos(math.radians(a)), ry * math.sin(math.radians(a))) for a in angs]

    def outward(m, p0, p1):
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]
        L = math.hypot(dx, dy)
        n = (-dy / L, dx / L)
        if (m[0] + n[0]) ** 2 + (m[1] + n[1]) ** 2 < m[0] ** 2 + m[1] ** 2:
            n = (-n[0], -n[1])
        return n, L

    d = f"M{f(P[0][0])} {f(P[0][1])}"
    lobes = []
    for k in range(12):
        p0, p1 = P[k], P[(k + 1) % 12]
        m = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2)
        n, L = outward(m, p0, p1)
        a0 = angs[k]
        a1 = angs[(k + 1) % 12] + (360 if k == 11 else 0)
        am = math.radians((a0 + a1) / 2)
        fc = fac[k]
        ax, ay = rx * fc * math.cos(am), ry * fc * math.sin(am)
        h = max(3.0, math.hypot(ax, ay) - math.hypot(m[0], m[1]))
        R = L * L / (8 * h) + h / 2
        cxp, cyp = m[0] - n[0] * (R - h), m[1] - n[1] * (R - h)
        ux, uy = p0[0] - cxp, p0[1] - cyp
        vx, vy = p1[0] - cxp, p1[1] - cyp
        sweep = 1 if (ux * vy - uy * vx) > 0 else 0
        d += f" A{f(R)} {f(R)} 0 0 {sweep} {f(p1[0])} {f(p1[1])}"
        lobes.append((ax, ay, L / 2 * 0.95))
    d += " Z"
    tend = ("M-47 -5 Q-64 -8 -74 0 Q-64 5 -47 7 Z "
            "M47 -6 Q64 -8 74 0 Q64 4 47 6 Z")
    tr = f"translate({f(cx)},{f(cy)}) rotate({rot}) scale({sc})"
    return d, tend, tr, lobes


def akatsuki():
    a0, a1 = -44, -256
    ink = ink_arc(a0, a1, 222, 86, 36, wob=1.0, steps=46)
    d = blurs() + grainy('gInk', 0.6, 21, 0.09)
    d += lg("ink", 30, 60, 480, 420, [(0, "#23272c", None), (0.32, "#15181b", None), (1, "#050607", None)])
    d += f"<clipPath id='ik'><path d='{ink}'/></clipPath>"
    d += f"<clipPath id='av'><circle cx='256' cy='256' r='195'/></clipPath>"
    b = head(d)
    b += (f"<g clip-path='url(#av)'><g filter='url(#b10)' opacity='.6'>"
          f"<path d='{ink}' fill='#000' transform='translate(0,7)'/></g></g>")
    b += f"<g filter='url(#b16)' opacity='.55'><path d='{ink}' fill='#000' transform='translate(2,12)'/></g>"
    b += f"<path d='{ink}' fill='url(#ink)' filter='url(#gInk)'/>"
    # dry-brush tails: the brush lifts off at both ends
    tails = [(-30, -47, 227, 9, 1.3, .7), (-36, -54, 206, 6, 1.0, .5),
             (-251, -245, 233, 6, 2.0, .45), (-247, -242, 212, 5, 1.6, .35)]
    for ta0, ta1, tr, tw0, tw1, op in tails:
        b += f"<path d='{ink_arc(ta0, ta1, tr, tw0, tw1, wob=0.5, steps=16)}' fill='url(#ink)' opacity='{op}'/>"
    b += f"<g opacity='.3'><path d='{ink}' fill='none' stroke='#707a86' stroke-width='1.3'/></g>"
    b += (f"<g clip-path='url(#ik)'><g filter='url(#b3)' opacity='.2'>"
          f"<path d='{ink_arc(-74, -176, 248, 6, 3)}' fill='#c3ced6'/></g></g>")
    b += "</svg>"

    # front: the red cloud, painted on the ink
    cx, cy = pol(-115, 214)
    cl, tend, ctr, lobes = cloud(cx, cy, 1.05, rot=-25.0)
    d2 = blurs() + grainy('gCloud', 0.58, 9, 0.13)
    d2 += lg("red", -52, -40, 48, 30, [(0, "#c9483f", None), (0.30, "#b8342e", None),
                                       (0.66, "#952023", None), (1, "#6b1218", None)])
    d2 += f"<clipPath id='cl'><path d='{cl}' transform='{ctr}'/><path d='{tend}' transform='{ctr}'/></clipPath>"
    f2 = head(d2)
    # contact shadow where the cloud sits on the ink
    f2 += (f"<g filter='url(#b3)' opacity='.5' transform='translate(1,4)'><g transform='{ctr}'>"
           f"<path d='{cl}' fill='#000'/><path d='{tend}' fill='#000'/></g></g>")
    f2 += (f"<g filter='url(#b6)' opacity='.42' transform='translate(2,9)'><g transform='{ctr}'>"
           f"<path d='{cl}' fill='#000'/><path d='{tend}' fill='#000'/></g></g>")
    f2 += "<g clip-path='url(#cl)'>"
    f2 += f"<g transform='{ctr}'><path d='{cl}' fill='url(#red)' filter='url(#gCloud)'/>"
    f2 += f"<path d='{tend}' fill='url(#red)' filter='url(#gCloud)'/></g>"
    for lx, ly, lr in lobes:
        f2 += (f"<g filter='url(#b3)' opacity='.5'><ellipse cx='{f(lx)}' cy='{f(ly+7.5)}' "
               f"rx='{f(lr)}' ry='10' fill='#5f0d14'/></g>")
    f2 += "<g filter='url(#b16)' opacity='.22'><ellipse cx='-18' cy='-16' rx='30' ry='12' fill='#e2645a'/></g>"
    f2 += "<g filter='url(#b16)' opacity='.18'><ellipse cx='30' cy='2' rx='22' ry='9' fill='#e2645a'/></g>"
    f2 += "<g filter='url(#b10)' opacity='.24'><ellipse cx='-44' cy='6' rx='18' ry='8' fill='#5f0d14'/></g>"
    f2 += "<g filter='url(#b10)' opacity='.2'><ellipse cx='20' cy='-4' rx='16' ry='7' fill='#5f0d14'/></g>"
    f2 += "<g filter='url(#b3)' opacity='.34'><ellipse cx='-24' cy='-30' rx='19' ry='7' fill='#f79a8c' transform='rotate(-20 -24 -30)'/></g>"
    f2 += "</g>"
    f2 += f"<g transform='{ctr}'><path d='{cl}' fill='none' stroke='#5a0c13' stroke-width='5' opacity='.18'/>"
    f2 += f"<path d='{tend}' fill='none' stroke='#5a0c13' stroke-width='4' opacity='.18'/></g>"
    f2 += "</g>"
    f2 += "</svg>"
    return b, f2

# ---------------------------------------------------------------- WANTED
def wanted():
    pw = ragged(132, 402, 220, 27, seed=3.1, steps=96, amp=4.2)
    d = blurs() + grainy('gPaper', 0.9, 3, 0.30, 5) + grainy('gBrass', 2.0, 8, 0.20)
    d += lg("paper", 40, 40, 470, 470, [(0, "#f2e8cd", None), (0.34, "#e6d8b4", None),
                                        (0.7, "#d3c096", None), (1, "#b8a274", None)])
    d += rg("dome", 250, 250, 12, [(0, "#fbeecb", None), (0.4, "#d9b264", None), (0.8, "#8f6a26", None), (1, "#4d3410", None)])
    d += f"<clipPath id='pw'><path d='{pw}'/></clipPath>"
    d += f"<clipPath id='av'><circle cx='256' cy='256' r='195'/></clipPath>"
    b = head(d)
    b += (f"<g clip-path='url(#av)'><g filter='url(#b10)' opacity='.55'>"
          f"<path d='{pw}' fill='#000' transform='translate(1,8)'/></g></g>")
    b += f"<g filter='url(#b16)' opacity='.45'><path d='{pw}' fill='#000' transform='translate(3,13)'/></g>"
    b += f"<path d='{pw}' fill='url(#paper)' filter='url(#gPaper)'/>"
    b += f"<g clip-path='url(#pw)'>"
    b += f"<g filter='url(#b16)' opacity='.34'><ellipse cx='120' cy='150' rx='52' ry='38' fill='#7d5c2c' transform='rotate(-18 120 150)'/></g>"
    b += f"<g filter='url(#b10)' opacity='.26'><ellipse cx='400' cy='300' rx='44' ry='30' fill='#6b4a22'/></g>"
    b += f"<g filter='url(#b3)' opacity='.3'><path d='M60 300 Q256 262 452 300' stroke='#8a6c3c' stroke-width='3' fill='none'/></g>"
    b += f"<g filter='url(#b3)' opacity='.35'><path d='M60 296 Q256 258 452 296' stroke='#fdf6e2' stroke-width='2.4' fill='none'/></g>"
    b += f"<path d='{pw}' fill='none' stroke='#8a7038' stroke-width='5' opacity='.35'/>"
    b += f"<path d='{pw}' fill='none' stroke='#fdf6e0' stroke-width='1.6' opacity='.5'/>"
    b += "</g>"
    b += "</svg>"

    flap = "M96 366 L150 352 L166 386 L152 402 L158 424 L124 416 L110 396 L118 380 Z"
    d2 = blurs() + grainy('gBrass2', 2.0, 8, 0.20) + grainy('gPaper2', 0.9, 5, 0.30, 5)
    d2 += rgo("dome", [(0, "#fff6da", None), (0.3, "#e8c47c", None), (0.68, "#a87d2c", None), (1, "#4a3310", None)])
    d2 += lg("paper2", 100, 360, 180, 430, [(0, "#efe3c4", None), (0.5, "#ddcda6", None), (1, "#b9a274", None)])
    f2 = head(d2)
    for a in (156, 267, 378):
        x, y = pol(a, 219)
        f2 += (f"<g filter='url(#b3)' opacity='.55'><circle cx='{f(x+1.5)}' cy='{f(y+3)}' r='10.5' fill='#000'/></g>"
               f"<circle cx='{f(x)}' cy='{f(y)}' r='10' fill='url(#dome)' filter='url(#gBrass2)'/>"
               f"<circle cx='{f(x)}' cy='{f(y)}' r='10' fill='none' stroke='#3d2a0b' stroke-width='1.6' opacity='.65'/>"
               f"<circle cx='{f(x-2.6)}' cy='{f(y-3)}' r='2.6' fill='#fff8e2' opacity='.85'/>")
    f2 += f"<g filter='url(#b6)' opacity='.5'><path d='{flap}' fill='#000' transform='translate(3,7)'/></g>"
    f2 += f"<path d='{flap}' fill='url(#paper2)' filter='url(#gPaper2)'/>"
    f2 += f"<path d='{flap}' fill='none' stroke='#8a7038' stroke-width='2.6' opacity='.45'/>"
    f2 += f"<path d='M98 368 L152 354' fill='none' stroke='#fdf6e0' stroke-width='2.4' opacity='.65'/>"
    f2 += f"<g filter='url(#b3)' opacity='.28'><path d='M150 352 L166 386 L152 402' fill='none' stroke='#6b5222' stroke-width='3'/></g>"
    f2 += "</svg>"
    return b, f2

# ------------------------------------------------------------------ GEAR
def hexa(cx, cy, r):
    pts = [(cx + r * math.cos(math.radians(60 * i - 90)), cy + r * math.sin(math.radians(60 * i - 90))) for i in range(6)]
    return "M" + " L".join(f"{f(x)} {f(y)}" for x, y in pts) + " Z"

def gear():
    gb = band(148, 392, 197, 243)
    d = blurs() + grainy('gBrass', 1.6, 8, 0.26) + grainy('gPatina', 0.7, 4, 0.4)
    d += lg("brass", 30, 0, 470, 420, [(0, "#f0d59a", None), (0.22, "#cfae66", None), (0.5, "#a8842f", None), (0.78, "#7d5c1d", None), (1, "#4a3611", None)])
    d += lg("edge", 20, 0, 460, 400, [(0, "#fff4d6", None), (0.3, "#e3c07a", None), (0.7, "#8a6624", None), (1, "#3f2e0e", None)])
    d += f"<clipPath id='gb'><path d='{gb}'/></clipPath>"
    d += f"<clipPath id='av'><circle cx='256' cy='256' r='195'/></clipPath>"
    b = head(d)
    b += (f"<g clip-path='url(#av)'><g filter='url(#b10)' opacity='.6'>"
          f"<path d='{gb}' fill='#000' transform='translate(1,8)'/></g></g>")
    b += f"<g filter='url(#b16)' opacity='.45'><path d='{gb}' fill='#000' transform='translate(3,13)'/></g>"
    b += f"<path d='{gb}' fill='url(#brass)' filter='url(#gBrass)'/>"
    b += f"<path d='{gb}' fill='none' stroke='url(#edge)' stroke-width='7'/>"
    b += f"<path d='{band(148,392,236,237.8)}' fill='none' stroke='#fff0cc' stroke-width='1.8' opacity='.55'/>"
    b += f"<path d='{band(148,392,206,207.8)}' fill='none' stroke='#3a2a0c' stroke-width='1.8' opacity='.5'/>"
    b += f"<path d='{band(148,392,197,204)}' fill='#2e2109' opacity='.35'/>"
    for i in range(72):
        a = 148 + i * (244 / 72)
        p0, p1 = pol(a, 236.5), pol(a, 242.5)
        b += f"<path d='M{f(p0[0])} {f(p0[1])} L{f(p1[0])} {f(p1[1])}' stroke='#4a3611' stroke-width='1.6' opacity='.45'/>"
    b += f"<g clip-path='url(#gb)'><g filter='url(#b10)' opacity='.3'>"
    b += f"<ellipse cx='120' cy='330' rx='44' ry='26' fill='#3d4a2a' transform='rotate(-24 120 330)'/>"
    b += f"<ellipse cx='400' cy='140' rx='38' ry='22' fill='#3d4a2a' transform='rotate(18 400 140)'/></g>"
    b += f"<g filter='url(#b3)' opacity='.5'><path d='{band(196,216,236,241)}' fill='none' stroke='#ffeec2' stroke-width='2.6'/></g>"
    b += f"<g filter='url(#b10)' opacity='.5'><path d='{band(200,300,224,240)}' fill='#fff3cf'/></g></g>"
    b += "</svg>"

    d2 = blurs() + grainy('gBrass3', 1.8, 8, 0.24)
    d2 += lg("steel", 220, 4, 300, 76, [(0, "#f6e6bd", None), (0.26, "#d8b56b", None), (0.6, "#a17b31", None), (1, "#5f4415", None)])
    d2 += rgo("washer", [(0, "#e2c17a", None), (0.5, "#b18a3a", None), (1, "#5a3f13", None)], 0.4, 0.34, 0.7)
    f2 = head(d2)
    f2 += f"<g filter='url(#b6)' opacity='.65'><path d='{hexa(256,44,38)}' fill='#000' transform='translate(2,8)'/></g>"
    f2 += f"<circle cx='256' cy='40' r='44' fill='url(#washer)' filter='url(#gBrass3)'/>"
    f2 += f"<circle cx='256' cy='40' r='44' fill='none' stroke='#3d2a0b' stroke-width='2.2' opacity='.55'/>"
    f2 += f"<path d='{hexa(256,40,35)}' fill='url(#steel)' filter='url(#gBrass3)'/>"
    f2 += f"<path d='{hexa(256,40,35)}' fill='none' stroke='#3d2a0b' stroke-width='2.4' opacity='.65'/>"
    f2 += f"<path d='{hexa(256,40,25)}' fill='none' stroke='#fff2cf' stroke-width='2' opacity='.3'/>"
    f2 += f"<g filter='url(#b3)' opacity='.6'><path d='M226 22 L286 22' stroke='#fff6dd' stroke-width='6' stroke-linecap='round'/></g>"
    f2 += f"<path d='M256 30 L256 50' stroke='#3d2a0b' stroke-width='5' stroke-linecap='round' opacity='.55'/>"
    f2 += "</svg>"
    return b, f2


# ----------------------------------------------------------------- GIRLY
def girly():
    rnd = random.Random(7.7)
    A0, A1, N = 154.0, 396.0, 17
    pearls = []
    for i in range(N):
        t = i / (N - 1)
        a = A0 + (A1 - A0) * t + rnd.uniform(-2.6, 2.6)
        rr = 222 + 7.0 * math.sin(2.1 * math.pi * t + 0.7)
        sz = 17.0 + 8.0 * math.sin(math.pi * t) ** 0.8 + rnd.uniform(-3.2, 3.2)
        pearls.append([a, rr, sz])
    for idx, dip, grow in ((4, 12.0, 3.8), (12, 10.0, 3.2)):
        pearls[idx][1] -= dip
        pearls[idx][2] += grow
    pearls = [(pol(a, rr)[0], pol(a, rr)[1], sz) for a, rr, sz in pearls]

    _uid = [0]

    _uid = [0]

    def bead(x, y, r, k):
        _uid[0] += 1
        cid = "pc%d" % _uid[0]
        return (f"<clipPath id='{cid}'><circle cx='{f(x)}' cy='{f(y)}' r='{f(r*0.99)}'/></clipPath>"
                f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(r)}' fill='url(#pearl)' filter='url(#gPearl)'/>"
                f"<g clip-path='url(#{cid})'>"
                f"<g filter='url(#b3)' opacity='.4'><ellipse cx='{f(x)}' cy='{f(y+0.62*r)}' "
                f"rx='{f(0.92*r)}' ry='{f(0.52*r)}' fill='#8a7160'/></g>"
                f"<g filter='url(#b3)' opacity='.45'><ellipse cx='{f(x)}' cy='{f(y+0.86*r)}' "
                f"rx='{f(0.66*r)}' ry='{f(0.20*r)}' fill='#fff6e8'/></g>"
                f"<g filter='url(#b3)' opacity='.5'><ellipse cx='{f(x-0.30*r)}' cy='{f(y-0.62*r)}' "
                f"rx='{f(0.52*r)}' ry='{f(0.26*r)}' fill='#ffffff'/></g>"
                f"</g>"
                f"<circle cx='{f(x-0.34*r)}' cy='{f(y-0.36*r)}' r='{f(0.19*r)}' fill='#ffffff' opacity='.75' filter='url(#b3)'/>"
                f"<circle cx='{f(x-0.34*r)}' cy='{f(y-0.36*r)}' r='{f(0.065*r)}' fill='#ffffff'/>")

    d = blurs() + grainy('gPearl', 2.4, 7, 0.10, 3) + grainy('gSilk', 1.2, 9, 0.12, 4)
    d += rgo("pearl", [(0, "#fffdf8", None), (0.26, "#f9f1e5", None), (0.58, "#e2d3c0", None),
                       (0.83, "#c1ac96", None), (1, "#8e7663", None)], 0.36, 0.30, 0.78)
    d += lg("silk", 0, -40, 0, 60, [(0, "#f9ddd7", None), (0.34, "#e8b1ab", None),
                                    (0.68, "#c87d80", None), (1, "#95505b", None)])
    d += lg("silk2", -20, -30, 30, 50, [(0, "#fcebe4", None), (0.45, "#e7b3ac", None), (1, "#a55f68", None)])
    d += lg("silk3", 0, 0, 0, 90, [(0, "#dfa49f", None), (0.5, "#c07a7e", None), (1, "#8d4a56", None)])
    d += f"<clipPath id='av'><circle cx='256' cy='256' r='195'/></clipPath>"
    b = head(d)
    b += (f"<g clip-path='url(#av)'><g filter='url(#b10)' opacity='.5'>"
          + "".join(f"<circle cx='{f(x)}' cy='{f(y+9)}' r='{f(r+1)}'/>" for x, y, r in pearls)
          + "</g></g>")
    b += (f"<g filter='url(#b16)' opacity='.45'>"
          + "".join(f"<circle cx='{f(x+2)}' cy='{f(y+10)}' r='{f(r)}' fill='#000'/>" for x, y, r in pearls)
          + "</g>")
    over = [4, 12]
    for k, (x, y, r) in enumerate(pearls):
        if k not in over:
            b += bead(x, y, r, k)
    for k in over:
        x, y, r = pearls[k]
        b += f"<g filter='url(#b6)' opacity='.4'><circle cx='{f(x+1)}' cy='{f(y+4)}' r='{f(r)}' fill='#000'/></g>"
        b += bead(x, y, r, k)
    b += "</svg>"

    d2 = blurs() + grainy('gSilk2', 1.2, 9, 0.11, 4)
    d2 += lg("rib", 136, 44, 162, 82, [(0, "#fff8f2", None), (0.32, "#f5ccc4", None),
                                       (0.72, "#db9b9b", None), (1, "#a85e69", None)])
    d2 += lg("tail", 120, 60, 150, 140, [(0, "#fbe7df", None), (0.38, "#efc0b8", None),
                                         (0.78, "#d18f92", None), (1, "#9d5560", None)])
    d2 += lg("tail2", 156, 60, 176, 120, [(0, "#f7dcd4", None), (0.45, "#e4ada9", None), (1, "#a85e69", None)])
    d2 += lg("knot", 140, 52, 158, 74, [(0, "#fdeee6", None), (0.40, "#eebbb4", None), (1, "#a85e69", None)])
    f2 = head(d2)
    f2 += "<ellipse cx='156' cy='78' rx='46' ry='30' fill='#000' opacity='.24' filter='url(#b10)'/>"
    band_p = ink_arc(-90, -150, 222, 17.0, 9.0, wob=0.5, steps=30)
    # ribbon band around the strand, with its shadow on the pearls below it
    f2 += f"<path d='{band_p}' fill='url(#rib)' filter='url(#gSilk2)'/>"
    f2 += f"<clipPath id='rb'><path d='{band_p}'/></clipPath>"
    f2 += "<g clip-path='url(#rb)'>"
    f2 += f"<g filter='url(#b3)' opacity='.5'><path d='{ink_arc(-90, -150, 213, 7, 4)}' stroke='#7d3c49' stroke-width='7' fill='none'/></g>"
    f2 += f"<g filter='url(#b3)' opacity='.45'><path d='{ink_arc(-90, -150, 229.5, 3.5, 2)}' stroke='#fffaf6' stroke-width='3.4' fill='none'/></g>"
    f2 += "</g>"
    # the strand passes in front where the band tucks behind the pearls
    for k in (4, 8):
        f2 += bead(pearls[k][0], pearls[k][1], pearls[k][2], k)
    # tails
    T1 = "M141 66 C137 88 131 112 125 131 L139 136 L132 145 L147 140 C151 115 154 89 155 69 Z"
    T2 = "M153 68 C156 87 159 103 162 116 L175 111 L169 122 L182 117 C173 99 167 82 163 70 Z"
    f2 += f"<g filter='url(#b3)' opacity='.4'><g transform='translate(2,5)' fill='#000'><path d='{T1}'/><path d='{T2}'/></g></g>"
    f2 += f"<path d='{T1}' fill='url(#tail)' filter='url(#gSilk2)'/>"
    f2 += f"<path d='{T2}' fill='url(#tail2)' filter='url(#gSilk2)'/>"
    f2 += "<path d='M125 131 L139 136 L132 145 L147 140 L143 133 L129 128 Z' fill='#8a4653' opacity='.55'/>"
    f2 += "<path d='M162 116 L175 111 L169 122 L182 117 L177 110 L164 105 Z' fill='#8a4653' opacity='.5'/>"
    f2 += "<path d='M139 74 C135 94 130 114 126 130' fill='none' stroke='#8a4653' stroke-width='2.8' opacity='.38'/>"
    f2 += "<path d='M142 74 C138 94 133 114 129 130' fill='none' stroke='#fff2ea' stroke-width='1.6' opacity='.4'/>"
    f2 += "<path d='M157 74 C159 90 161 104 164 115' fill='none' stroke='#8a4653' stroke-width='2.6' opacity='.32'/>"
    f2 += "<path d='M160 74 C162 90 164 104 167 115' fill='none' stroke='#fff2ea' stroke-width='1.5' opacity='.35'/>"
    # short loops tucked into the knot
    for cx, cy, rot, cid in ((137, 54, -30, 'l1'), (159, 53, 28, 'l2')):
        f2 += f"<g transform='translate({cx},{cy}) rotate({rot})'>"
        f2 += f"<clipPath id='{cid}'><ellipse cx='0' cy='0' rx='10' ry='6'/></clipPath>"
        f2 += "<ellipse cx='0' cy='0' rx='10' ry='6' fill='url(#tail2)' filter='url(#gSilk2)'/>"
        f2 += f"<g clip-path='url(#{cid})'>"
        f2 += "<g filter='url(#b3)' opacity='.5'><ellipse cx='0' cy='6' rx='11' ry='5' fill='#8a4653'/></g>"
        f2 += "<g filter='url(#b3)' opacity='.45'><ellipse cx='-1' cy='-4' rx='8' ry='3' fill='#fffaf6'/></g>"
        f2 += "</g></g>"
    # knot
    K = "M139 54 Q148 48 157 54 Q162 62 157 70 Q148 76 139 70 Q134 62 139 54 Z"
    f2 += "<g filter='url(#b3)' opacity='.65'><ellipse cx='149' cy='74' rx='14' ry='5' fill='#5e2b37'/></g>"
    f2 += f"<path d='{K}' fill='url(#knot)' filter='url(#gSilk2)'/>"
    f2 += "<path d='M140 58 Q148 53 156 58' fill='none' stroke='#fff6f0' stroke-width='2.6' opacity='.5'/>"
    f2 += "<path d='M140 68 Q148 72 156 68' fill='none' stroke='#6f3542' stroke-width='2.6' opacity='.45'/>"
    f2 += "<path d='M147 52 C145 58 145 66 147 72' fill='none' stroke='#6f3542' stroke-width='2.4' opacity='.4'/>"
    f2 += "<path d='M150 52 C148 58 148 66 150 72' fill='none' stroke='#fdeae4' stroke-width='1.4' opacity='.4'/>"
    f2 += "</svg>"
    return b, f2

