import { parseColor, spread } from '../lib/color.mjs';
import { borderWidthPx, radiusPx, isHidden, norm, ownText } from '../lib/util.mjs';
import { parseDecls, splitTopLevel } from '../lib/css.mjs';
import { resolveGlobal } from '../lib/tokens.mjs';

const gridLines = {
  id: 'grid-line-background',
  why: 'A hairline grid painted behind the page as texture — a stock "technical" backdrop that carries no information.',
  fix: 'Remove it, or make the grid real: align content to it and let it explain something.',
  run(ctx, report) {
    for (const r of ctx.rules) for (const d of r.decls) {
      if (!/^background(-image)?$/.test(d.prop)) continue;
      const hits = (d.value.match(/\b([0-2](?:\.\d+)?)px\s*,\s*transparent\s+\1px/gi) || []).length;
      const sized = r.decls.some((x) => x.prop === 'background-size') || /\/\s*\d/.test(d.value);
      // a grid (two directions), a one-direction hairline field, or a radial dot grid — all tiled
      const size = (r.decls.find((x) => x.prop === 'background-size')?.value || (d.value.split('/')[1] || '')).trim();
      const tiled = /^\d+(\.\d+)?px\s+\d+(\.\d+)?px\b/.test(size); // a px × px tile; 100% × 32px is ruled paper / table rules
      if ((hits >= 2 && sized) || (hits >= 1 && tiled)) report({ line: d.line, file: r.file, snippet: `${r.selectorText.trim()} { ${d.prop}: … }` });
    }
  },
};

const stripes = {
  id: 'repeating-stripes',
  why: 'Repeating stripes fill an empty area as texture — a placeholder look that signals nothing is there.',
  fix: 'Give the empty state content (what goes here, how to start), or leave the surface plain.',
  run(ctx, report) {
    for (const r of ctx.rules) for (const d of r.decls) {
      if (!/^background(-image)?$/.test(d.prop)) continue;
      // repeating-*-gradient, or a linear-gradient with hard stops (same position twice) tiled by background-size
      const hardStops = /linear-gradient\(/i.test(d.value) && /(\d+(?:\.\d+)?%)\s*,\s*[^,]+?\s\1/.test(d.value) && r.decls.some((x) => x.prop === 'background-size');
      if (/repeating-(linear|conic)-gradient\(/i.test(d.value) || hardStops) report({ line: d.line, file: r.file, snippet: `${r.selectorText.trim()} { ${d.prop}: … }` });
    }
  },
};

const borderAccent = {
  id: 'border-accent-on-rounded',
  why: 'A thick coloured top or bottom border on a rounded box — the accent stripe fights the radius and reads as a template card.',
  fix: 'Drop the stripe; carry status or category with a label, icon or a tinted surface instead.',
  kinds: ['html'],
  run(ctx, report) {
    for (const el of ctx.elements) {
      if (isHidden(ctx, el) || radiusPx(ctx, el) <= 0) continue;
      const w = Object.fromEntries(['top', 'right', 'bottom', 'left'].map((s) => [s, borderWidthPx(ctx, el, s)]));
      for (const side of ['top', 'bottom']) {
        if (w[side] < 2) continue;
        const others = ['top', 'right', 'bottom', 'left'].filter((s) => s !== side).map((s) => w[s]);
        const maxOther = Math.max(...others);
        if (!(maxOther <= 1 || w[side] >= 2 * maxOther)) continue;
        const c = parseColor(ctx.get(el, `border-${side}-color`) || '');
        if (!c || spread(c) < 30) continue;
        report({ el, snippet: `<${el.tag} class="${el.attrs.class || ''}"> border-${side}: ${w[side]}px` });
      }
      // The same template card with the stripe run all the way round: a thick coloured frame.
      const all = Object.values(w);
      const c = parseColor(ctx.get(el, 'border-top-color') || '');
      if (Math.min(...all) >= 3 && c && spread(c) >= 30 && ['right', 'bottom', 'left'].every((s) => ctx.get(el, `border-${s}-color`) === ctx.get(el, 'border-top-color'))) {
        report({ el, snippet: `<${el.tag} class="${el.attrs.class || ''}"> border: ${w.top}px coloured on all sides` });
      }
    }
  },
};

// Shadow layers of a box-shadow value, or of each drop-shadow() in a filter: lengths in px + inset.
function shadowLayers(ctx, prop, value) {
  const v = resolveGlobal(ctx, value);
  const layers = prop === 'filter' ? [...v.matchAll(/drop-shadow\(((?:[^()]|\([^()]*\))*)\)/g)].map((m) => m[1]) : splitTopLevel(v, ',');
  return layers.map((l) => {
    const bare = l.replace(/[a-z-]+\((?:[^()]|\([^()]*\))*\)/gi, ' ');
    const nums = (bare.match(/(^|\s)-?[\d.]+(px|r?em)?(?=\s|$)/g) || []).map((n) => parseFloat(n) * (/r?em$/.test(n) ? 16 : 1));
    return { inset: /\binset\b/.test(l), nums };
  });
}

const hardOffset = {
  id: 'hard-offset-shadow',
  why: 'A solid, unblurred shadow offset to one side: the stock "neo-brutalist" sticker look generated pages reach for.',
  fix: 'Use the elevation ramp (soft blur, small y-offset) or no shadow; a flat border carries the edge without the costume.',
  run(ctx, report) {
    const check = (prop, value, line, file, sel = '') => {
      if (/:focus/.test(sel)) return;
      if (prop !== 'box-shadow' && !(prop === 'filter' && /drop-shadow\(/.test(value))) return;
      for (const L of shadowLayers(ctx, prop, value)) {
        if (L.inset || L.nums.length < 2) continue;
        const [x, y, blur = 0] = L.nums;
        if (blur === 0 && Math.max(Math.abs(x), Math.abs(y)) >= 3) { report({ line, file, message: `${prop}: ${value.trim().slice(0, 60)} is a hard offset (no blur).` }); return; }
      }
    };
    for (const r of ctx.rules) for (const d of r.decls) check(d.prop, d.value, d.line, r.file, r.selectorText || '');
    for (const el of ctx.elements) if (el.attrs.style) for (const d of parseDecls(el.attrs.style, el.line)) check(d.prop, d.value, el.line);
  },
};

const ICONISH = /^(svg|img|picture|video|canvas|i|figure|path|use)$/;
const sticker = {
  id: 'sticker-label',
  why: 'A small label tilted a few degrees like a stuck-on sticker: a stock playful device in generated pages.',
  fix: 'Set the label straight; carry the emphasis with weight, colour or position. A brand that really uses tilted labels needs a user override.',
  kinds: ['html'],
  run(ctx, report) {
    for (const el of ctx.elements) {
      if (ICONISH.test(el.tag) || isHidden(ctx, el)) continue;
      const t = ctx.get(el, 'transform') || '', rot = ctx.get(el, 'rotate') || '';
      const m = /rotate(?:z)?\(\s*(-?[\d.]+)(deg|turn)\s*\)/.exec(t) || /^(-?[\d.]+)(deg|turn)$/.exec(rot.trim());
      if (!m) continue;
      const deg = parseFloat(m[1]) * (m[2] === 'turn' ? 360 : 1);
      const text = norm(ownText(el));
      if (Math.abs(deg) < 1 || Math.abs(deg) > 20 || !text || text.length > 40) continue;
      report({ el, snippet: `<${el.tag} class="${el.attrs.class || ''}"> rotated ${deg}deg: "${text}"` });
    }
  },
};

export default [gridLines, stripes, borderAccent, hardOffset, sticker];
