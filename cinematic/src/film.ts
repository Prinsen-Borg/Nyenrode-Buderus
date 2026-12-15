// The film: 60 seconds (authored on a 102 s clock, then replayed faster per shot), silent, one line from sensor signal to payback.
import { gsap, h, s, D, K, DEC, T, C, pos, withLabel, reveal, unreveal, countUp, draw, spring, springBar, fade, out, sweep, rng, fm } from './lib';
import { cashChart, gateGlyph, plantRow } from './charts';
import type { Built } from './engine';

const W = 1920;
const shot = (id: string) => K.film.shots.find((x: any) => x.id === id);

/** deterministic signal: smooth noise table plus two sines */
function noiseFn(seed: number) {
  const r = rng(seed), tab = Array.from({ length: 512 }, () => r() * 2 - 1);
  const sm = tab.map((_, i) => (tab[(i + 511) % 512] + 2 * tab[i] + tab[(i + 1) % 512]) / 4);
  return (u: number) => { const i = Math.floor(u), f = u - i, a = sm[((i % 512) + 512) % 512], b = sm[(((i + 1) % 512) + 512) % 512]; return a + (b - a) * (f * f * (3 - 2 * f)); };
}
const NOISE = Array.from({ length: 10 }, (_, i) => noiseFn(11 + i * 7));
function sig(i: number, xn: number, ph: number) {
  const k = 1 + i * 0.07;
  return 0.5 * Math.sin(2 * Math.PI * (xn * 3.1 * k + ph * 0.32 + i * 0.13)) + 0.22 * Math.sin(2 * Math.PI * (xn * 7.7 - ph * 0.55) + 1.3 + i)
    + 0.34 * NOISE[i](xn * 70 + ph * 9);
}

export function buildFilm(root: HTMLElement): Built {
  const tl = gsap.timeline({ paused: true });
  const svg = s('svg', { width: 1920, height: 1080, viewBox: '0 0 1920 1080', class: 'layer' }) as SVGSVGElement;
  root.append(svg);
  const txt = (str: string, x: number, y: number, w = 1660, cls = 'film-text') => { const e = h('div', { class: cls, style: pos(x, y, w) }); e.textContent = T(str); root.append(e); return e; };
  const cap = (str: string, x: number, y: number, label?: string) => { const e = h('div', { class: 'caption', style: pos(x, y) }); e.append(withLabel(str, label)); root.append(e); gsap.set(e, { autoAlpha: 0 }); return e; };

  // ---------- the spine: one signal, ten plants ----------
  const sp = { p: 0, amp: 70, y: 600, dim: 1, spread: 0, anom: 0, gap: 66 };
  const traces = Array.from({ length: 10 }, (_, i) => s('path', { fill: 'none', stroke: i === 0 ? C.text1 : C.text2, 'stroke-width': i === 0 ? 3 : 2, 'stroke-linejoin': 'round' }));
  const head = s('circle', { r: 8, fill: C.accentLight });
  const headHalo = s('circle', { r: 20, fill: 'none', stroke: C.accentLight, 'stroke-opacity': 0.4, 'stroke-width': 2 });
  const spineG = s('g', {}, ...traces.slice(1).reverse(), traces[0], headHalo, head);
  svg.append(spineG);
  const X0 = 0, X1 = W;
  const render = () => {
    const ph = tl.time();
    const xe = X0 + (X1 - X0) * sp.p;
    for (let i = 0; i < 10; i++) {
      let d = '';
      const off = (i - 4.5) * sp.gap * sp.spread * (i === 0 ? 0 : 1) + (i === 0 ? 0 : 0);
      for (let x = X0; x <= xe + 0.1; x += 8) {
        const xn = x / W;
        let v = sig(0, xn, ph) * (1 - sp.spread) + sig(i, xn, ph) * sp.spread;
        if (i === 0) v += sp.anom * 1.5 * Math.exp(-(((xn - 0.64) / 0.016) ** 2)) - sp.anom * 0.9 * Math.exp(-(((xn - 0.665) / 0.016) ** 2));
        const yy = sp.y + off + v * sp.amp * (i === 0 ? 1 : 0.7);
        d += (d ? 'L' : 'M') + x.toFixed(1) + ',' + yy.toFixed(1);
      }
      traces[i].setAttribute('d', d || 'M0,0');
      traces[i].setAttribute('opacity', String(i === 0 ? sp.dim : sp.spread * 0.75 * sp.dim));
    }
    const hy = sp.y + sig(0, xe / W, ph) * sp.amp;
    for (const c of [head, headHalo]) { c.setAttribute('cx', String(xe)); c.setAttribute('cy', String(hy)); c.setAttribute('opacity', String(sp.p > 0 && sp.p < 0.999 ? sp.dim : 0)); }
  };
  // primary trace spreads to row 0 of the ten too: give trace 0 an offset when spread
  const render2 = () => { render(); if (sp.spread > 0) traces[0].setAttribute('transform', `translate(0 ${(-4.5) * sp.gap * sp.spread})`); else traces[0].removeAttribute('transform'); };
  tl.eventCallback('onUpdate', render2);
  const SP = (vars: any, at: number, dur: number, ease = 'std') => tl.to(sp, { ...vars, duration: dur, ease }, at);

  // ---------- 1 signal (0–5) ----------
  const s1 = shot('signal');
  const t1 = txt(s1.text, 128, 228);
  const c1 = cap(s1.caption, 128, 760, s1.label);
  tl.fromTo(sp, { p: 0 }, { p: 1, duration: 3.6, ease: 'prod' }, 0.2);
  reveal(tl, t1, 1.0);
  fade(tl, c1, 1.9);
  unreveal(tl, t1, 4.4); out(tl, c1, 4.4);

  // ---------- 2 title (5–11) ----------
  const s2 = shot('title');
  const t2 = txt(s2.text, 128, 300, 1300);
  t2.style.fontSize = '128px'; t2.style.fontWeight = '200'; t2.style.lineHeight = '1.02';
  const c2 = cap(s2.caption, 132, 610);
  SP({ dim: 0.35, amp: 46, y: 820 }, 4.6, 1.6);
  reveal(tl, t2, 5.3, 0.16, 1.2);
  fade(tl, c2, 6.6);
  sweep(tl, t2, 7.4, 1.5);
  unreveal(tl, t2, 10.3); out(tl, c2, 10.3);

  // ---------- 3 tension (11–17) ----------
  const s3 = shot('tension');
  const t3 = txt(s3.text, 128, 112);
  const c3 = cap(s3.caption, 128, 968, s3.label);
  SP({ dim: 1, amp: 34, y: 640, spread: 1, gap: 52 }, 10.6, 2.6);
  reveal(tl, t3, 11.3);
  fade(tl, c3, 12.6);
  unreveal(tl, t3, 16.4); out(tl, c3, 16.4);

  // ---------- 4 stake (17–23) ----------
  const s4 = shot('stake');
  const t4 = txt(s4.text, 128, 112);
  const c4 = cap(s4.caption, 128, 968, s4.label);
  SP({ spread: 0, amp: 64, y: 640 }, 16.4, 1.6);
  SP({ anom: 1 }, 18.4, 1.4, 'enter');
  const ax = W * 0.64;
  const ring = s('circle', { cx: ax + 20, cy: 650, r: 96, fill: 'none', stroke: C.accentLight, 'stroke-width': 2.5 });
  svg.append(ring);
  draw(tl, ring, 19.4, 0.8, 'prod');
  const chips = (s4.steps as string[]).map((t, i) => { const e = h('div', { class: 'caption', style: { ...pos(ax - 220 + i * 0, 760 + i * 52), color: i === 0 ? C.accentLight : C.text1 } }); e.textContent = (i ? '→ ' : '') + t; root.append(e); gsap.set(e, { autoAlpha: 0 }); return e; });
  chips.forEach((c, i) => { c.style.left = ax + 150 + 'px'; c.style.top = 380 + i * 52 + 'px'; });
  fade(tl, chips, 20.0, 0.45, 0.45);
  reveal(tl, t4, 17.3);
  fade(tl, c4, 18.6);
  unreveal(tl, t4, 22.4); out(tl, [c4, ...chips, ring], 22.4);

  // ---------- 5 complication (23–28): ten plants, flat mesh ----------
  const s5 = shot('complication');
  const t5 = txt(s5.text, 128, 112);
  const c5 = cap(s5.caption, 128, 968, s5.label);
  SP({ dim: 0, amp: 0 }, 22.6, 1.0, 'prod');
  const plants = plantRow(svg, 260, 700, 1400, 96);
  gsap.set(plants.tiles, { autoAlpha: 0 });
  const mesh = s('g', {});
  for (let i = 0; i < 10; i++) for (let j = i + 1; j < 10; j++) {
    const a = plants.cx[i], b = plants.cx[j], hgt = 40 + (b - a) * 0.28;
    mesh.append(s('path', { d: `M${a},700 C${a},${700 - hgt} ${b},${700 - hgt} ${b},700`, fill: 'none', stroke: C.neg, 'stroke-width': 1.6, 'stroke-opacity': 0.75 }));
  }
  svg.insertBefore(mesh, plants.g);
  fade(tl, plants.tiles, 23.0, 0.4, 0.05);
  draw(tl, Array.from(mesh.children), 23.6, 1.1, 'prod', 0.012);
  reveal(tl, t5, 23.1);
  fade(tl, c5, 23.8);
  unreveal(tl, t5, 27.9); out(tl, [c5, mesh], 27.9, 0.4);

  // ---------- 6 answer (28–36): shared foundation, local control ----------
  const s6 = shot('answer');
  const t6 = txt(s6.text, 128, 112);
  const dx0 = 600, dw = 1192;
  tl.to(plants.g, { x: 0, duration: 0.01 }, 27.9);
  // move plants into the diagram row: x range 600..1792, y 760
  const target = plantRow(svg, dx0, 800, dw, 88); gsap.set(target.tiles, { autoAlpha: 0 });
  tl.to(plants.tiles, { autoAlpha: 0, duration: 0.4, ease: 'prod' }, 28.1);
  fade(tl, target.tiles, 28.3, 0.4, 0.03, 0);
  const plat = s('rect', { x: dx0, y: 420, width: dw, height: 96, fill: C.layer2, stroke: C.accentLight, 'stroke-width': 2 });
  const dmz = target.cx.map(cx => s('rect', { x: cx - 30, y: 624, width: 60, height: 60, fill: 'none', stroke: C.accentLight, 'stroke-width': 2 }));
  const wires = target.cx.map(cx => s('path', { d: `M${cx},800 L${cx},684 M${cx},624 L${cx},516`, stroke: C.text3, 'stroke-width': 2, fill: 'none' }));
  svg.append(plat, ...dmz, ...wires);
  gsap.set(plat, { autoAlpha: 0 });
  const lab = (s6.parts as string[]).map((t, i) => { const e = h('div', { class: 'caption', style: { ...pos(128, [446, 636, 822][i], 440), whiteSpace: 'normal', fontSize: '28px', color: i === 1 ? C.accentLight : C.text1 } }); e.textContent = t; root.append(e); gsap.set(e, { autoAlpha: 0 }); return e; });
  tl.fromTo(plat, { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.6, ease: 'prod' }, 29.0);
  fade(tl, lab[2], 29.0);
  draw(tl, dmz, 29.8, 0.6, 'std', 0.05);
  fade(tl, lab[1], 30.0);
  fade(tl, lab[0], 29.4);
  draw(tl, wires, 30.6, 1.2, 'std', 0.04);
  reveal(tl, t6, 28.3);
  unreveal(tl, t6, 35.3); out(tl, [plat, ...dmz, ...wires, ...lab, ...target.tiles], 35.3, 0.5);

  // ---------- 7 tranches (36–45) and 8 payback (45–56): the line again ----------
  const s7 = shot('tranches'), s8 = shot('payback');
  const cg = s('g', {}); svg.append(cg); gsap.set(cg, { autoAlpha: 0 });
  const ch = cashChart(cg, { x: 200, y: 380, w: 1520, h: 500, cum: D.cum, ymin: -40, ymax: 110 });
  gsap.set([ch.zero, ch.zl, ...ch.yl, ch.axis], { autoAlpha: 0 });
  // spine flattens into the zero line
  SP({ dim: 1, amp: 0, y: ch.y0, p: 1 }, 35.4, 1.2, 'std');
  tl.set(sp, { p: 1 }, 35.4);
  tl.to(sp, { dim: 0, duration: 0.3 }, 36.7);
  tl.set(cg, { autoAlpha: 1 }, 36.5);
  tl.fromTo([ch.zero, ch.zl, ch.axis], { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.3 }, 36.6);
  fade(tl, ch.yl, 36.9, 0.4, 0.06);
  const t7 = txt(s7.text, 128, 112);
  reveal(tl, t7, 37.0);
  // tranche bars below the zero line in 2027, 2028, 2029
  const bw = 120;
  const bars = D.invest_year.map((v: number, i: number) => s('rect', { x: ch.x(i + 0.5) - bw / 2, y: ch.y0, width: bw, height: ch.y(-v) - ch.y0, fill: C.negDeep }));
  const bl = D.invest_year.map((_: number, i: number) => s('text', { x: ch.x(i + 0.5), y: ch.y(-D.invest_year[i]) + 44, class: 'big-label', 'text-anchor': 'middle', text: '' }));
  const gl = (s7.bars as string[]).map((t, i) => s('text', { x: ch.x(i + 0.5), y: ch.y0 - 30, class: 'chart-label', 'text-anchor': 'middle', text: t }));
  const gates = [1, 2].map(i => gateGlyph(ch.x(i), ch.y0 - 110, 54));
  cg.append(...bars, ...bl, ...gl, ...gates.map(g => g.g));
  gsap.set([...gl, ...bl, ...gates.map(g => g.g)], { autoAlpha: 0 });
  [0, 1, 2].forEach(i => {
    const at = 38.6 + i * 1.7;
    if (i > 0) { fade(tl, gates[i - 1].g, at - 0.5, 0.3, 0, 0); gates[i - 1].open(tl, at - 0.15); }
    springBar(tl, bars[i], at, '50% 0%');
    fade(tl, gl[i], at - 0.2, 0.4, 0, 8);
    fade(tl, bl[i], at + 0.1, 0.3, 0, 0);
    countUp(tl, bl[i], D.invest_year[i], v => fm(v), at + 0.1, 1.1);
  });
  unreveal(tl, t7, 44.2);
  // bars recede, the curve draws
  tl.to(bars, { autoAlpha: 0.14, duration: 0.6, ease: 'prod' }, 44.6);
  tl.to(bl, { autoAlpha: 0, duration: 0.4, ease: 'prod' }, 44.6);
  tl.to(gl, { autoAlpha: 0, duration: 0.4 }, 44.6);
  tl.to(gates.map(g => g.g), { autoAlpha: 0, duration: 0.4 }, 44.6);
  const R0 = 45.2, RD = 6.4;
  ch.reveal(tl, R0, RD, 0, 1, 'none');
  // batch events light up as the head passes
  const ev = [[0.625, s8.events[0]], [1.5, s8.events[1]], [2.5, s8.events[2]]] as [number, string][];
  ev.forEach(([yr, name], i) => {
    const px = ch.x(yr);
    const dot = s('circle', { cx: px, cy: ch.y0, r: 9, fill: C.accentLight });
    const tx = s('text', { x: px, y: ch.y0 - 34 - (i % 2) * 0, class: 'chart-label', 'text-anchor': 'middle', text: name });
    cg.append(dot, tx);
    gsap.set([dot, tx], { autoAlpha: 0 });
    const at = ch.tAt(px, R0, RD);
    tl.fromTo(dot, { autoAlpha: 0, scale: 0, transformOrigin: '50% 50%' }, { autoAlpha: 1, scale: 1, duration: 0.35, ease: 'back.out(2)' }, at);
    fade(tl, tx, at, 0.35, 0, 8);
  });
  // deepest point label
  const dpx = ch.x(2), dpy = ch.y(D.cum[1]);
  const deep = s('text', { x: dpx + 26, y: dpy + 52, class: 'chart-label', text: T(s8.deepest) });
  cg.append(deep); gsap.set(deep, { autoAlpha: 0 });
  fade(tl, deep, ch.tAt(dpx, R0, RD), 0.4, 0, 8);
  // payback marker
  const cx = ch.cross;
  const pm = s('g', {});
  const pline = s('line', { x1: cx, x2: cx, y1: ch.y0, y2: ch.y0 - 250, stroke: C.text1, 'stroke-width': 2 });
  const pdot = s('circle', { cx, cy: ch.y0, r: 13, fill: C.text1 });
  const plabel = s('text', { x: cx - 20, y: ch.y0 - 226, class: 'chart-label', 'text-anchor': 'end', style: `fill:${C.text1}`, text: 'Payback' });
  pm.append(pline, pdot, plabel); cg.append(pm);
  gsap.set(plabel, { autoAlpha: 0 });
  const tCross = ch.tAt(cx, R0, RD);
  gsap.set([pline, pdot], { autoAlpha: 0 });
  tl.fromTo(pdot, { autoAlpha: 0, scale: 0, transformOrigin: '50% 50%' }, { autoAlpha: 1, scale: 1, duration: 0.8, ease: 'back.out(2.2)' }, tCross);
  tl.fromTo(pline, { autoAlpha: 1, drawSVG: '0%' }, { drawSVG: '100%', duration: 0.6, ease: 'enter' }, tCross + 0.1);
  fade(tl, plabel, tCross + 0.3, 0.4, 0, 6);
  const t8 = txt(s8.text, 128, 112);
  reveal(tl, t8, tCross + 0.1);
  sweep(tl, t8, tCross + 1.6, 1.4);
  const c8 = cap(s8.caption, 128, 1000, s8.label);
  fade(tl, c8, 45.6);
  const endL = s('text', { x: ch.x(5) - 10, y: ch.y(D.cum[4]) - 30, class: 'big-label', 'text-anchor': 'end', text: T(s8.end) });
  cg.append(endL); gsap.set(endL, { autoAlpha: 0 });
  fade(tl, endL, R0 + RD - 0.1, 0.5, 0, 8);
  unreveal(tl, t8, 55.4);

  // ---------- 9 value (56–61): the condition behind the curve ----------
  const s9 = shot('value');
  const t9 = txt(s9.text, 128, 112);
  const c9 = h('div', { class: 'caption', style: { ...pos(128, 262), fontSize: '34px', color: C.text1 } });
  c9.append(withLabel(s9.callout, s9.label)); root.append(c9); gsap.set(c9, { autoAlpha: 0 });
  reveal(tl, t9, 56.2);
  fade(tl, c9, 57.0);
  unreveal(tl, t9, 60.4); out(tl, [c9, cg, c8], 60.4, 0.5);

  // ---------- 10 baseline (61–67): an OT-DMZ in every plant ----------
  const s10 = shot('baseline');
  const t10 = txt(s10.text, 128, 112);
  const c10 = cap(s10.caption, 128, 968);
  const row = plantRow(svg, 260, 800, 1400, 88);
  gsap.set(row.tiles, { autoAlpha: 0 });
  const shields = row.cx.map(cx => s('rect', { x: cx - 60, y: 800 - 16, width: 120, height: 120, fill: 'none', stroke: C.accentLight, 'stroke-width': 2.5 }));
  svg.append(...shields);
  // the risk matrix in miniature: risk 1 (cyber attack via the IT/OT boundary) moves from high/high to low/medium
  const mL = ['low', 'medium', 'high'], mx = 1320, my = 400, mw = 150, mh = 100;
  const mX = (l: string) => mx + mL.indexOf(l) * mw, mY = (im: string) => my + (2 - mL.indexOf(im)) * mh;
  const mHeat = (l: string, im: string) => { const sc = mL.indexOf(l) + mL.indexOf(im); return sc >= 4 ? C.neg : sc === 3 ? C.warn : sc === 2 ? C.accentMid : C.pos; };
  const mCells: SVGElement[] = [];
  for (const im of mL) for (const l of mL) mCells.push(s('rect', { x: mX(l) + 2, y: mY(im) + 2, width: mw - 4, height: mh - 4, fill: mHeat(l, im), 'fill-opacity': 0.13, stroke: C.layer3, 'stroke-width': 1 }));
  const mAx = [
    s('text', { x: mx, y: my - 18, class: 'chart-label', style: `fill:${C.text1}`, text: 'Impact ↑' }),
    s('text', { x: mx + 3 * mw, y: my + 3 * mh + 38, class: 'chart-label', 'text-anchor': 'end', style: `fill:${C.text1}`, text: 'Likelihood →' }),
  ];
  const [l0, i0] = ['high', 'high'], [l1, i1] = ['low', 'medium'];
  const r1 = s('g', {}, s('circle', { cx: 0, cy: 0, r: 30, fill: C.neg }), s('text', { x: 0, y: 10, 'text-anchor': 'middle', style: `font:500 28px 'Plex Mono',monospace;fill:#0b0b0b`, text: '1' }));
  svg.append(...mCells, ...mAx, r1);
  gsap.set([...mCells, ...mAx, r1], { autoAlpha: 0 });
  gsap.set(r1, { x: mX(l0) + mw / 2, y: mY(i0) + mh / 2 });
  fade(tl, row.tiles, 61.2, 0.4, 0.04, 0);
  reveal(tl, t10, 61.4);
  draw(tl, shields, 62.4, 0.7, 'std', 0.18);
  tl.fromTo([...mCells, ...mAx], { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.4, stagger: 0.02 }, 62.6);
  tl.fromTo(r1, { autoAlpha: 0, scale: 0, transformOrigin: '50% 50%' }, { autoAlpha: 1, scale: 1, duration: 0.5, ease: 'back.out(2)' }, 63.1);
  tl.fromTo(r1, { x: mX(l0) + mw / 2, y: mY(i0) + mh / 2 }, { x: mX(l1) + mw / 2, y: mY(i1) + mh / 2, duration: 1.2, ease: 'std', immediateRender: false }, 64.6);
  tl.fromTo(r1.firstChild as SVGElement, { attr: { fill: C.neg } }, { attr: { fill: mHeat(l1, i1) }, duration: 0.6, immediateRender: false }, 65.2);
  fade(tl, c10, 63.6);
  unreveal(tl, t10, 66.4); out(tl, [c10, ...shields, ...mCells, ...mAx, r1], 66.4);

  // ---------- 11 governance (67–73) ----------
  const s11 = shot('governance');
  const t11 = txt(s11.text, 128, 112);
  const parts = s11.parts as string[];
  const inY = [520, 640, 760];
  const ins = inY.map((y, i) => { const e = h('div', { class: 'caption', style: { ...pos(260, y - 20), fontSize: '34px', color: C.text1 } }); e.textContent = parts[i]; root.append(e); gsap.set(e, { autoAlpha: 0 }); return e; });
  const gx = 1000, gy = 640;
  const flows = inY.map(y => s('path', { d: `M520,${y} C760,${y} 820,${gy} ${gx - 30},${gy}`, fill: 'none', stroke: C.text3, 'stroke-width': 2 }));
  const gate = gateGlyph(gx, gy, 120);
  const gateL = s('text', { x: gx, y: gy + 110, class: 'chart-label', 'text-anchor': 'middle', text: parts[3] });
  const fwd = s('path', { d: `M${gx + 40},${gy} L1500,${gy}`, fill: 'none', stroke: C.accentLight, 'stroke-width': 3 });
  svg.append(...flows, gate.g, gateL, fwd);
  gsap.set([gate.g, gateL], { autoAlpha: 0 });
  const veto = h('div', { class: 'tile', style: pos(1240, 720, 552) }, h('div', { class: 'l', style: { marginTop: '0', color: C.text1, fontSize: '34px' } }, parts[4]));
  root.append(veto); gsap.set(veto, { autoAlpha: 0 });
  tl.to(row.tiles, { autoAlpha: 0, duration: 0.4 }, 66.6);
  reveal(tl, t11, 67.3);
  fade(tl, ins, 67.6, 0.4, 0.15);
  draw(tl, flows, 68.1, 0.9, 'std', 0.1);
  fade(tl, [gate.g, gateL], 68.8, 0.3, 0, 0);
  gate.open(tl, 69.4);
  draw(tl, fwd, 69.5, 0.6, 'std');
  fade(tl, veto, 70.0);
  unreveal(tl, t11, 72.4); out(tl, [...ins, ...flows, gate.g, gateL, fwd, veto], 72.4);

  // ---------- 12 people (73–78) ----------
  const s12 = shot('people');
  const t12 = txt(s12.text, 128, 112);
  const c12 = cap(s12.caption, 128, 968);
  const prow = plantRow(svg, 260, 780, 1400, 88);
  gsap.set(prow.tiles, { autoAlpha: 0 });
  const hub = s('rect', { x: 960 - 140, y: 470, width: 280, height: 72, fill: C.layer2, stroke: C.accentLight, 'stroke-width': 2 });
  const hubT = s('text', { x: 960, y: 516, class: 'chart-label', 'text-anchor': 'middle', style: `fill:${C.text1}`, text: 'Central team' });
  const links = prow.cx.map(cx => s('path', { d: `M960,542 C960,660 ${cx},660 ${cx},780`, fill: 'none', stroke: C.text3, 'stroke-width': 1.6 }));
  const champs = prow.cx.map(cx => s('circle', { cx, cy: 824, r: 12, fill: C.accentLight }));
  svg.append(hub, hubT, ...links, ...champs);
  gsap.set([hub, hubT, ...champs], { autoAlpha: 0 });
  reveal(tl, t12, 73.3);
  fade(tl, prow.tiles, 73.4, 0.4, 0.03, 0);
  fade(tl, [hub, hubT], 73.8, 0.5, 0.1, 0);
  draw(tl, links, 74.4, 0.8, 'std', 0.04);
  tl.fromTo(champs, { autoAlpha: 0, scale: 0, transformOrigin: '50% 50%' }, { autoAlpha: 1, scale: 1, duration: 0.35, ease: 'prod', stagger: 0.06 }, 75.0);
  fade(tl, c12, 75.4);
  unreveal(tl, t12, 77.4); out(tl, [c12, hub, hubT, ...links, ...champs, ...prow.tiles], 77.4);

  // ---------- 13 the ask (78–90): five decisions spring up and hold ----------
  const s13 = shot('ask');
  const t13 = txt(s13.text, 128, 112);
  const cw = 312, gap = 26;
  const cards = DEC.map((d, i) => {
    const e = h('div', { class: 'card', style: pos(128 + i * (cw + gap), 440, cw, 190) }, h('div', { class: 'n', text: String(i + 1) }), h('div', { class: 'k', text: d.title, style: { fontSize: '46px', fontWeight: '300', marginTop: '36px' } }));
    root.append(e); gsap.set(e, { autoAlpha: 0 }); return e;
  });
  const c13 = cap(s13.caption, 128, 720);
  c13.style.fontSize = '34px'; c13.style.color = C.text1;
  reveal(tl, t13, 78.4);
  spring(tl, cards, 79.6, 0.55, 1.0);
  fade(tl, c13, 83.4);
  tl.set({}, {}, 90);


  // ---------- inserted after the title: everything from 10.5 s on moves 12 s later ----------
  tl.shiftChildren(12, false, 10.5);

  // ---------- 3a market (11–16): the turning point, rivals not waiting (scenario, fictional case) ----------
  const sm = shot('market');
  SP({ dim: 0 }, 10.6, 0.6, 'prod');
  const tmA = txt(sm.text, 128, 112), tmB = txt(sm.text2, 128, 112);
  const cm = cap(sm.caption, 128, 968, sm.label); cm.style.fontSize = '30px';
  const curve = (x0: number, x1: number, yTop: number, yLow: number, xLow: number, yEnd: number) =>
    `M${x0},${yTop} C${x0 + (xLow - x0) * 0.5},${yTop} ${xLow - (xLow - x0) * 0.35},${yLow} ${xLow},${yLow} S${x1 - (x1 - xLow) * 0.4},${yEnd} ${x1},${yEnd}`;
  const ours = s('path', { d: curve(200, 1720, 600, 820, 1000, 560), fill: 'none', stroke: C.accentLight, 'stroke-width': 4 });
  const rivals = [0, 1, 2].map(i => s('path', { d: curve(1000 - i * 40, 1720, 820 - i * 6, 820 - i * 6, 1000 - i * 40, 470 - i * 60), fill: 'none', stroke: C.neg, 'stroke-width': 2.5, 'stroke-dasharray': '10 8', 'stroke-opacity': 0.85 }));
  const nowL = s('line', { x1: 1000, x2: 1000, y1: 420, y2: 860, stroke: C.text3, 'stroke-width': 2, 'stroke-dasharray': '4 6' });
  const nowT = s('text', { x: 1016, y: 440, class: 'chart-label', style: `fill:${C.text1}`, text: 'Now' });
  const ourT = s('text', { x: 1730, y: 566, class: 'chart-label', style: `fill:${C.accentLight}`, text: 'Buderus' });
  const rivT = s('text', { x: 1730, y: 356, class: 'chart-label', style: `fill:${C.neg}`, text: 'Rivals' });
  svg.append(nowL, ours, ...rivals, nowT, ourT, rivT);
  gsap.set([nowL, nowT, ourT, rivT], { autoAlpha: 0 });
  tl.fromTo(ours, { drawSVG: '0% 0%' }, { drawSVG: '0% 64%', duration: 1.4, ease: 'prod' }, 11.0);
  reveal(tl, tmA, 11.1);
  fade(tl, [nowL, nowT], 12.0, 0.4, 0.1, 0);
  draw(tl, rivals, 12.5, 1.1, 'enter', 0.15);
  fade(tl, rivT, 13.2, 0.4, 0, 0);
  unreveal(tl, tmA, 13.3);
  reveal(tl, tmB, 13.7);
  fade(tl, cm, 14.1);
  tl.to(ours, { drawSVG: '0% 100%', duration: 0.9, ease: 'std' }, 14.4);
  fade(tl, ourT, 15.0, 0.3, 0, 0);
  unreveal(tl, tmB, 15.5); out(tl, [cm, ours, ...rivals, nowL, nowT, ourT, rivT], 15.5);

  // ---------- 3b pitch (16–23): four innovations, one reason: lower cost to serve ----------
  const sq = shot('pitch');
  const tq = txt(sq.text, 128, 112, 1500); tq.style.fontSize = '80px';
  const qcards = (sq.parts as string[][]).map(([name, why], i) => {
    const e = h('div', { style: { ...pos(128 + i * 416, 470, 384, 230), position: 'absolute', borderTop: `4px solid ${[C.accentMid, C.viz2, C.viz1, C.viz3][i]}`, background: C.layer1, padding: '24px 26px', boxSizing: 'border-box' } },
      h('div', { text: name, style: { fontSize: '38px', fontWeight: '400', color: C.text1, lineHeight: '1.15' } }),
      h('div', { text: why, style: { fontSize: '30px', color: C.accentLight, marginTop: '18px', lineHeight: '1.2' } }));
    root.append(e); gsap.set(e, { autoAlpha: 0 }); return e;
  });
  const cq = cap(sq.caption, 128, 800, sq.label); cq.style.fontSize = '36px'; cq.style.color = C.text1;
  reveal(tl, tq, 16.2);
  spring(tl, qcards, 17.3, 0.35, 0.8);
  fade(tl, cq, 19.4);
  unreveal(tl, tq, 22.4); out(tl, [cq, ...qcards], 22.4);

  // ---------- condensed playback: each shot's authored span is replayed in its new, shorter duration ----------
  const AUTH = [0, 5, 11, 16, 23, 29, 35, 40, 48, 57, 68, 73, 79, 85, 90, 102];   // authoring clock, shot boundaries
  const shots = K.film.shots as any[];
  const outer = gsap.timeline({ paused: true });
  shots.forEach((x, i) => outer.fromTo(tl, { time: AUTH[i] }, { time: AUTH[i + 1], duration: x.dur, ease: 'none', immediateRender: i === 0 }, x.start));
  const starts = shots.map(x => x.start), ends = shots.map(x => x.start + x.dur);
  tl.time(0); render2();
  return { tl: outer, starts, ends, auto: true, notes: 'The film runs by itself for ' + K.film.seconds + ' seconds. Press → after the five decisions to start the keynote.' };
}
