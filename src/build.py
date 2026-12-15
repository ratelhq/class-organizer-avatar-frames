#!/usr/bin/env python3
"""Build every design into assets/<theme>/{back,front,mid,light}.png.

    python3 src/build.py            # every theme that has no supplied raster art
    python3 src/build.py gotham     # just one theme
    python3 src/build.py --force    # rebuild even raster themes (vector only)

A theme whose art is supplied as raster is marked with assets/<theme>/raster.json
and is never touched by this build: its back.png, front.png, mid.png and
light.png are used exactly as delivered. The marker is a file in assets/, so
nothing about it reaches the page.

A design module exposes SCENES = {"name": callable}. The callable returns
{"back": svg, "front": svg} and optionally "mid": svg, a layer that carries
its own motion (a scarf, a hem). SVG is rendered at 512x512 by src/render.mjs.

light.png is generated here, never drawn: white where the finished artwork
has pixels and the point is at or outside the avatar disc, so every light
effect is clipped to the frame and to the annulus outside the avatar.
"""
import glob, importlib, json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'src'))
sys.path.insert(0, ROOT)
os.chdir(ROOT)

from PIL import Image, ImageFilter  # noqa: E402

R_DISC = 225.0   # avatar disc radius on a 512 canvas (88% of the canvas)
CANVAS = 512


def design_modules():
    out = []
    for p in sorted(glob.glob(os.path.join(ROOT, 'designs', '*.py'))):
        if os.path.basename(p).startswith('_'):
            continue
        out.append(importlib.import_module('designs.' + os.path.basename(p)[:-3]))
    return out


def is_raster(theme):
    """True when the theme's art was supplied as painted rasters."""
    return os.path.exists(os.path.join('assets', theme, 'raster.json'))


def build_svgs(only=None, force=False):
    made = {}
    for mod in design_modules():
        for name, fn in getattr(mod, 'SCENES', {}).items():
            if only and name not in only:
                continue
            if is_raster(name) and not force:
                print(f'skip {name}: supplied raster art, left as delivered')
                continue
            layers = fn()
            d = os.path.join('assets', name)
            os.makedirs(d, exist_ok=True)
            for k, svg in layers.items():
                open(os.path.join(d, k + '.svg'), 'w').write(svg)
            made[name] = sorted(layers)
    return made


def render(made):
    files = [f'assets/{n}/{k}.svg' for n, ks in made.items() for k in ks]
    for i in range(0, len(files), 6):
        subprocess.run(['node', 'src/render.mjs'] + files[i:i + 6], check=True)


def light_masks(made):
    """White where the art is and the point is outside the disc."""
    for name in made:
        comp = Image.new('L', (CANVAS, CANVAS), 0)
        for k in ('back', 'front', 'mid'):
            p = f'assets/{name}/{k}.png'
            if os.path.exists(p):
                comp = Image.composite(Image.new('L', comp.size, 255),
                                       comp, Image.open(p).split()[-1])
        px = comp.load()
        m = Image.new('L', (CANVAS, CANVAS), 0)
        mp = m.load()
        c = CANVAS / 2
        for y in range(CANVAS):
            dy = y - c
            for x in range(CANVAS):
                dx = x - c
                if px[x, y] > 40 and dx * dx + dy * dy >= R_DISC * R_DISC:
                    mp[x, y] = 255
        m = m.filter(ImageFilter.GaussianBlur(1.2))
        # the blur must not bleed back inside the disc
        mp = m.load()
        for y in range(CANVAS):
            dy = y - c
            for x in range(CANVAS):
                dx = x - c
                if dx * dx + dy * dy < R_DISC * R_DISC:
                    mp[x, y] = 0
        m.save(f'assets/{name}/light.png')
        m2 = m.resize((128, 128), Image.LANCZOS)
        m2.save(f'assets/{name}/light-128.png')


if __name__ == '__main__':
    args = sys.argv[1:]
    force = '--force' in args
    only = {a for a in args if not a.startswith('--')} or None
    made = build_svgs(only, force)
    render(made)
    light_masks(made)
    print(json.dumps({k: v for k, v in made.items()}, indent=1))
