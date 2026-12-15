"""Wave A second half, kept as the fallback for the six designs built here
before the split. If wave-b lands with its own versions, delete this module."""
from base import *
import math


def fantasy():
    b = head(palette())
    b += "<ellipse cx='256' cy='470' rx='190' ry='120' fill='url(#amber)' opacity='.12' filter='url(#b16)'/>"
    b += "</svg>"
    d = palette()
    f2 = head(d)
    # crown band across the brow
    band = ink_arc(202, 338, 214, 24, 24, wob=.1, steps=60)
    f2 += piece(band, 'iron', shadow=8, occ=.45, hi=.45, sw=7)
    f2 += f"<path d='{ink_arc(204, 336, 202, 3, 3, wob=.08, steps=50)}' fill='none' stroke='#c9a34a' stroke-width='3' opacity='.75'/>"
    for i in range(9):
        a = 210 + i * 15
        x, y = pol(a, 214)
        f2 += (f"<path d='M{f(x-4)} {f(y+4)} L{f(x)} {f(y-6)} L{f(x+4)} {f(y+4)}' fill='none' stroke='#d9b45c' "
               f"stroke-width='2' opacity='.8'/>")
    # pauldron on the left shoulder
    pl = ("M46 470 C44 420 62 378 100 356 C132 338 160 352 168 382 "
          "C142 396 122 420 110 452 C104 462 100 468 98 470 Z")
    f2 += shade(pl, op=.45, blur='b16', dy=12)
    f2 += piece(pl, 'iron', shadow=0, occ=0, hi=.42, sw=9)
    f2 += ("<path d='M100 356 C132 338 160 352 168 382' fill='none' stroke='#c9a34a' stroke-width='4' opacity='.8'/>")
    for i in range(4):
        y = 386 + i * 20
        f2 += f"<path d='M{f(60+i*6)} {y} C{f(100+i*4)} {f(y-12)} {f(132+i*3)} {f(y-6)} {f(160)} {f(y+4)}' fill='none' stroke='#0a0d10' stroke-width='2.6' opacity='.5'/>"
    f2 += "</svg>"
    return dict(back=b, front=f2)

def tech():
    b = head(palette())
    b += "</svg>"
    d = palette()
    f2 = head(d)
    # a machined collar seated on the rim: one continuous rail, then plates
    f2 += (f"<path d='{band(-90, 270, 214, 222)}' fill='#6e757c'/>")
    f2 += (f"<path d='{band(-90, 270, 219, 222)}' fill='#9aa1a7' opacity='.55'/>")
    for i in range(12):
        a0 = -90 + i * 30
        a1 = a0 + 27
        seg = band(a0, a1, 224, 250)
        f2 += piece(seg, 'steel', shadow=4, occ=.4, hi=.5, sw=6)
        f2 += (f"<path d='{ink_arc(a0+1.2, a1-1.2, 246, 2, 2, wob=0, steps=12)}' fill='none' "
               f"stroke='#e9eef2' stroke-width='1.8' opacity='.65'/>")
        f2 += (f"<path d='M{f(pol(a0, 226)[0])} {f(pol(a0, 226)[1])} L{f(pol(a0, 248)[0])} {f(pol(a0, 248)[1])}' "
               f"stroke='#3a4046' stroke-width='2.2' opacity='.8'/>")
    # engraved glyphs on four segments
    for a in (-62, 10, 82, 154):
        x, y = pol(a, 238)
        f2 += (f"<g transform='rotate({a+90} {f(x)} {f(y)})'>"
               f"<path d='M{f(x-6)} {f(y-7)} L{f(x+6)} {f(y-7)} M{f(x)} {f(y-7)} L{f(x)} {f(y+8)} "
               f"M{f(x-5)} {f(y+2)} L{f(x+5)} {f(y+2)}' stroke='#2b3138' stroke-width='2' fill='none' opacity='.85'/></g>")
    # one amber indicator
    x, y = pol(-118, 238)
    f2 += f"<circle cx='{f(x)}' cy='{f(y)}' r='6' fill='url(#amber)'/>"
    f2 += f"<circle cx='{f(x)}' cy='{f(y)}' r='10' fill='#ffb04a' opacity='.25' filter='url(#b3)'/>"
    f2 += "</svg>"
    return dict(back=b, front=f2)

def terrarium():
    b = head(palette())
    b += ("<path d='M120 60 A210 210 0 0 1 392 60' fill='none' stroke='#ffffff' stroke-width='6' opacity='.12' "
          "filter='url(#b6)'/>")
    b += "</svg>"
    d = palette()
    f2 = head(d)
    rim = ("M52 470 C52 430 76 402 120 392 C190 378 322 378 392 392 C436 402 460 430 460 470 Z")
    f2 += shade(rim, op=.45, blur='b16', dy=12)
    f2 += piece(rim, 'stone', shadow=0, occ=0, hi=.42, sw=10)
    # moss over the rim
    for (mx, my, mr, sd) in ((110, 396, 30, 1), (170, 386, 26, 2), (240, 382, 22, 3), (330, 386, 26, 4), (400, 398, 28, 5)):
        f2 += piece(blob(mx, my, mr, 20, .18, sd), 'moss', shadow=4, occ=.35, hi=.4, sw=6)
    # small plants growing out of the moss
    for (px, py, s) in ((140, 372, 1.15), (352, 374, 1.05), (246, 366, .85), (196, 378, .8)):
        for k in range(5):
            ang = -96 + k * 26
            f2 += (f"<g transform='rotate({ang} {px} {py})'><path d='{leafd(px, py, 42*s, 13*s)}' "
                   f"fill='url(#plant)'/></g>")
        f2 += f"<circle cx='{px}' cy='{py}' r='4' fill='#45602c' opacity='.6'/>"
    # one firefly
    f2 += "<circle cx='196' cy='300' r='5' fill='#fff6c4'/>"
    f2 += "<circle cx='196' cy='300' r='16' fill='#ffe98a' opacity='.3' filter='url(#b6)'/>"
    f2 += "</svg>"
    return dict(back=b, front=f2)

def samurai():
    b = head(palette())
    b += "</svg>"
    d = palette()
    f2 = head(d)
    # lacquered helmet bowl across the crown
    bowl = ink_arc(196, 344, 232, 30, 30, wob=.06, steps=60)
    f2 += piece(bowl, 'lacquer', shadow=9, occ=.45, hi=.45, sw=8)
    f2 += f"<path d='{ink_arc(198, 342, 218, 2.4, 2.4, wob=.05, steps=50)}' fill='none' stroke='#c9a34a' stroke-width='2.4' opacity='.8'/>"
    # crest arcing up over the crown
    crest = ("M256 210 C246 176 240 140 250 108 C258 84 268 74 282 72 "
             "C270 88 266 106 268 124 C270 148 268 176 262 206 Z")
    f2 += shade(crest, op=.4, blur='b10', dy=8)
    f2 += piece(crest, 'gold', shadow=0, occ=0, hi=.55, sw=6)
    f2 += ("<path d='M262 208 C252 174 248 140 256 112' fill='none' stroke='#6d5218' stroke-width='2.4' opacity='.45'/>")
    # shoulder plate on the right
    sode = ("M466 470 C462 424 444 388 410 370 C384 356 362 366 356 392 "
            "C380 404 396 426 406 452 C410 462 412 468 414 470 Z")
    f2 += shade(sode, op=.45, blur='b16', dy=12)
    f2 += piece(sode, 'lacquer', shadow=0, occ=0, hi=.42, sw=9)
    for i in range(4):
        f2 += (f"<path d='M{f(360+i*4)} {f(400+i*18)} C{f(390)} {f(392+i*18)} {f(420)} {f(404+i*18)} {f(444)} {f(430+i*16)}' "
               f"fill='none' stroke='#c9a34a' stroke-width='2' opacity='.6'/>")
    # silk cord knotted at the side
    kx, ky = 400, 372
    f2 += (f"<path d='M{kx} {ky} C{kx+18} {ky-10} {kx+30} {ky+6} {kx+20} {ky+18}' fill='none' "
           f"stroke='#d8c48a' stroke-width='6' stroke-linecap='round'/>")
    f2 += f"<circle cx='{kx}' cy='{ky}' r='9' fill='url(#gold)'/>"
    f2 += "</svg>"
    return dict(back=b, front=f2)

def winter():
    b = head(palette())
    b += "</svg>"
    d = palette()
    f2 = head(d)
    # frost creeping in from the rim
    for (fx, fy, s, rot) in ((60, 110, 1.0, -20), (452, 140, .85, 20), (96, 330, .7, -50), (430, 330, .75, 40)):
        for k in range(5):
            ang = rot + k * 26 - 52
            f2 += (f"<g transform='rotate({ang} {fx} {fy})'><path d='M{fx} {fy} L{fx+58*s} {fy}' stroke='url(#frost)' "
                   f"stroke-width='{3.4*s}' stroke-linecap='round' opacity='.9'/>"
                   f"<path d='M{fx+26*s} {fy} L{fx+38*s} {fy-13*s}' stroke='url(#frost)' stroke-width='{2.2*s}' stroke-linecap='round' opacity='.8'/>"
                   f"<path d='M{fx+26*s} {fy} L{fx+38*s} {fy+13*s}' stroke='url(#frost)' stroke-width='{2.2*s}' stroke-linecap='round' opacity='.8'/></g>")
    # snow sitting on a ledge
    ledge = "M60 470 C60 436 84 414 128 406 C196 394 316 394 384 406 C428 414 452 436 452 470 Z"
    f2 += shade(ledge, op=.4, blur='b16', dy=12)
    f2 += piece(ledge, 'stone', shadow=0, occ=0, hi=.4, sw=9)
    for (sx, sy, sr) in ((110, 404, 26), (170, 396, 22), (250, 392, 20), (330, 396, 23), (400, 406, 25)):
        d0 = blob(sx, sy - 8, sr, 18, .16, sx)
        f2 += f"<g filter='url(#b3)' opacity='.3'><path d='{d0}' fill='#7f93a3' transform='translate(1,6)'/></g>"
        f2 += f"<path d='{d0}' fill='url(#snow)'/>"
        f2 += f"<path d='{d0}' fill='none' stroke='#ffffff' stroke-width='2.4' opacity='.85' transform='translate(-1,-2)'/>"
    # scarf end lifting on the left
    end = ("M96 470 C88 440 92 410 106 388 C118 368 134 358 148 362 "
           "C136 380 128 404 126 430 C124 448 122 460 120 470 Z")
    f2 += piece(end, 'wool', shadow=6, occ=.4, hi=.4, sw=6)
    for i in range(5):
        f2 += (f"<path d='M{f(104+i*7)} {f(400+i*4)} C{f(112+i*7)} {f(424+i*3)} {f(110+i*7)} {f(444)} {f(108+i*7)} {f(466)}' "
               f"fill='none' stroke='#7d1d1a' stroke-width='2' opacity='.4'/>")
    f2 += "</svg>"
    return dict(back=b, front=f2)

def baroque():
    b = head(palette())
    b += "</svg>"
    d = palette()
    f2 = head(d)
    # velvet drape across the bottom, scalloped along the top
    drape = ("M36 470 C36 430 56 404 92 396 C120 390 132 404 156 400 C180 396 196 408 220 404 "
             "C244 400 256 412 280 408 C304 404 320 396 344 400 C368 404 380 390 408 396 "
             "C446 404 470 430 470 470 Z")
    f2 += shade(drape, op=.5, blur='b16', dy=14)
    f2 += piece(drape, 'velvet', shadow=0, occ=0, hi=.4, sw=10)
    for x in range(64, 460, 30):
        f2 += (f"<path d='M{x} 470 C{x-4} 442 {x-2} 416 {x+6} 400' fill='none' stroke='#2a0c14' "
               f"stroke-width='6' opacity='.4'/>")
        f2 += (f"<path d='M{x+9} 470 C{x+5} 442 {x+7} 416 {x+15} 400' fill='none' stroke='#b0576b' "
               f"stroke-width='2.4' opacity='.3'/>")
    # gilded corner pieces at the drape's top corners
    for side in (-1, 1):
        cx = 256 + side * 168
        cy = 396
        for k in range(3):
            r = 54 - k * 14
            f2 += (f"<g transform='translate({f(cx + side*k*8)} {f(cy + k*12)})'>"
                   f"<path d='M0 0 C{side*r*.8} {-r*.7} {side*r*1.3} {-r*.05} {side*r*.85} {r*.45} "
                   f"C{side*r*.45} {r*.8} {side*r*.08} {r*.5} 0 0 Z' fill='url(#gold)'/>"
                   f"<path d='M0 0 C{side*r*.8} {-r*.7} {side*r*1.3} {-r*.05} {side*r*.85} {r*.45}' fill='none' "
                   f"stroke='#fff3cf' stroke-width='2' opacity='.7'/></g>")
        f2 += f"<circle cx='{f(cx)}' cy='{f(cy-10)}' r='9' fill='url(#gold)'/>"
        f2 += f"<circle cx='{f(cx-3)}' cy='{f(cy-13)}' r='3' fill='#fff6d8' opacity='.9'/>"
    # warm rim light along the drape's top edge
    f2 += ("<g filter='url(#b3)' opacity='.5'><path d='M52 388 C120 376 392 376 460 388' fill='none' "
           "stroke='#f0c07a' stroke-width='4'/></g>")
    f2 += "</svg>"
    return dict(back=b, front=f2)


SCENES = {
    "fantasy": fantasy,
    "tech": tech,
    "terrarium": terrarium,
    "samurai": samurai,
    "winter": winter,
    "baroque": baroque,
}
