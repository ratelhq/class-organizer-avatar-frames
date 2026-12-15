/* ==========================================================================
   <avatar-frame theme="gotham" anim="sheen" size="340">
   One 512px PNG (or a back/front pair) plus a named motion spec.
   Swapping the art = overwriting assets/<theme>/back.png and front.png.
   ========================================================================== */
(function () {
  const AVATAR = `<svg style="position:absolute;inset:0;width:100%;height:100%" viewBox="0 0 152 152" class="av" aria-hidden="true"> <rect width="152" height="152" fill="#31465c" /> <circle cx="76" cy="74" r="54" fill="#3d5670" /> <path d="M10 152c4-27 25-41 66-41s62 14 66 41z" fill="#25323d" /> <path d="M56 115l20 21 20-21-6-7H62z" fill="#ded7c9" /> <path d="M64 92h24v20c0 7-24 7-24 0z" fill="#dcab88" /> <path d="M76 22c22 0 34 14 34 34 0 24-15 44-34 44s-34-20-34-44c0-20 12-34 34-34z" fill="#f6d8bc" /> <ellipse cx="41" cy="66" rx="4.5" ry="7" fill="#f0cbab" /> <ellipse cx="111" cy="66" rx="4.5" ry="7" fill="#f0cbab" /> <path d="M76 11c24 0 41 17 41 43 0 12-3 23-7 31l-6-35c-8 6-18 8-28 8s-20-2-28-8l-6 35c-4-8-7-19-7-31 0-26 17-43 41-43z" fill="#232b36" /> <path d="M76 15c20 0 34 12 37 33-6-11-14-15-20-13-7 3-11 5-17 5s-10-2-17-5c-6-2-14 2-20 13 3-21 17-33 37-33z" fill="#2d3743" /> <path d="M52 56c5-3 11-3 15 0" stroke="#232b36" stroke-width="2.4" stroke-linecap="round" fill="none" /> <path d="M100 56c-5-3-11-3-15 0" stroke="#232b36" stroke-width="2.4" stroke-linecap="round" fill="none" /> <ellipse cx="61" cy="72" rx="8.5" ry="10" fill="#fdfcfa" /> <ellipse cx="91" cy="72" rx="8.5" ry="10" fill="#fdfcfa" /> <ellipse cx="61.5" cy="73" rx="6" ry="8" fill="#2b3f57" /> <ellipse cx="90.5" cy="73" rx="6" ry="8" fill="#2b3f57" /> <circle cx="59" cy="69" r="2.1" fill="#ffffff" /> <circle cx="88" cy="69" r="2.1" fill="#ffffff" /> <path d="M76 82v4" stroke="#dda884" stroke-width="2" stroke-linecap="round" /> <path d="M70 92c3 3 9 3 12 0" stroke="#c08063" stroke-width="2.2" stroke-linecap="round" fill="none" /> </svg>`;

  const DOTS = [[18, 62, 0], [72, 48, -1.1], [40, 30, -2.4], [63, 74, -.6],
                [27, 82, -3.2], [80, 26, -1.8], [50, 88, -4.1], [12, 40, -2.9],
                [88, 60, -3.6], [35, 16, -1.4]]
    .map(([x, y, d]) => `<i style="left:${x}%;top:${y}%;animation-delay:${d}s"></i>`).join('');

  const STREAKS = [[22, 0], [38, -.9], [54, -1.8], [68, -2.7], [82, -3.4]]
    .map(([y, d]) => `<i style="top:${y}%;animation-delay:${d}s"></i>`).join('');

  const P = {
    sweep:  '<div class="af-p m p-sweep"><i></i></div>',
    ring:   '<div class="af-p m p-ring"><i></i></div>',
    line:   '<div class="af-p p-line"><i></i></div>',
    drop:   '<div class="af-p p-drop"><i></i></div>',
    glow:   (pos) => `<div class="af-p m p-glow ${pos || 'tl'}"><i></i></div>`,
    spin:   (wedge) => `<div class="af-p m p-spin${wedge ? ' w' : ''}"><b><i></i></b></div>`,
    dots:   () => `<div class="af-p p-dots">${DOTS}</div>`,
    streak: () => `<div class="af-p m p-streak">${STREAKS}</div>`
  };

  /* the ten motion ideas. Each is 2-3 parts on different clocks. */
  const ANIMS = {
    sheen:      { label: 'Sheen',       parts: P.sweep + P.glow('tl'),                     front: 'l-rot' },
    drift:      { label: 'Drift',       parts: P.sweep,                                    front: 'l-drift' },
    glint:      { label: 'Glint',       parts: P.spin() + P.glow('tr'),                     front: 'l-tilt' },
    dust:       { label: 'Dust',        parts: P.dots() + P.sweep,                          front: 'l-flut' },
    turn:       { label: 'Turn',        parts: P.sweep + P.spin(),                          front: '' },
    descend:    { label: 'Descend',     parts: P.line + P.drop + P.sweep,                   front: '' },
    flicker:    { label: 'Flicker',     parts: P.glow('tc'),                                front: 'l-pulse', ghost: true },
    speedlines: { label: 'Speed lines', parts: P.streak() + P.glow('tl'),                   front: 'l-breath' },
    iris:       { label: 'Iris',        parts: P.ring + P.spin() + P.sweep,                 front: '' },
    sway:       { label: 'Sway',        parts: '',                                         front: '' },
    runes:      { label: 'Runes',       parts: P.spin(true) + P.ring + P.glow('tc'),        front: '' },
    /* a theme with a rendered sequence carries its own motion: see seq below */
    storm:      { label: 'Storm',       parts: '',                                          front: '' }
  };

  const THEMES = () => window.AF_THEMES || {};
  const ORDER = () => Object.keys(THEMES());

  /* a raster theme may ship smaller copies of its back layer; use them when
     the frame is drawn small, and the full 512 whenever they are not declared */
  function backFor(theme, size) {
    const t = THEMES()[theme] || {};
    const dir = t.dir || ('assets/' + theme + '/');
    const n = parseFloat(size);
    if (!isNaN(n) && n <= 32 && t.back32) return t.back32;
    if (!isNaN(n) && n <= 128 && t.back128) return t.back128;
    return t.back === null ? null : (t.back || dir + 'back.png');
  }

  function paths(theme) {
    const t = THEMES()[theme] || {};
    const dir = t.dir || ('assets/' + theme + '/');
    const back = t.back === null ? null : (t.back || dir + 'back.png');
    const mid = t.mid ? t.mid : null;
    return { back: back, front: t.front || dir + 'front.png', mid: mid };
  }

  class AvatarFrame extends HTMLElement {
    static get observedAttributes() { return ['theme', 'anim', 'size', 'avatar']; }
    connectedCallback() { this.render(); }
    attributeChangedCallback() { if (this.querySelector('.af')) this.render(); }
    get theme() { return this.getAttribute('theme') || ORDER()[0] || 'gotham'; }
    get anim() {
      const t = THEMES()[this.theme] || {};
      return this.getAttribute('anim') || t.anim || (t.motions || ['sheen'])[0];
    }
    render() {
      const theme = this.theme;
      const T0 = THEMES()[theme] || {};
      const allowed = T0.motions || Object.keys(ANIMS);
      let anim = this.anim === 'none' ? 'none' : this.anim;
      if (anim !== 'none' && (!ANIMS[anim] || allowed.indexOf(anim) < 0)) {
        anim = allowed.indexOf(T0.anim) >= 0 ? T0.anim : allowed[0];
      }
      const A = anim === 'none' ? { parts: '', front: '' } : ANIMS[anim];
      const p = paths(theme);
      const abs = (u) => new URL(u, document.baseURI).href;
      const size = this.getAttribute('size') || '320';
      const backSrc = backFor(theme, size);
      const avSrc = this.getAttribute('avatar');
      const avatarHTML = avSrc ? `<img src="${new URL(avSrc, document.baseURI).href}" alt="">` : AVATAR;
      const seq = T0.seq ? `<img class="af-l af-seq" src="${abs(T0.seq)}" alt="">` : '';
      const s = size === 'auto' ? '100%' : (/%|px|em|rem|vw/.test(size) ? size : size + 'px');
      const ghost = A.ghost ? `<img class="af-ghost l-flick" src="${p.front}" alt="">` : '';
      const midCls = (THEMES()[theme] || {}).midAnim || 'l-sway';
      const midImg = p.mid ? `<img class="af-l af-mid ${midCls}" src="${abs(p.mid)}" alt="">` : '';
      const cont = (THEMES()[theme] || {}).mask ? `;--lightmask:url('${abs(THEMES()[theme].mask)}')` : '';
      this.innerHTML =
        `<div class="af" data-anim="${anim}" data-theme="${theme}" style="--s:${s};--artf:url('${abs(T0.light || p.front)}')${cont}">` +
          `<div class="af-av">${avatarHTML}</div>` +
          (backSrc ? `<img class="af-l af-back" src="${abs(backSrc)}" alt="">` : '') +
          seq +
          midImg +
          `<img class="af-l af-front ${A.front || ''}" src="${p.front}" alt="">` +
          ghost +
          `<div class="af-fx">${A.parts}</div>` +
        `</div>`;
    }
  }
  if (!customElements.get('avatar-frame')) customElements.define('avatar-frame', AvatarFrame);

  window.AF_ANIMS = ANIMS;
  window.AF_ORDER = ORDER;
  window.AF_MOTIONS_FOR = (theme) => (THEMES()[theme] || {}).motions || Object.keys(ANIMS);
  /* warm the cache so a switch never flashes */
  window.addEventListener('load', () => {
    ORDER().forEach(k => { const p = paths(k); if (p.back) new Image().src = p.back; new Image().src = p.front; });
  });
})();
