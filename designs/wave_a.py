"""Wave A designs: Gotham, Akatsuki, Girly, Lofi Girl, Halloween, Spider.

Each function returns {"back": svg, "front": svg} and optionally "mid",
a layer that carries its own motion. Every element is drawn inside the
512 canvas; the decoration lives in the margin band outside the avatar
disc (radius 225) and overlaps the rim where the object rests on it.
"""
from base import *
import assets4


def lofi():
    r = assets4.lofi()
    return {k: scale_about_center(r[k], 1.2) for k in r}


def gotham():
    b = head(palette())
    # searchlight sweeping the margin behind the head
    b += ("<path d='M40 500 L150 470 L300 40 L120 30 Z' fill='#6f7a86' opacity='.30' filter='url(#b16)'/>")
    b += ("<path d='M70 492 L160 468 L286 56 L150 44 Z' fill='#e8eef4' opacity='.22' filter='url(#b10)'/>")
    b += "</svg>"

    d = palette()
    f2 = head(d)
    # parapet lip with a moulded edge
    lip = "M44 392 L468 392 L468 404 L456 410 L456 418 L44 418 L44 410 L32 404 L32 392 Z"
    f2 += piece(lip, 'stone', shadow=10, occ=.5, hi=.6, sw=7)
    f2 += "<path d='M44 396 L468 396' stroke='#ffffff' stroke-width='2' opacity='.35'/>"
    f2 += "<path d='M44 414 L468 414' stroke='#2f2c28' stroke-width='2.4' opacity='.45'/>"
    # cornice block with a shadow under it
    cor = "M28 418 L484 418 L484 470 Q256 486 28 470 Z"
    f2 += shade(cor, op=.45, blur='b16', dy=14)
    f2 += piece(cor, 'stone', shadow=0, occ=0, hi=.5, sw=9)
    # joints in the stone
    for x in (110, 200, 310, 400):
        f2 += f"<path d='M{x} 419 L{x} 468' stroke='#2f2c28' stroke-width='2.4' opacity='.5'/>"
        f2 += f"<path d='M{x+2} 419 L{x+2} 468' stroke='#c9c2b4' stroke-width='1.4' opacity='.25'/>"
    # gargoyle in the bottom left corner, sitting on the cornice
    gx, gy = 104, 394
    g = (f"M{gx-46} {gy} C{gx-52} {gy-40} {gx-26} {gy-64} {gx-4} {gy-62} "
         f"C{gx+20} {gy-60} {gx+34} {gy-38} {gx+32} {gy-12} L{gx+42} {gy} Z")
    f2 += piece(g, 'stone', shadow=6, occ=.5, hi=.45, sw=5)
    f2 += f"<path d='M{f(gx-18)} {f(gy-42)} L{f(gx-10)} {f(gy-34)}' stroke='#2f2c28' stroke-width='2.4' opacity='.6'/>"
    f2 += f"<path d='M{f(gx-2)} {f(gy-45)} L{f(gx+3)} {f(gy-36)}' stroke='#2f2c28' stroke-width='2.4' opacity='.6'/>"
    f2 += f"<path d='M{f(gx-26)} {f(gy-8)} C{f(gx-40)} {f(gy-22)} {f(gx-44)} {f(gy-40)} {f(gx-36)} {f(gy-46)}' fill='none' stroke='#3b3833' stroke-width='4' opacity='.7'/>"
    # wet sheen on the parapet
    f2 += "<path d='M60 400 L452 400' stroke='#e9e4d8' stroke-width='3' opacity='.35' filter='url(#b3)'/>"
    f2 += "</svg>"
    return dict(back=b, front=f2)

def akatsuki():
    b = head(palette())
    b += "</svg>"
    d = palette()
    f2 = head(d)
    # the cloak: shoulders and a high collar wrapping the neck
    cloak = ("M26 470 C30 418 52 372 96 344 C126 326 148 322 164 320 "
             "L184 312 C188 306 196 306 200 312 L206 350 C238 360 274 360 306 350 "
             "L312 312 C316 306 324 306 328 312 L348 320 C364 322 386 326 416 344 "
             "C460 372 482 418 486 470 Z")
    f2 += shade(cloak, op=.45, blur='b16', dy=14)
    f2 += piece(cloak, 'clothR', shadow=0, occ=0, hi=.4, sw=10)
    # white trim along the neckline
    f2 += ("<path d='M184 312 C188 306 196 306 200 312 L206 350 C238 360 274 360 306 350 "
           "L312 312 C316 306 324 306 328 312' fill='none' stroke='#eef1f4' stroke-width='13' "
           "stroke-linejoin='round' stroke-linecap='round'/>")
    f2 += ("<path d='M184 308 C188 302 196 302 200 308 L206 346 C238 356 274 356 306 346 "
           "L312 308 C316 302 324 302 328 308' fill='none' stroke='#ffffff' stroke-width='3.4' "
           "opacity='.55' stroke-linejoin='round'/>")
    # folds where the cloth gathers
    for (x0, y0, x1, y1, x2, y2) in ((70, 452, 96, 402, 120, 372), (92, 466, 116, 420, 140, 392),
                                     (442, 452, 416, 402, 392, 372), (420, 466, 396, 420, 372, 392)):
        f2 += f"<path d='M{x0} {y0} C{x1} {y1} {x1} {y1} {x2} {y2}' fill='none' stroke='#4d1210' stroke-width='3' opacity='.45'/>"
        f2 += f"<path d='M{x0+5} {y0} C{x1+5} {y1} {x1+5} {y1} {x2+5} {y2}' fill='none' stroke='#e0705f' stroke-width='1.6' opacity='.3'/>"
    # red cloud pattern on the cloth
    for (cx, cy, s) in ((92, 420, 1.0), (150, 396, .8), (420, 420, 1.0), (362, 396, .8), (256, 462, 1.1)):
        cl = (f"M{f(cx-16*s)} {f(cy)} C{f(cx-16*s)} {f(cy-11*s)} {f(cx-4*s)} {f(cy-12*s)} {f(cx-2*s)} {f(cy-4*s)} "
              f"C{f(cx+6*s)} {f(cy-10*s)} {f(cx+16*s)} {f(cy-2*s)} {f(cx+12*s)} {f(cy+6*s)} "
              f"C{f(cx+4*s)} {f(cy+11*s)} {f(cx-10*s)} {f(cy+10*s)} {f(cx-16*s)} {f(cy)} Z")
        f2 += f"<path d='{cl}' fill='#e2a49b' opacity='.55'/>"
        f2 += f"<path d='{cl}' fill='none' stroke='#5e1613' stroke-width='1.6' opacity='.45'/>"
    f2 += "</svg>"
    return dict(back=b, front=f2)

def girly():
    b = head(palette())
    b += "</svg>"
    d = palette()
    f2 = head(d)
    # pearls resting on the shoulders, bottom arc
    n = 17
    for i in range(n):
        t = i / (n - 1)
        a = 40 + t * 100
        rr = 216 + 5 * math.sin(math.pi * t)
        x, y = pol(a, rr)
        s = 14.5 + 6.0 * math.sin(math.pi * t) ** .8
        f2 += (f"<g filter='url(#b6)' opacity='.42'><circle cx='{f(x+1)}' cy='{f(y+7)}' r='{f(s)}' fill='#000'/></g>")
        f2 += f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(s)}' fill='url(#pearl)'/>"
        f2 += (f"<path d='M{f(x-s*.6)} {f(y-s*.35)} A{f(s)} {f(s)} 0 0 1 {f(x+s*.1)} {f(y-s*.9)}' fill='none' "
               f"stroke='#ffffff' stroke-width='{f(s*.28)}' opacity='.8'/>")
        f2 += f"<circle cx='{f(x-s*.3)}' cy='{f(y-s*.36)}' r='{f(s*.12)}' fill='#ffffff' opacity='.9'/>"
    # silk bow at the crown
    bx, by = 256, 74
    f2 += (f"<g filter='url(#b6)' opacity='.4'><ellipse cx='{bx+2}' cy='{by+10}' rx='66' ry='30' fill='#000'/></g>")
    lw = f"M{bx-8} {by} C{bx-42} {by-32} {bx-78} {by-8} {bx-56} {by+18} C{bx-38} {by+34} {bx-16} {by+14} {bx-8} {by} Z"
    rw = f"M{bx+8} {by} C{bx+42} {by-32} {bx+78} {by-8} {bx+56} {by+18} C{bx+38} {by+34} {bx+16} {by+14} {bx+8} {by} Z"
    f2 += piece(lw, 'silk', shadow=6, occ=.45, hi=.6, sw=7)
    f2 += piece(rw, 'silk', shadow=6, occ=.45, hi=.6, sw=7)
    f2 += (f"<path d='M{bx-16} {by+6} C{bx-24} {by+38} {bx-32} {by+56} {bx-36} {by+70}' fill='none' "
           f"stroke='#d99a95' stroke-width='11' stroke-linecap='round'/>")
    f2 += (f"<path d='M{bx+14} {by+8} C{bx+22} {by+36} {bx+30} {by+50} {bx+34} {by+62}' fill='none' "
           f"stroke='#d99a95' stroke-width='10' stroke-linecap='round'/>")
    f2 += f"<ellipse cx='{bx}' cy='{by+2}' rx='17' ry='14' fill='url(#silk)'/>"
    f2 += f"<path d='M{bx-12} {by-4} C{bx-5} {by-11} {bx+5} {by-11} {bx+12} {by-4}' fill='none' stroke='#fff6f2' stroke-width='3' opacity='.85'/>"
    # loose strands catching light
    for (x0, y0, x1, y1, x2, y2) in ((188, 96, 176, 130, 182, 168), (324, 92, 338, 128, 332, 170)):
        f2 += f"<path d='M{x0} {y0} C{x1} {y1} {x1} {y1} {x2} {y2}' fill='none' stroke='#2a3038' stroke-width='2.6' opacity='.55'/>"
        f2 += f"<path d='M{x0-2} {y0} C{x1-2} {y1} {x1-2} {y1} {x2-2} {y2}' fill='none' stroke='#9fb0c0' stroke-width='1.2' opacity='.5'/>"
    f2 += "</svg>"
    return dict(back=b, front=f2)

def halloween():
    b = head(palette())
    b += "<ellipse cx='256' cy='430' rx='210' ry='150' fill='url(#amber)' opacity='.18' filter='url(#b16)'/>"
    b += "</svg>"
    d = palette()
    f2 = head(d)
    # pumpkin body sitting at the bottom edge
    body = ("M138 470 C124 430 132 392 168 378 C200 366 312 366 344 378 "
            "C380 392 388 430 374 470 Z")
    f2 += shade(body, op=.5, blur='b16', dy=12)
    f2 += piece(body, 'pumpkin', shadow=0, occ=0, hi=.4, sw=10)
    for x in (200, 256, 312):
        f2 += (f"<path d='M{x} 372 C{x-12} 402 {x-12} 440 {x-4} 470' fill='none' stroke='#7a3610' "
               f"stroke-width='4' opacity='.35'/>")
        f2 += (f"<path d='M{x+6} 372 C{x-6} 402 {x-6} 440 {x+2} 470' fill='none' stroke='#ffb060' "
               f"stroke-width='2.4' opacity='.3'/>")
    # carved face, lit from inside
    f2 += "<path d='M206 402 L232 396 L222 418 Z' fill='#3a1a06'/>"
    f2 += "<path d='M306 402 L280 396 L290 418 Z' fill='#3a1a06'/>"
    f2 += ("<path d='M214 430 L228 422 L242 434 L256 422 L270 434 L284 422 L298 430 L290 448 "
           "L262 442 L250 452 L238 442 L212 448 Z' fill='#3a1a06'/>")
    f2 += ("<path d='M214 430 L228 422 L242 434 L256 422 L270 434 L284 422 L298 430 L290 448 "
           "L262 442 L250 452 L238 442 L212 448 Z' fill='#ffc45e' opacity='.35' filter='url(#b3)'/>")
    # stalk
    f2 += piece("M246 366 C246 352 250 344 258 338 C266 344 268 352 266 366 Z", 'moss', shadow=4, occ=.3, hi=.4, sw=4)
    # two bats
    for (bx, by, s) in ((120, 120, 1.0), (392, 96, .8)):
        f2 += (f"<path d='M{f(bx-26*s)} {f(by)} C{f(bx-16*s)} {f(by-14*s)} {f(bx-6*s)} {f(by-6*s)} {f(bx)} {f(by)} "
               f"C{f(bx+6*s)} {f(by-6*s)} {f(bx+16*s)} {f(by-14*s)} {f(bx+26*s)} {f(by)} "
               f"C{f(bx+14*s)} {f(by-2*s)} {f(bx+6*s)} {f(by+6*s)} {f(bx)} {f(by+10*s)} "
               f"C{f(bx-6*s)} {f(by+6*s)} {f(bx-14*s)} {f(by-2*s)} {f(bx-26*s)} {f(by)} Z' fill='#15100c' opacity='.85'/>")
    # dry leaves
    for (lx, ly, s, rot) in ((92, 456, 26, -18), (424, 448, 22, 24), (150, 480, 18, 8)):
        f2 += (f"<g transform='rotate({rot} {lx} {ly})'><path d='{leafd(lx, ly, s, s*.45)}' "
               f"fill='url(#leaf)' opacity='.9'/></g>")
    f2 += "</svg>"
    return dict(back=b, front=f2)

def spider():
    b = head(palette())
    hub = (74, 60)
    spokes = [-4, 22, 48, 74, 100]
    rs = [96, 150, 204, 250]
    pts = {(a, r): (hub[0] + r * math.cos(math.radians(a)), hub[1] + r * math.sin(math.radians(a)))
           for a in spokes for r in rs}
    for i in range(len(spokes) - 1):
        for j, r in enumerate(rs):
            p, q = pts[(spokes[i], r)], pts[(spokes[i + 1], r)]
            mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
            cx, cy = mx + (hub[0] - mx) * .14, my + (hub[1] - my) * .14
            b += (f"<path d='M{f(p[0])} {f(p[1])} Q{f(cx)} {f(cy)} {f(q[0])} {f(q[1])}' fill='none' "
                  f"stroke='#8b8272' stroke-width='{1.3 + .22*j:.2f}' opacity='{.62 - .06*j:.2f}'/>")
    for a in spokes:
        p, q = pts[(a, rs[0])], pts[(a, rs[-1])]
        b += f"<path d='M{f(p[0])} {f(p[1])} L{f(q[0])} {f(q[1])}' fill='none' stroke='#8b8272' stroke-width='1.7' opacity='.6'/>"
    for (x, y) in (pts[(22, 150)], pts[(48, 204)], pts[(22, 250)], pts[(74, 150)]):
        b += f"<circle cx='{f(x)}' cy='{f(y)}' r='2.6' fill='#ffffff' opacity='.8'/>"
    b += "</svg>"
    d = palette()
    f2 = head(d)
    f2 += "<defs><clipPath id='browclip'><rect x='0' y='0' width='512' height='206'/></clipPath></defs>"
    # the web where it drapes over the hair, clipped so it never crosses the face
    hub = (74, 60)
    spokes2 = [-6, 20, 46, 72]
    rings2 = [104, 150, 196, 242]
    def sp(a, r):
        return (hub[0] + r * math.cos(math.radians(a)), hub[1] + r * math.sin(math.radians(a)))
    web = "<g clip-path='url(#browclip)'>"
    for a in spokes2:
        p0, p1 = sp(a, rings2[0]), sp(a, rings2[-1])
        web += (f"<path d='M{f(p0[0])} {f(p0[1])} L{f(p1[0])} {f(p1[1])}' fill='none' "
                f"stroke='#efe9da' stroke-width='1.5' opacity='.55'/>")
    for i in range(len(spokes2) - 1):
        for j, r in enumerate(rings2):
            p, q = sp(spokes2[i], r), sp(spokes2[i + 1], r)
            mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
            cx, cy = mx + (hub[0] - mx) * .16, my + (hub[1] - my) * .16
            web += (f"<path d='M{f(p[0])} {f(p[1])} Q{f(cx)} {f(cy)} {f(q[0])} {f(q[1])}' fill='none' "
                    f"stroke='#efe9da' stroke-width='{1.1 + .18*j:.2f}' opacity='{.46 - .05*j:.2f}'/>")
    for r in (150, 196):
        for a in spokes2[1:3]:
            x, y = sp(a, r)
            web += f"<circle cx='{f(x)}' cy='{f(y)}' r='2.2' fill='#ffffff' opacity='.75'/>"
    web += "</g>"
    f2 += web
    sx, sy = 404, 150
    f2 += f"<path d='M{sx} 24 C{sx-4} 70 {sx+4} 110 {sx} 138' fill='none' stroke='#efe9da' stroke-width='1.6' opacity='.75'/>"
    for (ax, ay, bx2, by2, cx2, cy2) in ((-8, -4, -20, -14, -28, -2), (-9, 2, -24, 0, -32, 10),
                                          (-8, 8, -20, 14, -26, 26), (-5, 12, -12, 22, -11, 32)):
        f2 += (f"<path d='M{f(sx+ax)} {f(sy+ay)} L{f(sx+bx2)} {f(sy+by2)} L{f(sx+cx2)} {f(sy+cy2)}' fill='none' "
               f"stroke='#191715' stroke-width='2.2' stroke-linecap='round'/>")
        f2 += (f"<path d='M{f(sx-ax)} {f(sy+ay)} L{f(sx-bx2)} {f(sy+by2)} L{f(sx-cx2)} {f(sy+cy2)}' fill='none' "
               f"stroke='#191715' stroke-width='2.2' stroke-linecap='round'/>")
    f2 += f"<g filter='url(#b3)' opacity='.45'><ellipse cx='{sx+3}' cy='{sy+9}' rx='14' ry='11' fill='#000'/></g>"
    f2 += f"<ellipse cx='{sx}' cy='{sy+3}' rx='12' ry='10.5' fill='url(#lacquer)'/>"
    f2 += f"<circle cx='{sx}' cy='{sy-8}' r='6.4' fill='url(#lacquer)'/>"
    f2 += f"<path d='M{sx-10} {sy-3} A11 11 0 0 1 {sx+2} {sy-11}' fill='none' stroke='#efe7d6' stroke-width='1.6' opacity='.6'/>"
    f2 += "</svg>"
    return dict(back=b, front=f2)


SCENES = {
    "gotham": gotham,
    "akatsuki": akatsuki,
    "girly": girly,
    "lofi": lofi,
    "halloween": halloween,
    "spider": spider,
}
