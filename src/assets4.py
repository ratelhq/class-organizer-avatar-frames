import math
from geo import pol, ink_arc, f
from parts import head, blurs, grainy, lg, rg, rgo

W = H = 512


def _cup(cx, cy, flip, d):
    """One ear cup: shell in front, pad hidden behind it, small off-centre specular."""
    s = ""
    rot = -14 * flip
    tr = f"rotate({rot} {f(cx)} {f(cy)})"
    s += (f"<g filter='url(#b6)' opacity='.42'><ellipse cx='{f(cx+2)}' cy='{f(cy+10)}' rx='36' ry='45' "
          f"fill='#000' transform='{tr}'/></g>")
    # pad: only a sliver shows at the edge facing the head
    s += (f"<ellipse cx='{f(cx-9*flip)}' cy='{f(cy+2)}' rx='31' ry='40' fill='url(#pad)' transform='{tr}'/>")
    # shell
    s += (f"<ellipse cx='{f(cx+2*flip)}' cy='{f(cy)}' rx='34' ry='43' fill='url(#shell)' "
          f"filter='url(#gPlas)' transform='{tr}'/>")
    # brushed aluminium ring inset on the shell face
    s += (f"<ellipse cx='{f(cx+2*flip)}' cy='{f(cy)}' rx='24' ry='32' fill='none' stroke='url(#alu)' "
          f"stroke-width='6' transform='{tr}'/>")
    s += (f"<ellipse cx='{f(cx+2*flip)}' cy='{f(cy)}' rx='24' ry='32' fill='none' stroke='#8a939b' "
          f"stroke-width='1.4' opacity='.5' transform='{tr}'/>")
    s += (f"<ellipse cx='{f(cx+2*flip)}' cy='{f(cy)}' rx='13' ry='18' fill='url(#aluSoft)' "
          f"transform='{tr}'/>")
    # rim light along the top left of the shell
    s += (f"<path d='M{f(cx-24*flip-6)} {f(cy-22)} A34 43 0 0 1 {f(cx+2*flip+10)} {f(cy-41)}' fill='none' "
          f"stroke='#ffffff' stroke-width='3' opacity='.85' transform='{tr}'/>")
    # one small specular, off centre
    s += (f"<g filter='url(#b3)' opacity='.9'><ellipse cx='{f(cx-12*flip-2)}' cy='{f(cy-17)}' rx='5' ry='7' "
          f"fill='#ffffff' transform='{tr}'/></g>")
    s += (f"<ellipse cx='{f(cx-12*flip-2)}' cy='{f(cy-17)}' rx='2' ry='3' fill='#ffffff' transform='{tr}'/>")
    return s


def lofi():
    # ---------------- back: the quiet gold arc, one side only
    gold = ink_arc(148, 230, 178, 4.6, 2.2, wob=0.2, steps=40)
    d = blurs() + grainy('gGold', 1.6, 5, .16, 3)
    d += lg("gold", 120, 200, 210, 400, [(0, "#f7e2ab", None), (0.4, "#d9ac52", None),
                                         (0.78, "#a97c26", None), (1, "#6d4d14", None)])
    b = head(d)
    b += f"<g filter='url(#b3)' opacity='.4'><path d='{gold}' fill='#000' transform='translate(2,6)'/></g>"
    b += f"<path d='{gold}' fill='url(#gold)' filter='url(#gGold)'/>"
    b += (f"<path d='{ink_arc(152, 224, 179.4, 1.2, .7, wob=.15, steps=30)}' fill='none' "
          f"stroke='#fff4d2' stroke-width='1.4' opacity='.55'/>")
    b += "</svg>"

    # ---------------- front: the band and the two cups
    band = ink_arc(198, 342, 152, 33, 33, wob=0.12, steps=72)
    d2 = blurs() + grainy('gPlas', 1.4, 7, .09, 3) + grainy('gAlu', 2.2, 9, .15, 3)
    d2 += lg("plas", 110, 60, 400, 330, [(0, "#ffffff", None), (0.32, "#f4f6f8", None),
                                         (0.66, "#e0e5ea", None), (0.88, "#c6cdd4", None), (1, "#a3acb5", None)])
    d2 += lg("alu", 130, 90, 380, 300, [(0, "#eef2f5", None), (0.35, "#c9cfd5", None),
                                        (0.7, "#9aa3ab", None), (1, "#727a81", None)])
    d2 += lg("aluSoft", 0, 0, 0, 1, [(0, "#cfd6dc", None), (1, "#8b949c", None)])
    d2 += lg("pad", 0, 0, 0, 1, [(0, "#39414a", None), (1, "#1b2127", None)])
    d2 += rg("shell", 0, 0, 1, [(0, "#ffffff", None), (0.4, "#f1f4f7", None),
                                (0.76, "#d3dae0", None), (1, "#9aa3ab", None)])
    f2 = head(d2)
    # contact shadow where the band rests on the crown
    f2 += (f"<g filter='url(#b6)' opacity='.55'><path d='{ink_arc(200, 340, 132, 12, 12, wob=.1, steps=54)}' "
           f"fill='#000' transform='translate(1,7)'/></g>")
    f2 += (f"<g filter='url(#b3)' opacity='.35'><path d='{ink_arc(202, 338, 136, 6, 6, wob=.1, steps=50)}' "
           f"fill='#000' transform='translate(0,3)'/></g>")
    f2 += f"<g filter='url(#b6)' opacity='.3'><path d='{band}' fill='#000' transform='translate(2,9)'/></g>"
    f2 += f"<path d='{band}' fill='url(#plas)' filter='url(#gPlas)'/>"
    # aluminium inlay along the inside of the band
    f2 += f"<path d='{ink_arc(200, 340, 138.5, 7, 7, wob=.1, steps=56)}' fill='url(#alu)' filter='url(#gAlu)'/>"
    f2 += (f"<path d='{ink_arc(200, 340, 143, 1.5, 1.5, wob=.08, steps=52)}' fill='none' "
           f"stroke='#ffffff' stroke-width='1.6' opacity='.8'/>")
    f2 += (f"<path d='{ink_arc(200, 340, 166.5, 1.8, 1.8, wob=.08, steps=52)}' fill='none' "
           f"stroke='#7d858c' stroke-width='1.6' opacity='.35'/>")
    # yoke stubs where the band meets each cup
    for a in (204, 336):
        x, y = pol(a, 147)
        f2 += (f"<path d='M{f(x-9)} {f(y-16)} L{f(x+9)} {f(y-16)} L{f(x+8)} {f(y+12)} L{f(x-8)} {f(y+12)} Z' "
               f"fill='url(#aluSoft)' opacity='.95'/>")
    for a, flip in ((204, -1), (336, 1)):
        x, y = pol(a, 147)
        f2 += _cup(x, y, flip, d2)
    f2 += "</svg>"

    # ---------------- mid: the scarf on the jaw and neck
    scarf = ("M118 352 C150 340 180 349 212 344 C252 337 300 349 340 343 C368 339 384 345 394 352 L394 371 C394 385 382 394 368 396 "
             "C300 407 212 407 144 396 C130 394 118 384 118 371 Z")
    d3 = blurs() + grainy('gWool', 2.4, 11, .2, 4)
    d3 += lg("wool", 130, 336, 390, 400, [(0, "#dd5a4f", None), (0.34, "#c33c33", None),
                                          (0.72, "#a52c26", None), (1, "#7d1d1a", None)])
    d3 += lg("wool2", 120, 360, 240, 450, [(0, "#cf4a42", None), (0.5, "#ac2f28", None), (1, "#7a1c19", None)])
    f3 = head(d3)
    # hanging ends behind the wrap
    e1 = "M146 372 C136 396 130 420 128 442 L166 448 C170 422 172 394 174 374 Z"
    e2 = "M366 372 C376 394 382 416 386 436 L350 444 C346 420 344 394 342 374 Z"
    f3 += (f"<g filter='url(#b3)' opacity='.4'><g transform='translate(3,6)' fill='#000'>"
           f"<path d='{e1}'/><path d='{e2}'/></g></g>")
    f3 += f"<path d='{e1}' fill='url(#wool2)' filter='url(#gWool)'/>"
    f3 += f"<path d='{e2}' fill='url(#wool2)' filter='url(#gWool)'/>"
    for i in range(6):
        x = 130 + i * 6.4
        f3 += (f"<path d='M{f(x)} 442 L{f(x-1)} 458' stroke='#8d211d' stroke-width='3.2' "
               f"stroke-linecap='round' opacity='.9'/>")
        x2 = 352 + i * 6.2
        f3 += (f"<path d='M{f(x2)} 438 L{f(x2+1)} 454' stroke='#8d211d' stroke-width='3.2' "
               f"stroke-linecap='round' opacity='.9'/>")
    # shadow the scarf casts on the neck, then the wool itself
    f3 += f"<g filter='url(#b6)' opacity='.5'><path d='{scarf}' fill='#000' transform='translate(0,8)'/></g>"
    f3 += f"<path d='{scarf}' fill='url(#wool)' filter='url(#gWool)'/>"
    f3 += f"<clipPath id='sc'><path d='{scarf}'/></clipPath>"
    f3 += "<g clip-path='url(#sc)'>"
    for i in range(30):
        x = 112 + i * 9.6
        f3 += (f"<path d='M{f(x)} 330 C{f(x+2)} 356 {f(x+2)} 380 {f(x-1)} 412' fill='none' "
               f"stroke='#7e1d19' stroke-width='2.6' opacity='.45'/>")
        f3 += (f"<path d='M{f(x+3.2)} 330 C{f(x+5.2)} 356 {f(x+5.2)} 380 {f(x+2.2)} 412' fill='none' "
               f"stroke='#e87b68' stroke-width='1.5' opacity='.32'/>")
    # the fold where the left end crosses over
    fold = "M150 337 C176 356 186 384 182 410 L214 406 C214 380 202 354 184 336 Z"
    f3 += (f"<g filter='url(#b3)' opacity='.45'><path d='{fold}' fill='#5f1412' "
           f"transform='translate(3,4)'/></g>")
    f3 += f"<path d='{fold}' fill='url(#wool2)' opacity='.95'/>"
    f3 += (f"<path d='M150 337 C176 356 186 384 182 410' fill='none' stroke='#5f1412' "
           f"stroke-width='2.6' opacity='.5'/>")
    # light along the top edge where the wool catches the upper-left light
    f3 += (f"<g filter='url(#b3)' opacity='.5'><path d='M124 351 C152 339 182 348 214 343 C252 337 300 348 338 342 C366 338 382 344 390 351' fill='none' "
           f"stroke='#f2917d' stroke-width='3.4'/></g>")
    f3 += "</g>"
    f3 += "</svg>"
    return dict(back=b, front=f2, mid=f3)
