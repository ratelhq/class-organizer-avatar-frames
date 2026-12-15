/* ==========================================================================
   Theme manifest. One entry per design folder under assets/.

   label    what the switcher calls it
   dir      where the art lives (default assets/<theme>/)
   anim     the motion it opens with
   motions  the motions this design may be offered. A motion implies a
            physical cause; if nothing in the art could cause it, it is not
            listed. `turn` is only for a circular element that genuinely
            rotates, so an arch never gets it.
   light    optional PNG mask, white where light may fall. Default is the
            artwork's own alpha.
   mask     optional PNG replacing the default annulus, for a design whose
            frame reaches inside the avatar circle.
   mid      optional layer that carries its own motion, e.g. a scarf.
   ========================================================================== */
window.AF_THEMES = {
  gotham: {
    label: 'Gotham', dir: 'assets/gotham/', anim: 'storm', light: 'assets/gotham/light.png',
    seq: 'assets/gotham/storm.webp',
    back128: 'assets/gotham/back-128.png', back32: 'assets/gotham/back-32.png',
    motions: ['storm']
  },
  akatsuki: {
    label: 'Akatsuki', dir: 'assets/akatsuki/', anim: 'drift', light: 'assets/akatsuki/light.png',
    motions: ['drift', 'sheen', 'glint', 'runes', 'dust', 'flicker', 'descend']
  },
  girly: {
    label: 'Girly', dir: 'assets/girly/', anim: 'glint', light: 'assets/girly/light.png',
    motions: ['glint', 'sheen', 'runes', 'dust', 'drift', 'flicker']
  },
  lofi: {
    label: 'Lofi Girl', dir: 'assets/lofi/', anim: 'sheen', light: 'assets/lofi/light.png',
    mid: 'assets/lofi/mid.png', midAnim: 'l-sway',
    motions: ['sway', 'sheen', 'glint']
  },
  halloween: {
    label: 'Halloween', dir: 'assets/halloween/', anim: 'flicker', light: 'assets/halloween/light.png',
    motions: ['flicker', 'sheen', 'dust', 'drift']
  },
  spider: {
    label: 'Spider', dir: 'assets/spider/', anim: 'descend', light: 'assets/spider/light.png',
    motions: ['descend', 'glint', 'sheen', 'dust']
  },
  fantasy: {
    label: 'Fantasy', dir: 'assets/fantasy/', anim: 'runes', light: 'assets/fantasy/light.png',
    motions: ['runes', 'sheen', 'glint', 'dust']
  },
  tech: {
    label: 'Machined', dir: 'assets/tech/', anim: 'turn', light: 'assets/tech/light.png',
    motions: ['turn', 'sheen', 'glint', 'iris']
  },
  terrarium: {
    label: 'Terrarium', dir: 'assets/terrarium/', anim: 'dust', light: 'assets/terrarium/light.png',
    motions: ['dust', 'sheen', 'flicker', 'drift']
  },
  samurai: {
    label: 'Samurai', dir: 'assets/samurai/', anim: 'sheen', light: 'assets/samurai/light.png',
    motions: ['sheen', 'glint', 'runes', 'drift']
  },
  winter: {
    label: 'Winter', dir: 'assets/winter/', anim: 'dust', light: 'assets/winter/light.png',
    motions: ['dust', 'drift', 'sheen', 'flicker']
  },
  baroque: {
    label: 'Baroque', dir: 'assets/baroque/', anim: 'sheen', light: 'assets/baroque/light.png',
    motions: ['sheen', 'glint', 'runes', 'dust']
  }
};
