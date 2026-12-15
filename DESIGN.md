# Drawing base

Everything in `src/` is shared. Designs live in `designs/`, one module per
wave. Two agents can work on separate modules at the same time; nobody edits
`src/` or another wave's file.

## Framing constants (`src/geo.py`)

    CANVAS  = 512     the square everything is drawn in
    C       = 256     centre of the canvas, x and y
    R_DISC  = 225     the avatar disc radius: 88% of the canvas
    MARGIN  = 43      the band between the disc edge and the canvas edge

The avatar is a circle of radius 225 at (256,256). The frame is drawn in the
43px band outside it and overlaps the rim where the object rests on the disc.
Nothing may be clipped by x=0, x=512, y=0 or y=512: a shape that would run off
the square gets moved in, shortened or dropped, never cropped. `pol(a, r)`
takes degrees clockwise from 3 o'clock, so the top of the disc is `pol(-90, 225)`.

## Building

    python3 src/build.py              # every design in designs/
    python3 src/build.py gotham       # one design

A design module exposes

    SCENES = {"gotham": gotham, ...}

and each function returns `{"back": svg, "front": svg}`, plus `"mid": svg`
when one element has to move on its own (a scarf, a hem, a swinging cord).
`back` sits behind the avatar, `front` over it, `mid` between them.

Build writes `assets/<theme>/{back,front,mid}.png` at 512, plus
`assets/<theme>/light.png`: white where the art has pixels and the point is
outside the disc. That mask is what lets a light effect play on the frame
without ever touching the face. Never draw it by hand.

## Layer order

Every element is four layers, in this order, from `piece()`:

1. contact shadow where the object meets the disc or the head, soft and short,
   offset away from the light
2. base colour as a gradient, darker on the underside
3. highlight on the upper left, soft, never a hard outline
4. occlusion where the object meets something else: a joint, a fold, a seam

One light source for the whole set, upper left. Uneven edges on anything
natural: grain, fibre, stone, knit. A flat vector shape reads as plastic.

## Banned

Neon glow, halos, drop shadows used as decoration, gradient text, anything
that reads as a sticker, a closed ring with an emblem in it. The object must
be worn by the avatar or placed on it, never merely around it.

## Motion

`frames/frame.css` holds the motion library; `frames/themes.js` gives each
design the list it may use. A motion implies a physical cause, so a design
only lists the ones something in its art could cause. `turn` is for a
circular element that genuinely rotates and nothing else.

Every design needs at least two elements moving on different clocks.
Light is always masked to the annulus, through `light.png`.
