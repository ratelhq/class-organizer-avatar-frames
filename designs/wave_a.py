"""Wave A: Gotham, Akatsuki, Girly, Lofi Girl, Halloween, Spider.

Face geometry the whole wave respects, in canvas units:
  crown 64, brow 197, eyes 213-240, mouth 303, chin 327,
  neck 327-362, shoulder line 365, chest 370-470, disc bottom 481.
Nothing crosses y 300-330 in the middle third of the canvas: the mouth and
chin stay clear. Objects sit at the shoulder line and below, or above the brow.
"""
from base import *
import assets4
import math


def lofi():
    r = assets4.lofi()
    return {k: scale_about_center(r[k], 1.2) for k in r}


# --------------------------------------------------------------------- gotham
def gotham():
    b = head(palette())
    # a searchlight sweeping the margin behind the frame, never the face
    b += ("<path d='M34 492 L150 462 L300 44 L118 34 Z' fill='#8b97a4' opacity='.26' filter='url(#b16)'/>")
    b += ("<path d='M66 486 L160 460 L288 58 L146 46 Z' fill='#eef3f8' opacity='.20' filter='url(#b10)'/>")
    b += "</svg>"

    d = palette()
    f2 = head(d)
    # parapet: the whole slab sits below the shoulder line
    slab = "M22 470 C22 434 34 414 62 408 L450 408 C478 414 490 434 490 470 Z"
    f2 += "<g filter='url(#b3)' opacity='.4'><path d='M22 470 C22 434 34 414 62 408 L450 408 C478 414 490 434 490 470 Z' fill='#000' transform='translate(0,3)'/></g>"
    f2 += piece(slab, 'stone', shadow=0, occ=0, hi=.45, sw=10)
    # moulded lip along the top edge, one continuous run of stone
    lip = "M40 404 L472 404 L472 416 L462 422 L462 428 L50 428 L50 422 L40 416 Z"
    f2 += piece(lip, 'stone', shadow=0, occ=0, hi=.6, sw=7)
    f2 += "<path d='M44 408 L468 408' stroke='#cfc9bc' stroke-width='2.4' opacity='.45'/>"
    f2 += "<path d='M48 426 L464 426' stroke='#26241f' stroke-width='3' opacity='.5'/>"
    # stone courses and joints
    for x in (108, 196, 316, 404):
        f2 += f"<path d='M{x} 412 L{x} 468' stroke='#26241f' stroke-width='2.6' opacity='.45'/>"
        f2 += f"<path d='M{x+3} 412 L{x+3} 468' stroke='#d6d0c2' stroke-width='1.4' opacity='.22'/>"
    f2 += "<path d='M26 448 L486 448' stroke='#26241f' stroke-width='2' opacity='.28'/>"
    f2 += "<path d='M26 450 L486 450' stroke='#d6d0c2' stroke-width='1.2' opacity='.18'/>"
    # wet sheen where the parapet catches the light
    f2 += "<path d='M60 414 L440 414' stroke='#f4f1e8' stroke-width='3' opacity='.30' filter='url(#b3)'/>"
    # the gargoyle, carved in relief on the parapet at the left corner
    gx, gy = 104, 406
    body = (f"M{gx-40} {gy} C{gx-44} {gy-34} {gx-30} {gy-56} {gx-6} {gy-58} "
            f"C{gx+14} {gy-59} {gx+28} {gy-44} {gx+30} {gy-24} L{gx+34} {gy} Z")
    f2 += shade(body, op=.5, blur='b6', dy=5)
    f2 += piece(body, 'stone', shadow=0, occ=0, hi=.5, sw=6)
    # wings folded against the back
    f2 += (f"<path d='M{gx+6} {gy-50} C{gx+24} {gy-52} {gx+34} {gy-38} {gx+32} {gy-16} "
           f"C{gx+24} {gy-28} {gx+14} {gy-38} {gx+6} {gy-50} Z' fill='#4b473f' opacity='.55'/>")
    f2 += (f"<path d='M{gx+8} {gy-48} C{gx+22} {gy-48} {gx+30} {gy-36} {gx+29} {gy-20}' fill='none' "
           f"stroke='#8f8a7d' stroke-width='1.6' opacity='.5'/>")
    # head, brow, snout, eyes
    f2 += f"<path d='M{gx-22} {gy-54} C{gx-26} {gy-70} {gx-8} {gy-78} {gx+2} {gy-72} C{gx+12} {gy-66} {gx+10} {gy-54} {gx+4} {gy-50} Z' fill='url(#stone)'/>"
    f2 += f"<path d='M{gx-22} {gy-58} C{gx-30} {gy-62} {gx-34} {gy-54} {gx-26} {gy-50}' fill='none' stroke='#4b473f' stroke-width='3' stroke-linecap='round'/>"
    f2 += f"<path d='M{gx-14} {gy-62} L{gx-6} {gy-60} M{gx-1} {gy-61} L{gx+6} {gy-62}' stroke='#2a2822' stroke-width='2.2' stroke-linecap='round' opacity='.8'/>"
    f2 += f"<path d='M{gx-16} {gy-56} C{gx-10} {gy-52} {gx-2} {gy-52} {gx+2} {gy-56}' fill='none' stroke='#2a2822' stroke-width='1.8' opacity='.55'/>"
    # grain over the whole parapet
    f2 += (f"<g clip-path='url(#slabclip)'><rect x='20' y='400' width='472' height='72' "
           f"fill='#000' opacity='.001'/></g>")
    f2 += "<defs><clipPath id='slabclip'><path d='" + slab + "'/></clipPath></defs>"
    f2 += (f"<g clip-path='url(#slabclip)' filter='url(#gGrain)' opacity='.5'>"
           f"<rect x='20' y='400' width='472' height='72' fill='#7d786e'/></g>")
    f2 += "</svg>"
    return dict(back=b, front=f2)


# ------------------------------------------------------------------- akatsuki
def akatsuki():
    b = head(palette())
    b += "</svg>"
    d = palette()
    f2 = head(d)
    # the cloak: neckline on the collarbone, well under the chin
    cloak = ("M18 476 C20 440 40 412 84 396 C118 384 150 380 178 378 "
             "L196 372 C202 366 212 366 218 372 L222 380 C240 386 272 386 290 380 "
             "L294 372 C300 366 310 366 316 372 L334 378 C362 380 394 384 428 396 "
             "C472 412 492 440 494 476 Z")
    f2 += shade(cloak, op=.32, blur='b6', dy=5)
    f2 += piece(cloak, 'clothR', shadow=0, occ=0, hi=.42, sw=11)
    # weave: fine ribs across the whole cloth, clipped to it
    f2 += "<defs><clipPath id='akclip'><path d='" + cloak + "'/></clipPath></defs>"
    f2 += ("<g clip-path='url(#akclip)' opacity='.16'>"
           + "".join(f"<path d='M{x} 360 L{x-10} 480' stroke='#5e1613' stroke-width='1.6'/>"
                     for x in range(24, 500, 7))
           + "".join(f"<path d='M{x+2} 360 L{x-8} 480' stroke='#e88d7f' stroke-width='1'/>"
                     for x in range(24, 500, 14))
           + "</g>")
    # the collar: a standing band, white trim on its edge
    collar = ("M166 396 C158 352 170 322 194 312 L228 330 C208 344 200 366 202 392 Z")
    collar2 = ("M346 396 C354 352 342 322 318 312 L284 330 C304 344 312 366 310 392 Z")
    f2 += piece(collar, 'clothR', shadow=0, occ=0, hi=.5, sw=6)
    f2 += piece(collar2, 'clothR', shadow=0, occ=0, hi=.5, sw=6)
    # white trim up the standing collar, its own light and shadow
    f2 += "<path d='M166 396 C158 352 170 322 194 312' fill='none' stroke='#eef1f4' stroke-width='10' stroke-linecap='round'/>"
    f2 += "<path d='M346 396 C354 352 342 322 318 312' fill='none' stroke='#eef1f4' stroke-width='10' stroke-linecap='round'/>"
    f2 += "<path d='M163 394 C156 352 168 324 192 314' fill='none' stroke='#ffffff' stroke-width='2.6' opacity='.75' stroke-linecap='round'/>"
    f2 += "<path d='M349 394 C356 352 344 324 320 314' fill='none' stroke='#ffffff' stroke-width='2.6' opacity='.75' stroke-linecap='round'/>"
    f2 += "<path d='M206 392 C200 366 208 344 226 332' fill='none' stroke='#8d2a24' stroke-width='2.4' opacity='.55'/>"
    f2 += "<path d='M306 392 C312 366 304 344 286 332' fill='none' stroke='#8d2a24' stroke-width='2.4' opacity='.55'/>"
    # folds gathering at the shoulders
    for (x0, y0, x1, y1, x2, y2) in ((62, 470, 88, 430, 116, 406), (88, 474, 112, 438, 140, 414),
                                     (450, 470, 424, 430, 396, 406), (424, 474, 400, 438, 372, 414)):
        f2 += f"<path d='M{x0} {y0} C{x1} {y1} {x1} {y1} {x2} {y2}' fill='none' stroke='#4d1210' stroke-width='4' opacity='.5'/>"
        f2 += f"<path d='M{x0+6} {y0} C{x1+6} {y1} {x1+6} {y1} {x2+6} {y2}' fill='none' stroke='#ef8b7a' stroke-width='1.8' opacity='.35'/>"
    # cloud pattern: raised on the cloth, its own light and shadow
    for (cx, cy, s) in ((92, 440, 1.05), (156, 412, .82), (420, 440, 1.05), (356, 412, .82), (256, 452, 1.0)):
        cl = (f"M{f(cx-17*s)} {f(cy)} C{f(cx-17*s)} {f(cy-12*s)} {f(cx-4*s)} {f(cy-13*s)} {f(cx-2*s)} {f(cy-4*s)} "
              f"C{f(cx+7*s)} {f(cy-11*s)} {f(cx+17*s)} {f(cy-2*s)} {f(cx+13*s)} {f(cy+7*s)} "
              f"C{f(cx+4*s)} {f(cy+12*s)} {f(cx-11*s)} {f(cy+11*s)} {f(cx-17*s)} {f(cy)} Z")
        f2 += f"<g clip-path='url(#akclip)'><path d='{cl}' fill='#3f0d0c' opacity='.45' transform='translate(1.5,2.5)'/></g>"
        f2 += f"<path d='{cl}' fill='#f0ddd8' opacity='.85'/>"
        f2 += f"<path d='{cl}' fill='none' stroke='#7d1f1a' stroke-width='1.6' opacity='.55'/>"
        f2 += (f"<path d='M{f(cx-12*s)} {f(cy-5*s)} C{f(cx-8*s)} {f(cy-10*s)} {f(cx-1*s)} {f(cy-10*s)} "
               f"{f(cx+2*s)} {f(cy-5*s)}' fill='none' stroke='#ffffff' stroke-width='1.5' opacity='.35'/>")
    f2 += "</svg>"
    return dict(back=b, front=f2)


# ---------------------------------------------------------------------- girly
def girly():
    b = head(palette())
    b += "</svg>"
    d = palette()
    f2 = head(d)
    # pearls following the collarbone, inside the disc
    n = 15
    for i in range(n):
        t = i / (n - 1)
        a = 52 + t * 76
        rr = 124
        x, y = pol(a, rr)
        s = 12.0 + 4.5 * math.sin(math.pi * t) ** .7
        f2 += (f"<g filter='url(#b3)' opacity='.40'><circle cx='{f(x+1.5)}' cy='{f(y+4)}' r='{f(s*.94)}' fill='#2a1d14'/></g>")
        f2 += f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(s)}' fill='url(#pearl)'/>"
        f2 += (f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(s*.92)}' fill='none' stroke='#8c745c' "
               f"stroke-width='1.1' opacity='.35'/>")
        f2 += (f"<path d='M{f(x-s*.62)} {f(y-s*.34)} A{f(s*.95)} {f(s*.95)} 0 0 1 {f(x+s*.06)} {f(y-s*.92)}' "
               f"fill='none' stroke='#ffffff' stroke-width='{f(s*.30)}' opacity='.85' stroke-linecap='round'/>")
        f2 += f"<circle cx='{f(x-s*.32)}' cy='{f(y-s*.40)}' r='{f(s*.13)}' fill='#ffffff' opacity='.95'/>"
        f2 += f"<circle cx='{f(x+s*.30)}' cy='{f(y+s*.42)}' r='{f(s*.34)}' fill='#7a6146' opacity='.18'/>"
    # the thread between the pearls
    f2 += ("<path d='M" + " ".join(f"L{f(pol(52 + (i/(n-1))*76, 124)[0])} {f(pol(52 + (i/(n-1))*76, 124)[1])}"
           for i in range(n)) + "' fill='none' stroke='#c9b08e' stroke-width='1.6' opacity='.55'/>")
    # silk bow at the crown, above the brow
    bx, by = 256, 74
    f2 += (f"<g filter='url(#b3)' opacity='.35'><ellipse cx='{bx+2}' cy='{by+12}' rx='60' ry='24' fill='#000'/></g>")
    lw = f"M{bx-8} {by} C{bx-42} {by-32} {bx-78} {by-8} {bx-56} {by+18} C{bx-38} {by+34} {bx-16} {by+14} {bx-8} {by} Z"
    rw = f"M{bx+8} {by} C{bx+42} {by-32} {bx+78} {by-8} {bx+56} {by+18} C{bx+38} {by+34} {bx+16} {by+14} {bx+8} {by} Z"
    f2 += piece(lw, 'silk', shadow=0, occ=0, hi=.65, sw=7)
    f2 += piece(rw, 'silk', shadow=0, occ=0, hi=.65, sw=7)
    # the fold where each loop turns back on itself
    f2 += f"<path d='M{bx-14} {by-2} C{bx-30} {by-6} {bx-44} {by+2} {bx-50} {by+10}' fill='none' stroke='#9d5257' stroke-width='3' opacity='.45'/>"
    f2 += f"<path d='M{bx+14} {by-2} C{bx+30} {by-6} {bx+44} {by+2} {bx+50} {by+10}' fill='none' stroke='#9d5257' stroke-width='3' opacity='.45'/>"
    f2 += (f"<path d='M{bx-16} {by+6} C{bx-24} {by+38} {bx-32} {by+56} {bx-36} {by+70}' fill='none' "
           f"stroke='#d99a95' stroke-width='11' stroke-linecap='round'/>")
    f2 += (f"<path d='M{bx+14} {by+8} C{bx+22} {by+36} {bx+30} {by+50} {bx+34} {by+62}' fill='none' "
           f"stroke='#d99a95' stroke-width='10' stroke-linecap='round'/>")
    f2 += f"<ellipse cx='{bx}' cy='{by+2}' rx='17' ry='14' fill='url(#silk)'/>"
    f2 += f"<path d='M{bx-12} {by-4} C{bx-5} {by-11} {bx+5} {by-11} {bx+12} {by-4}' fill='none' stroke='#fff6f2' stroke-width='3' opacity='.85'/>"
    f2 += f"<path d='M{bx-10} {by+9} C{bx-4} {by+13} {bx+4} {by+13} {bx+10} {by+9}' fill='none' stroke='#8a444c' stroke-width='2.6' opacity='.4'/>"
    # loose strands at the sides of the hair
    for (x0, y0, x1, y1, x2, y2) in ((186, 104, 174, 138, 180, 176), (326, 100, 340, 134, 334, 174)):
        f2 += f"<path d='M{x0} {y0} C{x1} {y1} {x1} {y1} {x2} {y2}' fill='none' stroke='#2a3038' stroke-width='2.6' opacity='.55'/>"
        f2 += f"<path d='M{x0-2} {y0} C{x1-2} {y1} {x1-2} {y1} {x2-2} {y2}' fill='none' stroke='#9fb0c0' stroke-width='1.2' opacity='.5'/>"
    f2 += "</svg>"
    return dict(back=b, front=f2)


# ------------------------------------------------------------------ halloween
def halloween():
    b = head(palette())
    b += "</svg>"
    d = palette()
    f2 = head(d)
    # warm candle light rising from the pumpkin, kept under the chin
    f2 += ("<ellipse cx='256' cy='420' rx='150' ry='96' fill='#ffb257' opacity='.18' filter='url(#b16)'/>")
    # two bats above the brow, with a body, wings and a notch
    def bat(cx, cy, s, flip=1):
        g = (f"<g transform='translate({cx},{cy}) scale({s*flip},{s})'>"
             f"<path d='M0 0 C-6 -7 -16 -10 -26 -6 C-20 -2 -16 3 -12 8 C-8 4 -4 3 0 4 "
             f"C4 3 8 4 12 8 C16 3 20 -2 26 -6 C16 -10 6 -7 0 0 Z' fill='#22262c'/>"
             f"<path d='M-26 -6 C-20 -2 -16 3 -12 8' fill='none' stroke='#3c424a' stroke-width='1.4' opacity='.7'/>"
             f"<path d='M26 -6 C20 -2 16 3 12 8' fill='none' stroke='#3c424a' stroke-width='1.4' opacity='.7'/>"
             f"<ellipse cx='0' cy='1' rx='3.4' ry='4.2' fill='#191d22'/>"
             f"<circle cx='-1.2' cy='-1' r='.9' fill='#e8b04a'/><circle cx='1.2' cy='-1' r='.9' fill='#e8b04a'/>"
             f"</g>")
        return g
    f2 += bat(120, 132, 1.05)
    f2 += bat(392, 112, .85, -1)
    # the pumpkin: on the rim, below the chin
    pcx, pcy, prx, pry = 256, 436, 96, 46
    ribs = []
    for i in range(-3, 4):
        ribs.append(i)
    body = (f"M{pcx-prx} {pcy} C{pcx-prx} {pcy-pry} {pcx-prx*.5} {pcy-pry*1.25} {pcx} {pcy-pry*1.28} "
            f"C{pcx+prx*.5} {pcy-pry*1.25} {pcx+prx} {pcy-pry} {pcx+prx} {pcy} "
            f"C{pcx+prx} {pcy+pry*1.05} {pcx+prx*.5} {pcy+pry*1.2} {pcx} {pcy+pry*1.2} "
            f"C{pcx-prx*.5} {pcy+pry*1.2} {pcx-prx} {pcy+pry*1.05} {pcx-prx} {pcy} Z")
    f2 += shade(body, op=.28, blur='b6', dy=5)
    f2 += piece(body, 'pumpkin', shadow=0, occ=0, hi=.42, sw=10)
    # ribs: each one turns away from the light
    f2 += f"<defs><clipPath id='pkclip'><path d='{body}'/></clipPath></defs>"
    f2 += "<g clip-path='url(#pkclip)'>"
    for i in range(1, 6):
        x = pcx - prx + (2 * prx) * i / 6
        f2 += f"<path d='M{f(x)} {f(pcy-pry*1.3)} C{f(x+3)} {f(pcy-pry*.3)} {f(x+3)} {f(pcy+pry*.6)} {f(x)} {f(pcy+pry*1.25)}' fill='none' stroke='#6d2f0d' stroke-width='5' opacity='.35'/>"
        f2 += f"<path d='M{f(x+4)} {f(pcy-pry*1.3)} C{f(x+7)} {f(pcy-pry*.3)} {f(x+7)} {f(pcy+pry*.6)} {f(x+4)} {f(pcy+pry*1.25)}' fill='none' stroke='#ffc078' stroke-width='2.4' opacity='.30'/>"
    f2 += "</g>"
    # stalk
    f2 += f"<path d='M{pcx-7} {f(pcy-pry*1.24)} C{pcx-9} {f(pcy-pry*1.5)} {pcx+4} {f(pcy-pry*1.56)} {pcx+7} {f(pcy-pry*1.3)} Z' fill='#5a4a2a'/>"
    f2 += f"<path d='M{pcx-4} {f(pcy-pry*1.26)} C{pcx-5} {f(pcy-pry*1.46)} {pcx+2} {f(pcy-pry*1.5)} {pcx+4} {f(pcy-pry*1.3)}' fill='none' stroke='#8d7748' stroke-width='1.6' opacity='.6'/>"
    # carved face, lit from inside
    f2 += (f"<path d='M{pcx-44} {f(pcy-4)} L{pcx-30} {f(pcy-20)} L{pcx-16} {f(pcy-4)} Z' fill='#ffca6a' opacity='.95'/>")
    f2 += (f"<path d='M{pcx+16} {f(pcy-4)} L{pcx+30} {f(pcy-20)} L{pcx+44} {f(pcy-4)} Z' fill='#ffca6a' opacity='.95'/>")
    f2 += (f"<path d='M{pcx-40} {f(pcy+8)} C{pcx-20} {f(pcy+2)} {pcx+20} {f(pcy+2)} {pcx+40} {f(pcy+8)} "
           f"L{pcx+34} {f(pcy+18)} L{pcx+22} {f(pcy+10)} L{pcx+10} {f(pcy+20)} L{pcx-2} {f(pcy+10)} "
           f"L{pcx-14} {f(pcy+20)} L{pcx-26} {f(pcy+10)} L{pcx-40} {f(pcy+16)} Z' fill='#ffca6a' opacity='.95'/>")
    f2 += (f"<g filter='url(#b6)' opacity='.55'><path d='M{pcx-44} {f(pcy-4)} L{pcx-30} {f(pcy-20)} L{pcx-16} {f(pcy-4)} Z' fill='#ffd98c'/>"
           f"<path d='M{pcx+16} {f(pcy-4)} L{pcx+30} {f(pcy-20)} L{pcx+44} {f(pcy-4)} Z' fill='#ffd98c'/></g>")
    # dry leaves at the foot
    for (lx, ly, rot, s) in ((104, 462, -22, 1.0), (404, 458, 18, .9), (150, 476, 8, .7)):
        f2 += (f"<g transform='rotate({rot} {lx} {ly})'><path d='{leafd(lx, ly, 34*s, 13*s)}' fill='url(#leaf)'/>"
               f"<path d='{leafd(lx, ly, 34*s, 13*s)}' fill='none' stroke='#5c3510' stroke-width='1.2' opacity='.5'/>"
               f"<path d='M{f(lx)} {f(ly)} L{f(lx-30*s)} {f(ly)}' stroke='#6b3f12' stroke-width='1.4' opacity='.55'/></g>")
    f2 += "</svg>"
    return dict(back=b, front=f2)


# --------------------------------------------------------------------- spider
def spider():
    b = head(palette())
    # the web lives in the margin: anchored on the rim and the top corner
    # clipped to the margin band, so the web can never cross the hair or the face
    b += ("<defs><clipPath id='marginclip'><path clip-rule='evenodd' d='M0 0 H512 V512 H0 Z "
          "M256 256 m-225 0 a225 225 0 1 0 450 0 a225 225 0 1 0 -450 0 Z'/></clipPath></defs>")
    b += "<g clip-path='url(#marginclip)'>"
    # strands radiating from the top-right corner of the margin, thick and few
    hub = (508, 4)
    spokes = [98, 122, 146, 170]
    rs = [72, 106, 140]
    def sp(a, r):
        return (hub[0] + r * math.cos(math.radians(a)), hub[1] + r * math.sin(math.radians(a)))
    for a in spokes:
        p0, p1 = sp(a, rs[0] - 34), sp(a, rs[-1] + 8)
        b += (f"<path d='M{f(p0[0])} {f(p0[1])} L{f(p1[0])} {f(p1[1])}' fill='none' "
              f"stroke='#6f6656' stroke-width='3' opacity='.85' stroke-linecap='round'/>")
        b += (f"<path d='M{f(p0[0])} {f(p0[1])} L{f(p1[0])} {f(p1[1])}' fill='none' "
              f"stroke='#a89e8b' stroke-width='1' opacity='.5'/>")
    for i in range(len(spokes) - 1):
        for j, r in enumerate(rs):
            p, q = sp(spokes[i], r), sp(spokes[i + 1], r)
            mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
            cx, cy = mx + (hub[0] - mx) * .14, my + (hub[1] - my) * .14
            b += (f"<path d='M{f(p[0])} {f(p[1])} Q{f(cx)} {f(cy)} {f(q[0])} {f(q[1])}' fill='none' "
                  f"stroke='#6f6656' stroke-width='{3.2 - .3*j:.2f}' opacity='{.8 - .12*j:.2f}' "
                  f"stroke-linecap='round'/>")
    b += "</g></svg>"

    d = palette()
    f2 = head(d)
    # the thread, from the top edge of the square down to the spider on the rim
    sx, sy = 470, 208
    f2 += f"<path d='M{sx} 4 C{sx-4} 60 {sx+3} 120 {sx} {sy-14}' fill='none' stroke='#efe9da' stroke-width='2.4' opacity='.9'/>"
    f2 += f"<path d='M{sx+1} 4 C{sx-3} 60 {sx+4} 120 {sx+1} {sy-14}' fill='none' stroke='#7c7362' stroke-width='1.2' opacity='.6'/>"
    f2 += f"<g filter='url(#b3)' opacity='.5'><path d='M{sx-4} {sy-16} L{sx+4} {sy-16}' stroke='#000' stroke-width='3'/></g>"
    # the spider: abdomen, head, eight legs with joints
    f2 += f"<g filter='url(#b3)' opacity='.4'><ellipse cx='{sx+2}' cy='{sy+10}' rx='15' ry='11' fill='#000'/></g>"
    legs = ((-6, -2, -18, -14, -30, -6), (-7, 2, -22, -2, -34, 6),
            (-6, 6, -18, 14, -26, 26), (-4, 9, -12, 20, -14, 30))
    for (ax, ay, bx2, by2, cx2, cy2) in legs:
        for sgn in (1, -1):
            f2 += (f"<path d='M{f(sx+sgn*ax)} {f(sy+ay)} L{f(sx+sgn*bx2)} {f(sy+by2)} L{f(sx+sgn*cx2)} {f(sy+cy2)}' "
                   f"fill='none' stroke='#15130f' stroke-width='2.6' stroke-linecap='round' stroke-linejoin='round'/>")
            f2 += (f"<path d='M{f(sx+sgn*ax)} {f(sy+ay)} L{f(sx+sgn*bx2)} {f(sy+by2)}' "
                   f"fill='none' stroke='#4a453a' stroke-width='1' opacity='.6'/>")
    f2 += f"<ellipse cx='{sx}' cy='{sy+4}' rx='13' ry='11' fill='#1b1814'/>"
    f2 += f"<ellipse cx='{sx-3}' cy='{sy+1}' rx='7' ry='6' fill='#2a2620' opacity='.9'/>"
    f2 += f"<circle cx='{sx}' cy='{sy-8}' r='6.6' fill='#211d18'/>"
    f2 += f"<path d='M{sx-9} {sy-3} A10 10 0 0 1 {sx+1} {sy-12}' fill='none' stroke='#8f8a7d' stroke-width='1.6' opacity='.5'/>"
    f2 += f"<circle cx='{sx-2.4}' cy='{sy-9.5}' r='1.1' fill='#d8cfae'/><circle cx='{sx+2.4}' cy='{sy-9.5}' r='1.1' fill='#d8cfae'/>"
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
