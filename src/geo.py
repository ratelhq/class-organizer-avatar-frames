import math

C = 256.0
R_DISC = 225.0     # avatar disc radius on a 512 canvas (88%)
MARGIN = 43.0       # band between the disc edge and the canvas edge
CANVAS = 512.0

C = 256.0

def pol(a, r, cx=C, cy=C):
    t = math.radians(a)
    return (cx + r * math.cos(t), cy + r * math.sin(t))

def f(x):
    s = f"{x:.2f}".rstrip('0').rstrip('.')
    return '0' if s in ('', '-0') else s

def P(a, r):
    x, y = pol(a, r)
    return f"{f(x)} {f(y)}"

def band(a0, a1, r_in, r_out):
    """Annular sector, a1 > a0, clockwise in screen coords."""
    large = 1 if (a1 - a0) > 180 else 0
    return ("M" + P(a0, r_out) + f" A{f(r_out)} {f(r_out)} 0 {large} 1 " + P(a1, r_out) +
            " L" + P(a1, r_in) + f" A{f(r_in)} {f(r_in)} 0 {large} 0 " + P(a0, r_in) + " Z")

def ink_arc(a0, a1, r_mid, w0, w1, wob=0.0, steps=64):
    """Tapered brush stroke: outer edge out, inner edge back."""
    pts_o, pts_i = [], []
    for i in range(steps + 1):
        t = i / steps
        a = a0 + (a1 - a0) * t
        w = w0 + (w1 - w0) * t
        w *= 0.55 + 0.45 * math.sin(math.pi * min(1.0, t * 1.12))
        w += wob * math.sin(t * 11.0) + wob * 0.6 * math.sin(t * 23.0 + 1.7)
        pts_o.append(pol(a, r_mid + w / 2))
        pts_i.append(pol(a, r_mid - w / 2))
    d = "M" + f"{f(pts_o[0][0])} {f(pts_o[0][1])}"
    for p in pts_o[1:]:
        d += f" L{f(p[0])} {f(p[1])}"
    for p in reversed(pts_i):
        d += f" L{f(p[0])} {f(p[1])}"
    return d + " Z"

def ragged(a0, a1, r_mid, half, seed=1.0, steps=54, amp=7.0):
    """Torn paper band: wobbly outer and inner edges."""
    import random
    rnd = random.Random(seed)
    outer, inner = [], []
    for i in range(steps + 1):
        t = i / steps
        a = a0 + (a1 - a0) * t
        j = (rnd.random() - 0.5) * 2 * amp
        k = (rnd.random() - 0.5) * 2 * amp
        outer.append(pol(a, r_mid + half + j))
        inner.append(pol(a, r_mid - half + k))
    d = "M" + f"{f(outer[0][0])} {f(outer[0][1])}"
    for p in outer[1:]:
        d += f" L{f(p[0])} {f(p[1])}"
    for p in reversed(inner):
        d += f" L{f(p[0])} {f(p[1])}"
    return d + " Z"
