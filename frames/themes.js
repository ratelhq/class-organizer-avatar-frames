/* ==========================================================================
   Theme manifest. One entry per design folder under assets/.

   label    what the switcher calls it
   dir      where the art lives (default assets/<theme>/)
   anim     the motion it opens with
   motions  the motions this design may be offered. A motion implies a
            physical cause; if the design has nothing that could cause it,
            it is not listed. `turn` is only for a circular element that
            genuinely rotates, so an arch never gets it.
   light    optional PNG mask, white where light may fall, for a design whose
            frame reaches inside r=76 of 512. Default is the annulus outside
            the avatar, so light can never touch the avatar.

   A theme that is not listed still works: the component falls back to
   assets/<theme>/back.png and assets/<theme>/front.png and every motion.
   ========================================================================== */
window.AF_THEMES = {
  gotham: {
    label: 'Gotham', dir: 'assets/gotham/', anim: 'sheen', light: 'assets/gotham/light.png',
    motions: ['sheen', 'glint', 'runes', 'dust', 'drift', 'flicker', 'descend']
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
    label: 'Lofi', dir: 'assets/lofi/', anim: 'sheen',
    light: 'assets/lofi/light.png', mask: 'assets/lofi/light.png',
    mid: 'assets/lofi/scarf.png', midAnim: 'l-sway',
    motions: ['sway', 'sheen', 'glint']
  }
};
