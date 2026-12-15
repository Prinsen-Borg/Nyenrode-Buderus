// Keynote: the ten board-deck conclusions, re-staged with animated builds.
import risksData from './data/risks.json';
import { gsap, h, s, D, K, DEC, T, C, pos, withLabel, reveal, countUp, draw, spring, springBar, fade, fm, rng } from './lib';
import { cashChart, gateGlyph, plantRow } from './charts';
import { Steps } from './engine';
import type { Built } from './engine';

type TL = gsap.core.Timeline;
const FOOT = 'Buderus · CIO Point of View · Executive Board, 16 December 2026';

export function frame(root: HTMLElement, kicker: string, headline: string, right: string, width = 1600) {
  const k = h('div', { class: 'kicker', text: kicker });
  const hd = h('div', { class: 'headline', style: { width: width + 'px' } });
  hd.textContent = T(headline);
  const f = h('div', { class: 'foot' }, h('span', { text: FOOT }), h('span', { text: right }));
  const svg = s('svg', { width: 1920, height: 1080, viewBox: '0 0 1920 1080', class: 'layer' });
  root.append(svg, k, hd, f);
  return { k, hd, f, svg };
}
/** first build of every slide: kicker and footer fade, headline lines rise */
function opening(tl: TL, fr: ReturnType<typeof frame>, t: number) {
  fade(tl, [fr.k, fr.f], t, 0.4, 0, 0);
  return reveal(tl, fr.hd, t + 0.1);
}
const el = (cls: string, x: number, y: number, w?: number, hh?: number) => h('div', { class: cls, style: pos(x, y, w, hh) });
function item(root: HTMLElement, x: number, y: number, w: number, k: string, t: string, label?: string) {
  const e = el('item', x, y, w); e.style.position = 'absolute';
  e.append(h('div', { class: 'k', text: T(k) }), h('div', { class: 't' }, withLabel(t, label)));
  root.append(e); gsap.set(e, { autoAlpha: 0 }); return e;
}
function signalPath(x0: number, x1: number, y: number, amp: number, seed = 3) {
  const r = rng(seed); const tab = Array.from({ length: 300 }, () => r() * 2 - 1);
  let d = '';
  for (let x = x0, i = 0; x <= x1; x += 8, i++) {
    const xn = (x - x0) / 1920;
    const v = 0.5 * Math.sin(2 * Math.PI * xn * 3.1) + 0.22 * Math.sin(2 * Math.PI * xn * 7.7 + 1.3) + 0.25 * (tab[i % 300] + tab[(i + 1) % 300]) / 2;
    d += (d ? 'L' : 'M') + x + ',' + (y + v * amp).toFixed(1);
  }
  return d;
}

const SL = () => K.keynote.slides as any[];
const n10 = (n: number) => `${n} / 10`;

// ---------------- 1 Situation ----------------
function s1(root: HTMLElement): Built {
  const c = SL()[0], st = new Steps(), tl = st.tl, fr = frame(root, c.section, c.headline, n10(1));
  const tr = s('path', { d: signalPath(0, 1920, 900, 40), fill: 'none', stroke: C.text3, 'stroke-width': 2 });
  fr.svg.append(tr);
  const its = c.items.map((it: any, i: number) => item(root, 128 + i * 424, 500, 392, it.k, it.t, it.label));
  st.step(t => { const e = opening(tl, fr, t); draw(tl, tr, t + 0.2, 2.2, 'prod'); return e; });
  its.forEach((e: HTMLElement) => st.step(t => fade(tl, e, t, 0.6, 0, 18)));
  return st.done(c.notes);
}

// ---------------- 2 Management summary ----------------
function s2(root: HTMLElement): Built {
  const c = SL()[1], st = new Steps(), tl = st.tl, fr = frame(root, c.section, c.headline, n10(2));
  const vals = [D.invest_total, D.full_runrate, D.payback, D.structure.lines];
  const fmts = [(v: number) => fm(v), (v: number) => fm(v), (v: number) => v.toFixed(1) + ' years', (v: number) => Math.round(v) + ' lines'];
  const tiles = c.kpis.map((k: any, i: number) => {
    const e = el('tile', 128 + i * 424, 410, 392, 280);
    e.append(h('div', { class: 'v', style: { fontSize: '54px' } }), h('div', { class: 'l' }, withLabel(k.l, k.label)));
    root.append(e); gsap.set(e, { autoAlpha: 0 }); return e;
  });
  const lbl = h('div', { class: 'caption', style: pos(128, 726), text: 'Five decisions we ask today' });
  const chips = DEC.map((d, i) => { const e = h('div', { class: 'card', style: pos(128 + i * 339, 780, 315, 150) }, h('div', { class: 'n', text: String(i + 1) }), h('div', { class: 'k', text: d.title, style: { marginTop: '4px' } })); root.append(e); gsap.set(e, { autoAlpha: 0 }); return e; });
  root.append(lbl); gsap.set(lbl, { autoAlpha: 0 });
  st.step(t => opening(tl, fr, t));
  st.step(t => { spring(tl, tiles, t, 0.12); tiles.forEach((e: HTMLElement, i: number) => countUp(tl, e.querySelector('.v')!, vals[i], fmts[i], t + 0.1 + i * 0.12, 1.3)); return t + 1.8; });
  st.step(t => { fade(tl, lbl, t); return spring(tl, chips, t + 0.1, 0.12) + 0.5; });
  return st.done(T(c.notes));
}

// ---------------- 3 Business case ----------------
function s3(root: HTMLElement): Built {
  const c = SL()[2], st = new Steps(), tl = st.tl, fr = frame(root, c.section, c.headline, n10(3));
  const g = s('g', {}); fr.svg.append(g);
  const ch = cashChart(g, { x: 200, y: 470, w: 1040, h: 440, cum: D.cum, ymin: -40, ymax: 110 });
  const bw = 90;
  const bars = D.invest_year.map((v: number, i: number) => s('rect', { x: ch.x(i + 0.5) - bw / 2, y: ch.y0, width: bw, height: ch.y(-v) - ch.y0, fill: C.negDeep, opacity: 0.85 }));
  const bl = D.invest_year.map((v: number, i: number) => s('text', { x: ch.x(i + 0.5), y: ch.y0 - 22, class: 'chart-label', 'text-anchor': 'middle', text: fm(v) }));
  g.insertBefore(s('g', {}, ...bars, ...bl), g.firstChild!.nextSibling);
  gsap.set([ch.head, ch.halo], { autoAlpha: 0 });
  const cx = ch.cross;
  const pline = s('line', { x1: cx, x2: cx, y1: ch.y0, y2: ch.y0 - 190, stroke: C.text1, 'stroke-width': 2 });
  const pdot = s('circle', { cx, cy: ch.y0, r: 11, fill: C.text1 });
  const plabel = s('text', { x: cx - 18, y: ch.y0 - 200, class: 'big-label', 'text-anchor': 'end', style: 'font-size:48px', text: '' });
  const deep = s('text', { x: ch.x(2) + 20, y: ch.y(D.cum[1]) + 44, class: 'chart-label', text: fm(D.cum[1]) });
  const endL = s('text', { x: ch.x(5) - 8, y: ch.y(D.cum[4]) - 24, class: 'chart-label', 'text-anchor': 'end', style: `fill:${C.text1}`, text: fm(D.cum[4]) });
  g.append(pline, pdot, plabel, deep, endL);
  gsap.set([pline, pdot, plabel, deep, endL], { autoAlpha: 0 });
  const cap3 = h('div', { class: 'caption', style: pos(128, 404) });
  cap3.append(withLabel(T(c.chart_caption), 'assumption')); root.append(cap3); gsap.set(cap3, { autoAlpha: 0 });
  const npvN = h('div', { class: 'caption', style: { ...pos(1370, 900), color: C.text1 } });
  npvN.append(withLabel(T(c.npv_note), 'assumption')); root.append(npvN); gsap.set(npvN, { autoAlpha: 0 });
  // sellable share -> payback
  const sens = [[0.6, D.sensitivity.find((x: any) => x.key === 'basis').payback], [0.25, D.sensitivity.find((x: any) => x.key === 'verkoopbaar_25').payback], [0, null]] as [number, number | null][];
  const sx = 1370, sw = 420, maxY = 8;
  const sh = h('div', { class: 'caption', style: { ...pos(sx, 470), whiteSpace: 'normal', width: '422px', fontSize: '26px' } });
  sh.textContent = 'Sellable share of extra output → payback';
  root.append(sh); gsap.set(sh, { autoAlpha: 0 });
  const rows = sens.map(([share, pb], i) => {
    const y = 600 + i * 110;
    const lab = s('text', { x: sx, y: y - 14, class: 'chart-label', text: Math.round(share * 100) + '% sold' });
    const bar = s('rect', { x: sx, y, width: (pb ?? maxY) / maxY * sw, height: 36, fill: i === 0 ? C.accentMid : C.layer3 });
    const val = s('text', { x: sx + (pb ?? maxY) / maxY * sw + 14, y: y + 30, class: 'ax-strong', 'text-anchor': (pb ?? maxY) / maxY > 0.7 ? 'end' : 'start', text: pb == null ? '> 8 years' : pb.toFixed(1) + ' years' });
    if ((pb ?? maxY) / maxY > 0.7) val.setAttribute('x', String(sx + (pb ?? maxY) / maxY * sw - 14));
    fr.svg.append(lab, bar, val);
    gsap.set([lab, val], { autoAlpha: 0 });
    return { lab, bar, val };
  });
  st.step(t => { const e = opening(tl, fr, t); springBar(tl, bars, t + 0.6, '50% 0%', 0.15); fade(tl, bl, t + 0.8, 0.4, 0.15, 6); fade(tl, cap3, t + 1.0, 0.4, 0, 6); return Math.max(e, t + 1.6); });
  st.step(t => { tl.to(bars, { autoAlpha: 0.22, duration: 0.5 }, t); tl.to(bl, { autoAlpha: 0, duration: 0.4 }, t); const e = ch.reveal(tl, t + 0.2, 3.2, 0, 1, 'none'); fade(tl, deep, ch.tAt(ch.x(2), t + 0.2, 3.2), 0.4, 0, 6); fade(tl, endL, e - 0.2, 0.4, 0, 6); return e + 0.3; });
  st.step(t => { tl.fromTo(pdot, { autoAlpha: 0, scale: 0, transformOrigin: '50% 50%' }, { autoAlpha: 1, scale: 1, duration: 0.8, ease: 'back.out(2.2)' }, t); tl.fromTo(pline, { autoAlpha: 1, drawSVG: '0%' }, { drawSVG: '100%', duration: 0.6, ease: 'enter' }, t + 0.1); fade(tl, plabel, t + 0.2, 0.3, 0, 0); return countUp(tl, plabel, D.payback, v => v.toFixed(1) + ' years', t + 0.2, 1.3); });
  st.step(t => { fade(tl, sh, t, 0.4, 0, 6); rows.forEach((r, i) => { springBar(tl, r.bar, t + 0.2 + i * 0.25, '0% 50%', 0, 0.8); tl.fromTo(r.bar, { scaleY: 1 }, { scaleY: 1 }, t); tl.fromTo(r.bar, { scaleX: 0, transformOrigin: '0% 50%' }, { scaleX: 1, duration: 0.8, ease: 'back.out(1.3)' }, t + 0.2 + i * 0.25); fade(tl, [r.lab, r.val], t + 0.4 + i * 0.25, 0.4, 0, 6); }); fade(tl, npvN, t + 1.2, 0.4, 0, 6); return t + 1.8; });
  return st.done(T(c.notes));
}

// ---------------- 4 Use cases: value build-up ----------------
function s4(root: HTMLElement): Built {
  const c = SL()[3], st = new Steps(), tl = st.tl, fr = frame(root, c.section, c.headline, n10(4));
  const uc = D.usecases as { name: string; value: number }[];
  const X0 = 128, Wd = 1080, Y0 = 840, Ht = 320, max = D.full_runrate;
  const colW = Wd / (uc.length + 1), bw = colW - 40;
  const y = (v: number) => Y0 - v / max * Ht;
  let acc = 0;
  const pal = [C.accentMid, C.viz2, C.viz1, C.viz3];
  const segs = uc.map((u, i) => {
    const x = X0 + i * colW + 20;
    const r = s('rect', { x, y: y(acc + u.value), width: bw, height: y(acc) - y(acc + u.value), fill: pal[i] });
    const v = s('text', { x: x + bw / 2, y: y(acc + u.value) - 16, class: 'ax-strong', 'text-anchor': 'middle', text: '' });
    const lab = h('div', { class: 'caption', style: { ...pos(x - 6, Y0 + 14, bw + 12), whiteSpace: 'normal', fontSize: '24px', lineHeight: '1.25', textAlign: 'center' } });
    lab.append(h('div', { text: u.name }), h('div', { text: (c.why || [])[i] || '', style: { color: C.accentLight, fontSize: '24px', marginTop: '6px' } })); root.append(lab); gsap.set(lab, { autoAlpha: 0 });
    acc += u.value;
    fr.svg.append(r, v);
    return { r, v, lab, value: u.value };
  });
  const tx = X0 + uc.length * colW + 20;
  const tot = s('rect', { x: tx, y: y(max), width: bw, height: y(0) - y(max), fill: C.pos });
  const totV = s('text', { x: tx + bw / 2, y: y(max) - 16, class: 'ax-strong', 'text-anchor': 'middle', text: '' });
  const totL = h('div', { class: 'caption', style: { ...pos(tx - 6, Y0 + 14, bw + 12), whiteSpace: 'normal', fontSize: '24px', textAlign: 'center' } });
  totL.textContent = 'Total, €m a year'; root.append(totL); gsap.set(totL, { autoAlpha: 0 });
  const base = s('line', { x1: X0, x2: X0 + Wd, y1: Y0, y2: Y0, stroke: C.text3, 'stroke-width': 2 });
  const note = h('div', { class: 'caption', style: pos(128, 452) }); note.append(withLabel('Benefits per year at full rollout', 'assumption')); root.append(note); gsap.set(note, { autoAlpha: 0 });
  fr.svg.append(base, tot, totV);
  const ox = h('div', { style: { ...pos(128, 368, 1664), position: 'absolute', fontSize: '26px', lineHeight: '1.3', color: C.text2 } }); ox.textContent = c.oee_explain; root.append(ox); gsap.set(ox, { autoAlpha: 0 });
  const tH = h('div', { class: 'caption', style: pos(1360, 470), text: 'Gartner trends 2026 · our top 3' }); root.append(tH); gsap.set(tH, { autoAlpha: 0 });
  const trends = c.trends.map((t: string, i: number) => { const e = h('div', { class: 'item', style: { ...pos(1360, 540 + i * 130, 432), position: 'absolute' } }, h('div', { class: 'k', text: String(i + 1) }), h('div', { class: 't', text: t })); root.append(e); gsap.set(e, { autoAlpha: 0 }); return e; });
  st.step(t => { const e = opening(tl, fr, t); fade(tl, [base, note, ox], t + 0.5, 0.4, 0.1, 0); return e; });
  st.step(t => {
    segs.forEach((g, i) => { const at = t + i * 0.45; springBar(tl, g.r, at, '50% 100%', 0, 0.8); countUp(tl, g.v, g.value, v => v.toFixed(1), at + 0.1, 0.9); fade(tl, g.lab, at, 0.4, 0, 6); });
    const at = t + segs.length * 0.45 + 0.2; springBar(tl, tot, at, '50% 100%', 0, 0.9); fade(tl, totL, at, 0.4, 0, 6);
    return countUp(tl, totV, max, v => v.toFixed(1), at + 0.1, 1.1);
  });
  st.step(t => { fade(tl, tH, t); return fade(tl, trends, t + 0.15, 0.5, 0.18, 14) + 0.4; });
  return st.done(T(c.notes));
}

// ---------------- 5 Governance ----------------
function s5(root: HTMLElement): Built {
  const c = SL()[4], st = new Steps(), tl = st.tl, fr = frame(root, c.section, c.headline, n10(5));
  const inY = [470, 600, 730];
  const ins = c.gate.map((g: any, i: number) => { const e = el('card', 128, inY[i], 360, 122); e.style.borderTopColor = C.layer3; e.style.padding = '20px 28px'; e.append(h('div', { class: 'k', text: g.k, style: { marginTop: '0', fontSize: '34px' } }), h('div', { class: 'n', text: g.t, style: { color: C.text2, marginTop: '4px' } })); root.append(e); gsap.set(e, { autoAlpha: 0 }); return e; });
  const gx = 640, gy = 652;
  const flows = inY.map(y => s('path', { d: `M488,${y + 52} C570,${y + 52} 570,${gy} ${gx - 22},${gy}`, fill: 'none', stroke: C.text3, 'stroke-width': 2 }));
  const gate = gateGlyph(gx, gy, 110);
  const route = c.route.map((r: string, i: number) => { const e = el('card', 720 + i * 400, 584, 360, 136); e.style.padding = '22px 28px'; e.append(h('div', { class: 'k', text: r, style: { marginTop: '0', fontSize: '32px', lineHeight: '1.3' } })); root.append(e); gsap.set(e, { autoAlpha: 0 }); return e; });
  const arrows = [s('path', { d: `M${gx + 22},${gy} L716,${gy}`, stroke: C.accentLight, 'stroke-width': 3, fill: 'none' }), s('path', { d: `M1084,${gy} L1116,${gy}`, stroke: C.accentLight, 'stroke-width': 3, fill: 'none' })];
  const outs = c.outcomes.map((o: string, i: number) => { const e = h('div', { class: 'caption', style: { ...pos(1560, 488 + i * 62), fontSize: '30px', color: C.text1 } }); e.textContent = o; root.append(e); gsap.set(e, { autoAlpha: 0 }); return e; });
  const fan = c.outcomes.map((_: string, i: number) => s('path', { d: `M1480,${gy} C1515,${gy} 1515,${508 + i * 62} 1548,${508 + i * 62}`, fill: 'none', stroke: C.text3, 'stroke-width': 1.6 }));
  const vetoes = c.vetoes.map((v: string, i: number) => { const e = el('tile', 128 + i * 832, 860, 800); e.style.borderTopColor = C.accentLight; e.append(h('div', { class: 'l', text: v, style: { marginTop: '0', color: C.text1, fontSize: '34px' } })); root.append(e); gsap.set(e, { autoAlpha: 0 }); return e; });
  fr.svg.append(...flows, gate.g, ...arrows, ...fan);
  gsap.set(gate.g, { autoAlpha: 0 });
  st.step(t => opening(tl, fr, t));
  st.step(t => { fade(tl, ins, t, 0.45, 0.12); draw(tl, flows, t + 0.4, 0.8, 'std', 0.08); fade(tl, gate.g, t + 1.0, 0.3, 0, 0); return t + 1.4; });
  st.step(t => { gate.open(tl, t); draw(tl, arrows[0], t + 0.2, 0.4, 'std'); fade(tl, route[0], t + 0.4); draw(tl, arrows[1], t + 0.8, 0.3, 'std'); fade(tl, route[1], t + 1.0); draw(tl, fan, t + 1.4, 0.5, 'std', 0.06); return fade(tl, outs, t + 1.6, 0.4, 0.1) + 0.2; });
  st.step(t => fade(tl, vetoes, t, 0.5, 0.2, 18) + 0.2);
  return st.done(T(c.notes));
}

// ---------------- 6 Risk matrix: ten risks, then risk 1 moves as the baseline lands ----------------
function s6(root: HTMLElement): Built {
  const c = SL()[5], st = new Steps(), tl = st.tl, fr = frame(root, c.section, c.headline, n10(6));
  const R = (risksData as any).risks as { n: string; name: string; likelihood: string; impact: string }[];
  const m = c.matrix, L = ['low', 'medium', 'high'];
  const gx = 300, gy = 452, cw = 216, chh = 150;  // likelihood left→right, impact bottom→top
  const X = (l: string) => gx + L.indexOf(l) * cw, Y = (i: string) => gy + (2 - L.indexOf(i)) * chh;
  const heat = (l: string, i: string) => { const sc = L.indexOf(l) + L.indexOf(i); return sc >= 4 ? C.neg : sc === 3 ? C.warn : sc === 2 ? C.accentMid : C.pos; };
  const cells: SVGElement[] = [];
  for (const i of L) for (const l of L) cells.push(s('rect', { x: X(l) + 2, y: Y(i) + 2, width: cw - 4, height: chh - 4, fill: heat(l, i), 'fill-opacity': 0.13, stroke: C.layer3, 'stroke-width': 1 }));
  const ax: SVGElement[] = [
    ...L.map(l => s('text', { x: X(l) + cw / 2, y: gy + 3 * chh + 38, class: 'chart-label', 'text-anchor': 'middle', text: l })),
    ...L.map(i => s('text', { x: gx - 18, y: Y(i) + chh / 2 + 9, class: 'chart-label', 'text-anchor': 'end', text: i })),
    s('text', { x: gx - 18, y: gy + 3 * chh + 38, class: 'chart-label', 'text-anchor': 'end', style: `fill:${C.text1}`, text: 'Likelihood →' }),
    s('text', { x: gx - 18, y: gy - 20, class: 'chart-label', 'text-anchor': 'end', style: `fill:${C.text1}`, text: 'Impact ↑' }),
  ];
  // the ten programme risks (deck appendix A4), numbered dots in their cells
  const seen: Record<string, number> = {};
  const dots = R.map(r => {
    const k = r.likelihood + r.impact, j = seen[k] = (seen[k] ?? -1) + 1;
    const cx = X(r.likelihood) + 34 + (j % 4) * 48, cy = Y(r.impact) + 34 + Math.floor(j / 4) * 46;
    return s('g', {}, s('circle', { cx, cy, r: 21, fill: heat(r.likelihood, r.impact) }), s('text', { x: cx, y: cy + 8, 'text-anchor': 'middle', style: `font:500 24px 'Plex Mono',monospace;fill:#0b0b0b`, text: r.n }));
  });
  const r1 = dots[0], others = dots.slice(1);
  // risk 1 per batch: three markers that move with the baseline
  const short = ['Batch 1', 'Next 7', 'XP lines'];
  const S6 = D.structure;
  const subTxt = `Batch 1: pilot plant + 2, ${S6.batch1.lines} lines · Next 7: ${S6.next.plants} plants, ${S6.next.lines} lines · XP lines: ${S6.legacy.lines} legacy lines on Windows XP`;
  const parse = (v: string) => v.split(' / ') as [string, string];
  const pw = 150, ph = 38;
  const pills = m.rows.map((_: any, i: number) => {
    const rect = s('rect', { x: 0, y: 0, width: pw, height: ph, rx: 19, fill: C.layer2, stroke: C.neg, 'stroke-width': 2.5 });
    const tx = s('text', { x: pw / 2, y: 27, 'text-anchor': 'middle', style: `font:400 24px 'Plex Mono',monospace;fill:${C.text1}`, text: short[i] });
    return { g: s('g', {}, rect, tx), rect };
  });
  const at = (v: string, i: number) => { const [l, im] = parse(v); return { x: X(l) + cw - pw - 8, y: Y(im) + chh - 3 * (ph + 8) + 2 + i * (ph + 8) }; };
  fr.svg.append(...cells, ...ax, ...dots, ...pills.map((p: any) => p.g));
  pills.forEach((p: any, i: number) => { const q = at(m.rows[i].v[0], i); gsap.set(p.g, { x: q.x, y: q.y, autoAlpha: 0 }); });
  gsap.set([...cells, ...ax, ...dots], { autoAlpha: 0 });
  // right panel: risk 1 per batch over time
  const px = 992, colW = 224, lw = 150;
  const cap = h('div', { class: 'caption', style: { ...pos(px, 452, 830), whiteSpace: 'normal', fontSize: '24px', color: C.text1 } });
  cap.append(withLabel('Risk 1 · ' + R[0].name, 'assumption'));
  const what = h('div', { style: { ...pos(px, 506, 830), position: 'absolute', fontSize: '24px', lineHeight: '1.3', color: C.text2 }, text: m.what });
  const head = [h('div', { class: 'caption', style: { ...pos(px, 618), fontSize: '24px', color: C.text3 }, text: '' }), ...m.cols.map((t: string, j: number) => h('div', { class: 'caption', style: { ...pos(px + lw + j * colW, 618), fontSize: '24px', color: C.text3 }, text: t }))];
  const lab = m.rows.map((r: any, i: number) => h('div', { style: { ...pos(px, 670 + i * 70, lw - 8), position: 'absolute', fontSize: '26px', lineHeight: '52px', color: C.text1, whiteSpace: 'nowrap' }, text: short[i] }));
  const subL = h('div', { style: { ...pos(px, 884, 830), position: 'absolute', fontSize: '24px', lineHeight: '1.3', color: C.text2 }, text: subTxt });
  const vals = m.cols.map((_: string, j: number) => m.rows.map((r: any, i: number) => {
    const [l, im] = parse(r.v[j]);
    return h('div', { style: { ...pos(px + lw + j * colW, 664 + i * 70, colW - 10, 52), position: 'absolute', fontFamily: 'Plex Mono', fontSize: '24px', lineHeight: '52px', paddingLeft: '8px', whiteSpace: 'nowrap', color: C.text1, borderLeft: `6px solid ${heat(l, im)}`, background: C.layer1 }, text: r.v[j] });
  }));
  const more = h('div', { style: { ...pos(px, 956, 830), position: 'absolute', whiteSpace: 'nowrap', fontSize: '24px', color: C.text1 }, text: 'Lowered by the 2027 baseline: monitoring, OT-DMZ, jump host, XP isolation' });
  root.append(cap, what, subL, ...head, ...lab, ...vals.flat(), more);
  gsap.set([cap, what, subL, ...head, ...lab, ...vals.flat(), more], { autoAlpha: 0 });
  // build 1 legend: the name of every numbered risk (replaced by the risk-1 panel in build 2)
  const legend = R.map((r, i) => {
    const e = h('div', { style: { ...pos(px, 446 + i * 45, 792, 42), position: 'absolute', display: 'grid', gridTemplateColumns: '52px 1fr', alignItems: 'center', fontSize: '25px', color: C.text1, whiteSpace: 'nowrap' } },
      h('div', { text: r.n, style: { width: '40px', height: '40px', borderRadius: '20px', background: heat(r.likelihood, r.impact), color: '#0b0b0b', fontFamily: 'Plex Mono', fontSize: '24px', lineHeight: '40px', textAlign: 'center', fontWeight: '500' } }),
      h('div', { text: r.name }));
    root.append(e); gsap.set(e, { autoAlpha: 0 }); return e;
  });
  const move = (j: number, t: number) => pills.forEach((p: any, i: number) => {
    const q = at(m.rows[i].v[j], i), [l, im] = parse(m.rows[i].v[j]);
    const q0 = at(m.rows[i].v[j - 1], i);
    tl.fromTo(p.g, { x: q0.x, y: q0.y }, { x: q.x, y: q.y, duration: 1.1, ease: 'std', immediateRender: false }, t + i * 0.12);
    const [l0, im0] = parse(m.rows[i].v[j - 1]);
    tl.fromTo(p.rect, { attr: { stroke: heat(l0, im0) } }, { attr: { stroke: heat(l, im) }, duration: 0.6, immediateRender: false }, t + 0.5 + i * 0.12);
  });
  st.step(t => { const e = opening(tl, fr, t); fade(tl, cells, t + 0.5, 0.4, 0.03, 0); fade(tl, ax, t + 0.7, 0.4, 0, 0); tl.fromTo(dots, { autoAlpha: 0, scale: 0, transformOrigin: '50% 50%' }, { autoAlpha: 1, scale: 1, duration: 0.5, ease: 'back.out(2)', stagger: 0.07 }, t + 1.0); fade(tl, legend, t + 1.0, 0.4, 0.07, 6); return Math.max(e, t + 1.0 + 0.5 + 0.63); });
  st.step(t => { tl.to(legend, { autoAlpha: 0, duration: 0.3 }, t); tl.to(others, { autoAlpha: 0.15, duration: 0.5 }, t); tl.to(r1, { autoAlpha: 0, duration: 0.4 }, t + 0.3); tl.fromTo(pills.map((p: any) => p.g), { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.4, stagger: 0.1 }, t + 0.4); fade(tl, [cap, what, ...lab, subL, more], t + 0.2, 0.4, 0.06, 6); fade(tl, [head[1], ...vals[0]], t + 0.8, 0.4, 0.08, 6); return t + 1.6; });
  st.step(t => { move(1, t); fade(tl, [head[2], ...vals[1]], t + 0.6, 0.4, 0.12, 6); return t + 1.6; });
  st.step(t => { move(2, t); fade(tl, [head[3], ...vals[2]], t + 0.6, 0.4, 0.12, 6); return t + 1.6; });
  // last build: the bridge to section 05
  const bd = c.bridge;
  const bT = h('div', { style: { ...pos(128, 440, 1664), position: 'absolute', fontSize: '34px', color: C.text1 }, text: bd.title });
  const bCols = (bd.cols as any[]).map((col, ci) => {
    const x = 128 + ci * 852;
    const k = h('div', { class: 'caption', style: { ...pos(x, 506), fontSize: '26px', color: C.accentLight }, text: col.k });
    const rows = (col.rows as string[][]).map(([t, r], i) => h('div', { style: { ...pos(x, 556 + i * 74, 812, 64), position: 'absolute', display: 'grid', gridTemplateColumns: '1fr 120px', alignItems: 'center', borderTop: `1px solid ${C.layer3}`, background: C.layer1 } },
      h('div', { text: t, style: { fontSize: '30px', color: C.text1, paddingLeft: '18px' } }),
      h('div', { text: r, style: { fontFamily: 'Plex Mono', fontSize: '24px', color: C.neg, textAlign: 'right', paddingRight: '16px' } })));
    return { k, rows };
  });
  const bN = h('div', { class: 'caption', style: { ...pos(128, 946), fontSize: '24px', color: C.text3 }, text: bd.note });
  const bAll = [bT, bN, ...bCols.flatMap(b => [b.k, ...b.rows])];
  root.append(...bAll); gsap.set(bAll, { autoAlpha: 0 });
  st.step(t => {
    tl.to([...cells, ...ax, ...dots, ...pills.map((p: any) => p.g), cap, what, subL, ...head, ...lab, ...vals.flat(), more], { autoAlpha: 0, duration: 0.4, ease: 'prod' }, t);
    fade(tl, bT, t + 0.35, 0.45, 0, 10);
    bCols.forEach((b, ci) => { fade(tl, b.k, t + 0.6 + ci * 0.3, 0.4, 0, 6); fade(tl, b.rows, t + 0.75 + ci * 0.3, 0.4, 0.1, 8); });
    fade(tl, bN, t + 1.9, 0.4, 0, 0);
    return t + 2.4;
  });
  return st.done(T(c.notes));
}

// ---------------- 7 Architecture ----------------
function s7(root: HTMLElement): Built {
  const c = SL()[6], st = new Steps(), tl = st.tl, fr = frame(root, c.section, c.headline, n10(7));
  const lv = c.levels as { k: string; t: string }[];
  const ys = [470, 600, 730, 860], bh = 96;
  const band = lv.map((l, i) => {
    const r = s('rect', { x: 128, y: ys[i], width: 1664, height: bh, fill: i === 1 ? 'none' : C.layer1, stroke: i === 1 ? C.accentLight : C.layer3, 'stroke-width': i === 1 ? 2.5 : 1 });
    const k = h('div', { class: 'caption', style: { ...pos(160, ys[i] + 30), color: i === 1 ? C.accentLight : C.text3 } }); k.textContent = l.k;
    const tt = h('div', { style: { ...pos(640, ys[i] + 22, 1120), position: 'absolute', fontSize: '36px', color: C.text1 } }); tt.textContent = l.t;
    fr.svg.append(r); root.append(k, tt); gsap.set([r, k, tt], { autoAlpha: 0 }); return { r, k, tt };
  });
  // the only bridge: one conduit through the OT-DMZ
  const xs = [1200, 1400, 1600];
  const low = xs.map(x => s('path', { d: `M${x},${ys[3]} L${x},${ys[2] + bh}`, stroke: C.text3, 'stroke-width': 2, fill: 'none' }));
  const bridge = s('path', { d: `M1500,${ys[2]} L1500,${ys[1] + bh} M1500,${ys[1]} L1500,${ys[0] + bh}`, stroke: C.accentLight, 'stroke-width': 3, fill: 'none' });
  fr.svg.append(...low, bridge);
  // first: the as-is limitations, each with what resolves it
  const aT = h('div', { class: 'caption', style: { ...pos(128, 448), fontSize: '28px', color: C.text1 } }); aT.append(withLabel(c.asis_title, 'assumption'));
  const aRows = (c.asis as { t: string; fix: string }[]).map((a, i) => {
    const e = h('div', { style: { ...pos(128, 506 + i * 84, 1664, 76), position: 'absolute', display: 'grid', gridTemplateColumns: '1fr 640px', columnGap: '32px', alignItems: 'center', borderTop: `1px solid ${C.layer3}`, borderLeft: `6px solid ${C.neg}`, background: 'rgba(250,77,86,0.06)' } },
      h('div', { text: a.t, style: { fontSize: '32px', color: C.text1, paddingLeft: '20px' } }),
      h('div', { text: '→ ' + a.fix, style: { fontSize: '26px', color: C.accentLight } }));
    root.append(e); gsap.set(e, { autoAlpha: 0 }); return e;
  });
  root.append(aT); gsap.set(aT, { autoAlpha: 0 });
  st.step(t => opening(tl, fr, t));
  st.step(t => { fade(tl, aT, t, 0.4, 0, 0); fade(tl, aRows, t + 0.2, 0.45, 0.18, 10); return t + 0.2 + 0.45 + 0.18 * 4 + 0.2; });
  st.step(t => { tl.to([aT, ...aRows], { autoAlpha: 0, duration: 0.35, ease: 'prod' }, t); t += 0.35; fade(tl, [band[3].r, band[3].k, band[3].tt], t, 0.5, 0.05, 12); fade(tl, [band[2].r, band[2].k, band[2].tt], t + 0.4, 0.5, 0.05, 12); return draw(tl, low, t + 0.8, 0.6, 'std', 0.08); });
  st.step(t => { draw(tl, band[1].r, t, 0.9, 'std'); return fade(tl, [band[1].k, band[1].tt], t + 0.3, 0.5, 0.05, 8); });
  st.step(t => { fade(tl, [band[0].r, band[0].k, band[0].tt], t, 0.5, 0.05, 12); return draw(tl, bridge, t + 0.3, 1.0, 'std'); });
  return st.done(T(c.notes));
}

// ---------------- 8 People ----------------
function s8(root: HTMLElement): Built {
  const c = SL()[7], st = new Steps(), tl = st.tl, fr = frame(root, c.section, c.headline, n10(8));
  const its = c.items.map((it: any, i: number) => item(root, 128 + i * 568, 470, 512, it.k, it.t));
  const row = plantRow(fr.svg, 400, 820, 1120, 64);
  const hub = s('rect', { x: 960 - 130, y: 700, width: 260, height: 56, fill: C.layer2, stroke: C.accentLight, 'stroke-width': 2 });
  const hubT = s('text', { x: 960, y: 738, class: 'chart-label', 'text-anchor': 'middle', style: `fill:${C.text1}`, text: 'Central team' });
  const links = row.cx.map(cx => s('path', { d: `M960,756 C960,790 ${cx},790 ${cx},820`, fill: 'none', stroke: C.text3, 'stroke-width': 1.5 }));
  const dots = row.cx.map(cx => s('circle', { cx, cy: 852, r: 10, fill: C.accentLight }));
  const lab = h('div', { class: 'caption', style: pos(400, 910), text: 'A digital champion in every plant' });
  fr.svg.append(hub, hubT, ...links, ...dots); root.append(lab);
  gsap.set([...row.tiles, hub, hubT, ...dots, lab], { autoAlpha: 0 });
  st.step(t => opening(tl, fr, t));
  st.step(t => fade(tl, its, t, 0.55, 0.2, 18) + 0.2);
  st.step(t => { fade(tl, row.tiles, t, 0.35, 0.03, 0); fade(tl, [hub, hubT], t + 0.2, 0.4, 0.1, 0); draw(tl, links, t + 0.6, 0.6, 'std', 0.04); tl.fromTo(dots, { autoAlpha: 0, scale: 0, transformOrigin: '50% 50%' }, { autoAlpha: 1, scale: 1, duration: 0.35, ease: 'prod', stagger: 0.05 }, t + 1.0); return fade(tl, lab, t + 1.4) + 0.2; });
  // last build: org chart, central and local
  const og = c.org;
  const box = (x: number, y: number, w: number, hh: number, t: string, col: string = C.layer3, fs = 26) => { const e = h('div', { style: { ...pos(x, y, w, hh), position: 'absolute', boxSizing: 'border-box', border: `2px solid ${col}`, background: C.layer1, display: 'flex', alignItems: 'center', justifyContent: 'center', textAlign: 'center', padding: '6px 12px', fontSize: fs + 'px', lineHeight: '1.2', color: C.text1 } }, t); root.append(e); return e; };
  const oT = h('div', { class: 'caption', style: { ...pos(128, 436), fontSize: '26px', color: C.text1 }, text: og.title });
  const cL = h('div', { class: 'caption', style: { ...pos(128, 484), fontSize: '24px', color: C.accentLight }, text: og.central });
  const lL = h('div', { class: 'caption', style: { ...pos(1170, 772), fontSize: '24px', color: C.accentLight }, text: og.local });
  root.append(oT, cL, lL);
  const cio = box(810, 480, 300, 60, og.cio, C.accentLight, 28);
  const cw8 = 300, gx8 = 28, cx0 = 128;
  const cb = (og.cboxes as string[]).map((t, i) => box(cx0 + i * (cw8 + gx8), 600, cw8, 104, t));
  const ciso = box(cx0 + 4 * (cw8 + gx8), 600, cw8, 104, og.ciso, C.neg);
  const sep = s('line', { x1: 128, x2: 1792, y1: 740, y2: 740, stroke: C.text3, 'stroke-width': 1.5, 'stroke-dasharray': '6 8' });
  const pm = box(790, 756, 340, 60, og.pm, C.accentLight, 24);
  const lw8 = 420, lx = [128, 714, 1300];
  const lb = (og.lboxes as string[]).map((t, i) => box(lx[i], 870, lw8, 80, t));
  const ccx = (i: number) => cx0 + i * (cw8 + gx8) + cw8 / 2;
  const elbow = (x1: number, y1: number, x2: number, y2: number) => `M${x1},${y1} L${x1},${(y1 + y2) / 2} L${x2},${(y1 + y2) / 2} L${x2},${y2}`;
  const solid = [...[0, 1, 2, 3].map(i => elbow(960, 540, ccx(i), 600)), ...lx.map(x => elbow(960, 816, x + lw8 / 2, 870))].map(d => s('path', { d, fill: 'none', stroke: C.text2, 'stroke-width': 2 }));
  const dotted = [`M300,870 L300,704`, `M1590,870 L1590,704`].map(d => s('path', { d, fill: 'none', stroke: C.accentLight, 'stroke-width': 2, 'stroke-dasharray': '4 6' }));
  const oN = h('div', { class: 'caption', style: { ...pos(128, 966), fontSize: '24px', color: C.text3 }, text: og.note }); root.append(oN);
  fr.svg.append(sep, ...solid, ...dotted);
  const orgAll = [oT, cL, lL, cio, ...cb, ciso, pm, ...lb, oN, sep, ...solid, ...dotted];
  gsap.set(orgAll, { autoAlpha: 0 });
  st.step(t => {
    tl.to([...its, ...row.tiles, hub, hubT, ...links, ...dots, lab], { autoAlpha: 0, duration: 0.4, ease: 'prod' }, t);
    fade(tl, [oT, cL, cio], t + 0.35, 0.4, 0.08, 6);
    tl.fromTo(solid.slice(0, 4), { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.3 }, t + 0.7);
    fade(tl, [...cb, ciso], t + 0.8, 0.4, 0.08, 8);
    fade(tl, [sep, lL, pm], t + 1.4, 0.4, 0.08, 0);
    tl.fromTo(solid.slice(4), { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.3 }, t + 1.7);
    fade(tl, lb, t + 1.8, 0.4, 0.1, 8);
    tl.fromTo(dotted, { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.5 }, t + 2.3);
    fade(tl, oN, t + 2.4, 0.4, 0, 0);
    return t + 2.9;
  });
  return st.done(T(c.notes));
}

// ---------------- 9 Roadmap ----------------
export function roadmap(root: HTMLElement, svg: SVGElement, y0 = 520, rowsTxt: string[]) {
  const X0 = 560, X1 = 1792, q = (X1 - X0) / 12, rh = 84;
  const grid: SVGElement[] = [];
  for (let i = 0; i <= 12; i++) grid.push(s('line', { x1: X0 + i * q, x2: X0 + i * q, y1: y0 - 20, y2: y0 + 4 * rh, stroke: '#fff', 'stroke-opacity': i % 4 === 0 ? 0.22 : 0.07, 'stroke-width': 1 }));
  const yrs = [0, 1, 2].map(i => s('text', { x: X0 + i * 4 * q + 12, y: y0 - 34, class: 'ax-strong', text: String(D.years[i]) }));
  const qs: SVGElement[] = [];
  for (let i = 0; i < 12; i++) qs.push(s('text', { x: X0 + i * q + q / 2, y: y0 + 4 * rh + 36, class: 'ax', 'text-anchor': 'middle', text: 'Q' + (i % 4 + 1) }));
  const labs = rowsTxt.map((t, i) => { const e = h('div', { style: { ...pos(128, y0 + i * rh + 18, 420), position: 'absolute', fontSize: '32px', color: C.text1 } }); e.textContent = t; root.append(e); return e; });
  svg.append(...grid, ...yrs, ...qs);
  const bar = (row: number, q0: number, q1: number, fill: string, op = 1, text = '') => {
    const r = s('rect', { x: X0 + q0 * q + 3, y: y0 + row * rh + 14, width: (q1 - q0) * q - 6, height: rh - 28, fill, opacity: op });
    const tt = s('text', { x: X0 + q0 * q + 18, y: y0 + row * rh + rh / 2 + 9, class: 'chart-label', style: `fill:${C.text1};font-size:24px`, text });
    svg.append(r, tt); return [r, tt];
  };
  const gateX = [X0 + 4 * q, X0 + 8 * q];
  const gl = gateX.map(x => s('line', { x1: x, x2: x, y1: y0 - 84, y2: y0 + 4 * rh, stroke: C.accentLight, 'stroke-width': 2.5, 'stroke-dasharray': '6 6' }));
  const gg = gateX.map(x => gateGlyph(x, y0 - 112, 40));
  const gt = gateX.map((x, i) => s('text', { x: x + 24, y: y0 - 102, class: 'chart-label', style: `fill:${C.accentLight}`, text: `Gate ${i + 1}` }));
  svg.append(...gl, ...gg.map(g => g.g), ...gt);
  return { grid: [...grid, ...yrs, ...qs], labs, bar, gl, gg, gt, X0, q };
}
function s9(root: HTMLElement): Built {
  const c = SL()[8], st = new Steps(), tl = st.tl, fr = frame(root, c.section, c.headline, n10(9));
  const rm = roadmap(root, fr.svg, 580, c.rows);
  const S = D.structure;
  const base = rm.bar(0, 0, 4, C.accentMid, 1, 'All ' + S.plants + ' plants');
  const b1a = rm.bar(1, 1, 2, C.layer3, 1, 'Build');  // after the go/no-go in March
  const b1b = rm.bar(1, 2, 12, C.pos, 0.85, `Live · ${S.batch1.plants} plants · ${S.batch1.lines} lines`);
  const nb = rm.bar(2, 5, 8, C.viz2, 0.9, `${S.next.plants} plants · ${S.next.lines} lines`);
  const nbL = rm.bar(2, 8, 12, C.pos, 0.85, 'Live');
  const lgA = rm.bar(3, 0, 4, C.layer2, 1, 'Isolated');
  const lgB = rm.bar(3, 9, 12, C.viz2, 0.9, `Migrated · ${S.legacy.lines} lines`);
  const all = [...base, ...b1a, ...b1b, ...nb, ...nbL, ...lgA, ...lgB, ...rm.gl, ...rm.gg.map(g => g.g), ...rm.gt];
  gsap.set([...all, ...rm.labs, ...rm.grid], { autoAlpha: 0 });
  const grow = (els: SVGElement[], t: number, d = 0.9) => { tl.fromTo(els[0], { autoAlpha: 1, scaleX: 0, transformOrigin: '0% 50%' }, { scaleX: 1, duration: d, ease: 'std' }, t); fade(tl, els[1], t + d * 0.6, 0.35, 0, 0); return t + d; };
  st.step(t => { const e = opening(tl, fr, t); fade(tl, [...rm.grid, ...rm.labs], t + 0.5, 0.5, 0.01, 0); return e; });
  st.step(t => grow(base, t, 1.2) + 0.2);
  st.step(t => { grow(b1a, t, 0.5); return grow(b1b, t + 0.5, 1.4) + 0.1; });
  st.step(t => { grow(lgA, t, 0.6); fade(tl, [rm.gl[0], rm.gg[0].g, rm.gt[0]], t + 0.4, 0.3, 0, 0); rm.gg[0].open(tl, t + 0.8); grow(nb, t + 1.0, 0.9); grow(nbL, t + 1.9, 0.6); fade(tl, [rm.gl[1], rm.gg[1].g, rm.gt[1]], t + 1.6, 0.3, 0, 0); rm.gg[1].open(tl, t + 2.0); return grow(lgB, t + 2.4, 0.8) + 0.2; });
  // last build: how the programme is steered (the roadmap steps back)
  const gT = h('div', { class: 'caption', style: { ...pos(128, 448), color: C.accentLight, fontSize: '30px' }, text: c.gov_title });
  const rows = (c.gov as any[]).map((g, i) => {
    const e = h('div', { style: { ...pos(128, 506 + i * 84, 1664, 78), position: 'absolute', display: 'grid', gridTemplateColumns: '300px 1fr 330px', columnGap: '28px', alignItems: 'center', borderTop: `1px solid ${C.layer3}`, background: i === 2 ? 'rgba(250,77,86,0.08)' : 'transparent' } },
      h('div', { text: g.who, style: { fontSize: '32px', color: i === 2 ? C.neg : C.text1, fontWeight: '400', paddingLeft: '12px' } }),
      h('div', { text: g.does, style: { fontSize: '24px', color: C.text2, lineHeight: '1.25' } }),
      h('div', { class: 'mono', text: g.when, style: { fontSize: '24px', color: C.accentLight, textAlign: 'right', paddingRight: '12px' } }));
    root.append(e); gsap.set(e, { autoAlpha: 0 }); return e;
  });
  const esc = h('div', { class: 'caption', style: { ...pos(128, 936), fontSize: '26px', color: C.text1 }, text: c.gov_escalation });
  root.append(gT, esc); gsap.set([gT, esc], { autoAlpha: 0 });
  st.step(t => {
    tl.to([...all, ...rm.labs, ...rm.grid], { autoAlpha: 0, duration: 0.5, ease: 'prod' }, t);
    fade(tl, gT, t + 0.4, 0.4, 0, 0);
    fade(tl, rows, t + 0.5, 0.45, 0.16, 12);
    const e = t + 0.5 + 0.45 + 0.16 * (rows.length - 1);
    fade(tl, esc, e, 0.4, 0, 0);
    return e + 0.5;
  });
  // final build: the same governance in SAFe terms
  const sT = h('div', { class: 'caption', style: { ...pos(128, 448), color: C.accentLight, fontSize: '30px' }, text: c.safe_title });
  const sRows = (c.safe as any[]).map((g, i) => {
    const e = h('div', { style: { ...pos(128 + i * 60, 506 + i * 132, 1664 - i * 120, 118), position: 'absolute', boxSizing: 'border-box', display: 'grid', gridTemplateColumns: '300px 1fr', columnGap: '28px', alignItems: 'center', border: `1px solid ${C.layer3}`, borderLeft: `6px solid ${[C.accentMid, C.viz2, C.pos][i]}`, background: C.layer1, padding: '0 20px' } },
      h('div', {}, h('div', { text: g.who, style: { fontSize: '32px', color: C.text1 } }), h('div', { text: g.sub, style: { fontSize: '24px', color: C.text3 } })),
      h('div', { text: g.does, style: { fontSize: '24px', color: C.text2, lineHeight: '1.3' } }));
    root.append(e); gsap.set(e, { autoAlpha: 0 }); return e;
  });
  const sC = h('div', { style: { ...pos(128, 912, 1664), position: 'absolute', fontSize: '24px', lineHeight: '1.3', color: C.text1 } }); sC.append(withLabel(c.safe_cadence, 'assumption'));
  root.append(sT, sC); gsap.set([sT, sC], { autoAlpha: 0 });
  st.step(t => {
    tl.to([gT, ...rows, esc], { autoAlpha: 0, duration: 0.35, ease: 'prod' }, t);
    fade(tl, sT, t + 0.3, 0.4, 0, 0);
    fade(tl, sRows, t + 0.45, 0.45, 0.22, 12);
    fade(tl, sC, t + 1.4, 0.4, 0, 0);
    return t + 1.9;
  });
  return st.done(T(c.notes));
}

// ---------------- 10 Decisions & next steps ----------------
function s10(root: HTMLElement): Built {
  const c = SL()[9], st = new Steps(), tl = st.tl, fr = frame(root, c.section, c.headline, n10(10));
  const cards = DEC.map((d, i) => { const e = h('div', { style: { ...pos(128, 416 + i * 70, 1664, 62), position: 'absolute', display: 'grid', gridTemplateColumns: '56px 290px 1fr', alignItems: 'baseline', borderTop: `1px solid ${C.layer3}`, paddingTop: '12px' } }, h('div', { class: 'mono', text: String(i + 1), style: { fontSize: '28px', color: C.accentLight } }), h('div', { text: d.title, style: { fontSize: '36px', color: C.text1, fontWeight: '400' } }), h('div', { text: T(K.short_decisions[i]), style: { fontSize: '32px', color: C.text2, whiteSpace: 'nowrap' } })); root.append(e); gsap.set(e, { autoAlpha: 0 }); return e; });
  const line = s('line', { x1: 128, x2: 1792, y1: 800, y2: 800, stroke: C.text3, 'stroke-width': 2 });
  fr.svg.append(line);
  const nx = c.next.map((n: any, i: number) => { const e = h('div', { class: 'item', style: { ...pos(128 + i * 568, 822, 530), position: 'absolute' } }, h('div', { class: 'k', text: n.k }), h('div', { class: 't', text: n.t.replace(/-/g, '\u2011'), style: { fontSize: '32px' } })); root.append(e); gsap.set(e, { autoAlpha: 0 }); return e; });
  const ticks = c.next.map((_: any, i: number) => s('circle', { cx: 134 + i * 568, cy: 800, r: 8, fill: C.accentLight }));
  fr.svg.append(...ticks); gsap.set(ticks, { autoAlpha: 0 });
  st.step(t => opening(tl, fr, t));
  st.step(t => spring(tl, cards, t, 0.16, 0.8) + 0.6);
  st.step(t => { draw(tl, line, t, 1.0, 'std'); fade(tl, ticks, t + 0.2, 0.3, 0.3, 0); return fade(tl, nx, t + 0.25, 0.45, 0.3, 12) + 0.2; });
  return st.done(T(c.notes));
}

export const SLIDES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10];
