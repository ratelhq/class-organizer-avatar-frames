# Class Organizer avatar frames

A frame component that takes one 512px PNG (or a back/front pair) and plays a
looping motion on top of it. Three designs ship as the demo. The motion library
is separate from the art, so new art needs no code.

## What is here

```
index.html            the demo page (design switcher, motion switcher, size ladder)
frames/frame.css      the component styles and the motion specs
frames/frame.js       <avatar-frame> custom element
frames/themes.js      the theme manifest
assets/<theme>/front.png   art that sits in front of the avatar
assets/<theme>/back.png    art that sits behind the avatar (optional)
assets/<theme>/mid.png     art that moves on its own, e.g. a scarf (optional)
assets/<theme>/light.png   white where light may fall (optional, see below)
```

## Drop in new art

1. Make a folder under `assets/` named after the theme, e.g. `assets/spider/`.
2. Put the artwork in it:

   * `front.png`: 512x512, transparent background, the parts that sit in front
     of the avatar.
   * `back.png`: 512x512, transparent, the parts that sit behind the avatar.
     Optional. If the design is a single layer, use `front.png` only.

3. Use it: `<avatar-frame theme="spider" anim="sheen"></avatar-frame>`.

Nothing else changes. Overwriting `assets/gotham/front.png` with a new 512px
export replaces Gotham everywhere on the page, with the same motion.

Two optional files in the same folder:

* `mid.png`: a layer that carries its own slow motion, for a part of the design
  that should move by itself, such as a scarf swaying. It renders between back
  and front and is animated by `midAnim`.
* `light.png`: white where light is allowed to fall, transparent everywhere
  else, same 512 size. Effects are masked by it, so a sheen or a glint can only
  ever appear on the parts you painted white. Ship one whenever the design's
  frame reaches inside the avatar circle, which the default mask forbids.

## Light containment

Effects may never paint on the avatar. Two masks enforce that:

* the effect container is masked to the annulus outside the avatar disc by
  default, so nothing lands inside the circle at any size;
* every light part is masked again by `light.png`, so light lands on material
  and nowhere else.

A theme can replace the default annulus with its own mask by setting `mask:` in
the manifest, which is what a design whose frame crosses inside the circle needs
(for example headphones sitting on the crown).

Optional: add one line to `frames/themes.js` to give it a label and a default
motion for the demo page's switcher:

```js
spider: { label: 'Spider', dir: 'assets/spider/', anim: 'descend' }
```

A theme that is not in the manifest still works. The component falls back to
`assets/<theme>/back.png` and `assets/<theme>/front.png`.

Single-layer designs in the manifest: set `back: null` so the component does not
request a back layer.

## Use the component

```html
<link rel="stylesheet" href="frames/frame.css">
<script src="frames/themes.js"></script>
<script src="frames/frame.js"></script>

<avatar-frame theme="gotham" anim="sheen" size="340"></avatar-frame>
```

Attributes:

| attribute | values | notes |
| --- | --- | --- |
| `theme` | a folder name under `assets/` | the art to use |
| `anim` | any name below, or `none` | the motion attached to the art |
| `size` | `512`, `128`, `32`, or `auto` | pixels; `auto` fills the parent box |

The manifest entry may also carry `motions:` (the motions that design is offered,
see `themes.js`), `light:`, `mask:`, `mid:` and `midAnim:`.

The component re-renders when an attribute changes, which restarts the motion.
That is the replay: change `theme` or `anim` and the animation begins again.

## The ten motions

Each is two or three layers on different clocks, so nothing moves as one block.
Everything animates `transform` and `opacity` only, on an infinite ease-in-out
loop between 3.2 and 7.2 seconds.

| name | moves | clocks |
| --- | --- | --- |
| `sheen` | a light travelling across the art, a warm pulse, a slow tilt | 4.6 / 3.4 / 6.2 |
| `drift` | the front art drifting and breathing, the back art breathing, a slow sheen | 5.4 / 6.6 / 7.2 |
| `glint` | a highlight orbiting the frame, a tilt, a glow | 5.2 / 4.2 / 3.8 |
| `dust` | motes rising, a flutter, a sheen | 5.6 / 3.8 / 4.9 |
| `turn` | the back art turning, a sheen, a counter-orbiting dot | 6.4 / 4.4 / 3.6 |
| `descend` | a drop descending, a thread flexing, a sheen | 5.0 / 3.6 / 4.6 |
| `flicker` | a ghost copy flickering over the art, a glow breathing, the art pulsing | 3.2 / 5.4 / 4.1 |
| `speedlines` | streaks crossing the art, the art breathing, a glow | 4.2 / 3.6 / 5.8 |
| `iris` | a ring opening and closing, an orbiting dot, a sheen | 5.0 / 4.2 / 3.4 |
| `runes` | a light wedge sweeping the frame, a ring pulse, a glow | 6.0 / 4.4 / 5.2 |
| `sway` | the theme's own `mid` layer only, for a design that moves without light | midAnim clock |

The moving light is masked with the artwork's own alpha, so a sheen or a glint
only ever lands on the frame and never floats in empty space. That is what lets
the same ten motions work on art they have never seen.

## Reduced motion

`prefers-reduced-motion: reduce` hides every effect layer and stops every
animation. The art renders as a still.

## Sizes

The component is resolution independent: one 512px asset, drawn at 20, 32, 64,
128 or 512 with the same DOM. The demo page carries a ladder at 20/32/64/128 and
a 512 stage.
