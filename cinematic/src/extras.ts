// Lobby, end card and backup scenes.
import risksData from './data/risks.json';
import { gsap, h, s, D, K, DEC, T, C, pos, withLabel, reveal, countUp, draw, fade, fm, rng } from './lib';
import { cashChart, plantRow, gateGlyph } from './charts';
import { Steps } from './engine';
import type { Built } from './engine';
import { frame, roadmap } from './keynote';

// ---------------- Lobby: slow ambient loop ----------------
export function lobby(root: HTMLElement): Built {
  const tl = gsap.timeline({ paused: true, repeat: -1 });
  const svg = s('svg', { width: 1920, height: 1080, viewBox: '0 0 1920 1080', class: 'layer' });
  root.append(svg);
  const r = rng(5), tab = Array.from({ length: 256 }, () => r() * 2 - 1);
  const nz = (u: number) => { const i = Math.floor(u), f = u - i; const a = tab[((i % 256) + 256) % 256], b = tab[(((i + 1) % 256) + 256) % 256]; return a + (b - a) * f * f * (3 - 2 * f); };
  const paths = [0, 1, 2].map(i => s('path', { fill: 'none', stroke: i === 0 ? C.text2 : C.text4, 'stroke-width': i === 0 ? 2.5 : 1.5, opacity: i === 0 ? 0.9 : 0.5 }));
  svg.append(...paths);
  const st = { ph: 0 };
  const CYCLE = 24; // seconds; the phase advances by whole periods so the loop is seamless
  const render = () => {
    paths.forEach((p, i) => {
      let d = '';
      for (let x = 0; x <= 1920; x += 8) {
        const xn = x / 1920, ph = st.ph;
        const v = 0.5 * Math.sin(2 * Math.PI * (xn * (2 + i) - ph)) + 0.25 * Math.sin(2 * Math.PI * (xn * 5 + ph * 2) + i) + 0.22 * nz(xn * 48 + Math.sin(2 * Math.PI * ph) * 6 + i * 40);
        d += (d ? 'L' : 'M') + x + ',' + (780 + i * 46 + v * (60 - i * 14)).toFixed(1);
      }
      p.setAttribute('d', d);
    });
  };
  tl.fromTo(st, { ph: 0 }, { ph: 1, duration: CYCLE, ease: 'none', onUpdate: render }, 0);
  render();
  const k = h('div', { class: 'kicker', style: { top: '240px' }, text: K.meta.kicker });
  const t = h('div', { class: 'film-text', style: { ...pos(128, 290, 1500), fontSize: '128px', fontWeight: '200', lineHeight: '1.02' }, text: K.meta.title });
  const b = h('div', { class: 'caption', style: pos(132, 590), text: K.meta.byline });
  const g = h('div', { class: 'caption', style: { ...pos(132, 640), color: C.text3 }, text: K.meta.group });
  const f = h('div', { class: 'foot' }, h('span', { text: K.meta.fiction }), h('span', { text: K.meta.start }));
  root.append(k, t, b, g, f);
  return { tl, starts: [0], ends: [CYCLE], loop: true, notes: 'Lobby. Any key starts the film (F, B, S, G and N keep their own function).' };
}

// ---------------- End card: the five decisions, word for word ----------------
export function endcard(root: HTMLElement): Built {
  const st = new Steps(), tl = st.tl;
  const hd = h('div', { class: 'headline', style: { top: '64px' }, text: K.endcard.headline });
  root.append(hd);
  // the five decisions word for word; rows flow in one column so the text always fits above the bottom margin
  const wrap = h('div', { style: { ...pos(128, 180, 1664), position: 'absolute' } });
  root.append(wrap);
  const rows: HTMLElement[] = DEC.map((d, i) => {
    const r = h('div', { style: { display: 'grid', gridTemplateColumns: '48px 250px 1fr', columnGap: '20px', borderTop: `1px solid ${C.layer3}`, padding: '14px 0 20px' } },
      h('div', { class: 'mono', text: String(i + 1), style: { fontSize: '30px', color: C.accentLight, paddingTop: '4px' } }),
      h('div', { text: d.title, style: { fontSize: '38px', color: C.text1, fontWeight: '400' } }),
      h('div', { text: d.text, style: { fontSize: '30px', lineHeight: '1.3', color: C.text1 } }));
    wrap.append(r); gsap.set(r, { autoAlpha: 0 }); return r;
  });
  st.step(t => { const e = reveal(tl, hd, t); tl.fromTo(rows, { autoAlpha: 0, y: 30 }, { autoAlpha: 1, y: 0, duration: 0.8, ease: 'back.out(1.4)', stagger: 0.16 }, t + 0.5); return Math.max(e, t + 0.5 + 0.8 + 0.64); });
  return st.done('Hold this during Q&A. G opens the backup scenes.');
}

// ---------------- Backup scenes ----------------
const B = (id: string) => K.backup.find((b: any) => b.id === id);
const right = (n: number) => `Backup B${n}`;
function opening(tl: gsap.core.Timeline, fr: any, t: number) { fade(tl, [fr.k, fr.f], t, 0.4, 0, 0); return reveal(tl, fr.hd, t + 0.1); }

export function bGates(root: HTMLElement): Built {
  const c = B('gates'), st = new Steps(), tl = st.tl, fr = frame(root, 'Backup · gates and targets', c.title, right(1));
  const cols = c.cols.map((col: any, i: number) => {
    const x = 128 + i * 848;
    const g = gateGlyph(x + 12, 500, 50); fr.svg.append(g.g);
    const k = h('div', { class: 'caption', style: { ...pos(x + 48, 480), color: C.accentLight, fontSize: '28px' } }); k.textContent = T(col.k);
    const its = col.items.map((t: string, j: number) => { const e = h('div', { style: { ...pos(x, 580 + j * 120, 780), position: 'absolute', fontSize: '34px', lineHeight: '1.25', borderTop: `1px solid ${C.layer3}`, paddingTop: '18px' } }); e.textContent = t; root.append(e); return e; });
    root.append(k); gsap.set([g.g, k, ...its], { autoAlpha: 0 });
    return { g, k, its };
  });
  const src = h('div', { class: 'caption', style: { ...pos(128, 960), fontSize: '22px', color: C.text3 }, text: 'Three of the criteria per gate; all criteria in appendix A3 of the deck' }); root.append(src); gsap.set(src, { autoAlpha: 0 });
  st.step(t => opening(tl, fr, t));
  cols.forEach((col: any, i: number) => st.step(t => { fade(tl, [col.g.g, col.k], t, 0.35, 0, 0); col.g.open(tl, t + 0.3); fade(tl, src, t, 0.3, 0, 0); return fade(tl, col.its, t + 0.3, 0.45, 0.15, 12) + 0.2; }));
  return st.done('Gate 1 in December 2027 releases tranche 2, gate 2 in December 2028 tranche 3. The targets are a proposal for the Board to set.');
}

export function bSens(root: HTMLElement): Built {
  const c = B('sensitivity'), st = new Steps(), tl = st.tl, fr = frame(root, 'Backup · sensitivity', c.title, right(2));
  const rows = (D.sensitivity as any[]).filter(r => r.key !== 'basis').map(r => ({ ...r, pb: r.payback ?? 9 })).sort((a, b) => b.pb - a.pb);
  const base = D.payback, cx = 900, scale = 120, y0 = 500, rh = 66;
  const axis = s('line', { x1: cx, x2: cx, y1: y0 - 30, y2: y0 + rows.length * rh, stroke: C.text1, 'stroke-width': 2 });
  const axL = s('text', { x: cx, y: y0 - 44, class: 'chart-label', 'text-anchor': 'middle', style: `fill:${C.text1}`, text: `Base case: payback ${base.toFixed(1)} years` });
  const hdr = s('text', { x: 1792, y: y0 - 44, class: 'chart-label', 'text-anchor': 'end', text: 'NPV 5 yrs, €m' });
  fr.svg.append(axis, axL, hdr);
  const els = rows.map((r, i) => {
    const y = y0 + i * rh + 8;
    const w = Math.min(r.pb - base, 5.2) * scale;
    const bar = s('rect', { x: cx, y, width: Math.max(w, 2), height: rh - 22, fill: r.key.startsWith('verkoopbaar') ? C.accentMid : C.layer3 });
    const lab = s('text', { x: cx - 24, y: y + 32, class: 'chart-label', 'text-anchor': 'end', style: `fill:${C.text1}`, text: r.name });
    const val = s('text', { x: cx + Math.max(w, 2) + 14, y: y + 32, class: 'ax-strong', text: r.payback == null ? '> 8 years' : r.payback.toFixed(1) + ' years' });
    const npv = s('text', { x: 1792, y: y + 32, class: 'ax-strong', 'text-anchor': 'end', style: `fill:${r.npv5 < 0 ? C.neg : C.text1}`, text: (r.npv5 < 0 ? '−' : '') + Math.abs(r.npv5).toFixed(1) });
    fr.svg.append(bar, lab, val, npv); gsap.set([lab, val, npv], { autoAlpha: 0 });
    return { bar, lab, val, npv };
  });
  const note = h('div', { class: 'caption', style: { ...pos(128, 980), fontSize: '22px', color: C.text3 } }); note.append(withLabel('Business case sensitivities; all inputs are assumptions', 'assumption')); root.append(note); gsap.set([note, axis, axL, hdr], { autoAlpha: 0 });
  st.step(t => { const e = opening(tl, fr, t); fade(tl, [axis, axL, hdr, note], t + 0.5, 0.4, 0.05, 0); return e; });
  st.step(t => { els.forEach((e, i) => { tl.fromTo(e.bar, { scaleX: 0, transformOrigin: '0% 50%' }, { scaleX: 1, duration: 0.8, ease: 'std' }, t + i * 0.1); fade(tl, [e.lab, e.val, e.npv], t + i * 0.1 + 0.2, 0.35, 0, 0); }); return t + els.length * 0.1 + 1; });
  const s25 = (D.sensitivity as any[]).find(r => r.key === 'verkoopbaar_25');
  return st.done(`The sellable share drives the case: at 25% the payback is ${s25.payback.toFixed(1)} years, at 0% more than eight. Sales owns the volume and confirms it before every gate.`);
}

export function bDown(root: HTMLElement): Built {
  const c = B('downside'), st = new Steps(), tl = st.tl, fr = frame(root, 'Backup · downside scenario', c.title, right(3));
  const g = s('g', {}); fr.svg.append(g);
  const ch = cashChart(g, { x: 200, y: 450, w: 1100, h: 470, cum: D.base8.cum, ymin: -110, ymax: 250, years: 8, ghost: D.downside.cum });
  gsap.set([ch.head, ch.halo], { autoAlpha: 0 });
  // value axis in €m, and the deepest point of the downside
  const ticks = [-50, 50, 100, 150, 200].map(v => s('text', { x: 186, y: ch.y(v) + 9, class: 'chart-label', 'text-anchor': 'end', text: (v < 0 ? '−' : '') + Math.abs(v) }));
  const grid = [-50, 50, 100, 150, 200].map(v => s('line', { x1: 200, x2: 1300, y1: ch.y(v), y2: ch.y(v), stroke: C.layer2, 'stroke-width': 1 }));
  const unit = s('text', { x: 186, y: 430, class: 'chart-label', 'text-anchor': 'end', text: '€m' });
  g.insertBefore(s('g', {}, ...grid), g.firstChild);
  fr.svg.append(...ticks, unit);
  const lowI = D.downside.cum.indexOf(Math.min(...D.downside.cum));
  const low = s('text', { x: ch.x(lowI + 1) + 22, y: ch.y(D.downside.cum[lowI]) + 40, class: 'chart-label', style: `fill:${C.text1}`, text: 'Downside low ' + fm(D.downside.cum[lowI]) + ' (' + (D.years[0] + lowI) + ')' });
  g.append(low); gsap.set([low, ...ticks, unit], { autoAlpha: 0 });
  const lg = h('div', { class: 'caption', style: { ...pos(240, 452), whiteSpace: 'normal', width: '620px', lineHeight: '1.35' } });
  lg.append(h('div', { text: '— ' + c.base, style: { color: C.pos } }), h('div', { text: '- - ' + T(c.ghost), style: { color: C.text2, marginTop: '10px' } }));
  const k2 = h('div', { style: { fontFamily: 'Plex Mono', fontSize: '24px', lineHeight: '1.3', color: C.text1, marginTop: '16px' } }); k2.textContent = T(c.stop);
  const k1 = h('div', { class: 'tile', style: pos(1360, 452, 432) }, h('div', { class: 'v', style: { fontSize: '48px' } }), h('div', { class: 'l' }, withLabel('If we stop at gate\u00a01', c.label)), k2);
  root.append(lg, k1); gsap.set([lg, k1, k2, ch.ghost!], { autoAlpha: 0 });
  st.step(t => opening(tl, fr, t));
  st.step(t => { fade(tl, [lg, ...ticks, unit], t, 0.4, 0, 0); return ch.reveal(tl, t, 2.6, 0, 1, 'none'); });
  st.step(t => { tl.fromTo(ch.ghost!, { autoAlpha: 0 }, { autoAlpha: 1, duration: 1.0, ease: 'std' }, t); fade(tl, low, t + 0.8, 0.4, 0, 6); return t + 1.4; });
  st.step(t => { fade(tl, k1, t); countUp(tl, k1.querySelector('.v')!, D.stop_gate1.exposure, v => fm(v), t + 0.1, 1.2); return fade(tl, k2, t + 0.5) + 0.8; });
  return st.done('Downside: 25% sellable, rollout one year later, costs +15%: payback 6.4 years, NPV over five years −€33.8m. If the Board stops at gate 1, the exposure is €23.2m, and the security baseline in all ten plants stays.'.replace('6.4', D.downside.payback.toFixed(1)).replace('−€33.8m', fm(D.downside.npv5)).replace('€23.2m', fm(D.stop_gate1.exposure)));
}

export function bRisk(root: HTMLElement): Built {
  const c = B('risklimits'), st = new Steps(), tl = st.tl, fr = frame(root, 'Backup · risk limits', c.title, right(4));
  const its = c.items.map((it: any, i: number) => { const e = h('div', { class: 'item', style: { ...pos(128 + i * 568, 520, 512), position: 'absolute', borderTop: `2px solid ${i === 2 ? C.text3 : C.accentLight}`, paddingTop: '22px' } }, h('div', { class: 'k', text: it.k }), h('div', { class: 't', text: it.t })); root.append(e); gsap.set(e, { autoAlpha: 0 }); return e; });
  const d4 = h('div', { style: { ...pos(128, 770, 1664), position: 'absolute', fontSize: '32px', lineHeight: '1.32', color: C.text2 } }); d4.textContent = 'Decision 4 · ' + DEC[3].text; root.append(d4); gsap.set(d4, { autoAlpha: 0 });
  st.step(t => opening(tl, fr, t));
  its.forEach((e: HTMLElement) => st.step(t => fade(tl, e, t, 0.5, 0, 16) + 0.1));
  st.step(t => fade(tl, d4, t, 0.5, 0, 10));
  return st.done('Category A is the default for every use case. Category B means the AI never writes to the PLC itself: OT builds a fixed PLC function with hard limits, and the plant manager decides per line at go-live.');
}

export function bRoad(root: HTMLElement): Built {
  const c = B('roadmap'), st = new Steps(), tl = st.tl, fr = frame(root, 'Backup · roadmap', c.title, right(5));
  const S = D.structure;
  const row = plantRow(fr.svg, 128, 520, 1664, 128);
  const tags = row.cx.map((cx, i) => s('text', { x: cx, y: 690, class: 'ax', 'text-anchor': 'middle', text: 'Plant ' + (i + 1) }));
  fr.svg.append(...tags);
  const legacy = Array.from({ length: S.legacy_lines }, (_, i) => s('rect', { x: 128 + i * (1664 / S.legacy_lines), y: 800, width: 1664 / S.legacy_lines - 10, height: 40, fill: C.layer2, stroke: C.layer3 }));
  fr.svg.append(...legacy);
  const lab = (txt: string, y: number) => { const e = h('div', { class: 'caption', style: pos(128, y) }); e.textContent = txt; root.append(e); gsap.set(e, { autoAlpha: 0 }); return e; };
  const l1 = lab(`Batch 1 · pilot + ${S.batch1.plants - 1} · live ${S.batch1.live} · tranche 1 ${fm(D.invest_year[0])}`, 460);
  const l2 = lab(`Next batches · ${S.next.plants} plants · live ${S.next.live} · after gate 1 · ${fm(D.invest_year[1])}`, 720);
  const l3 = lab(`Legacy batch · ${S.legacy.lines} lines · isolated 2027, migrated ${S.legacy.live} · after gate 2 · ${fm(D.invest_year[2])}`, 870);
  gsap.set([...row.tiles, ...legacy], { autoAlpha: 0.35 }); gsap.set(tags, { autoAlpha: 0.7 });
  const lit = (els: SVGElement[], t: number, col: string) => { tl.to(els, { autoAlpha: 1, attr: { fill: col }, duration: 0.5, ease: 'prod', stagger: 0.08 }, t); };
  st.step(t => { const e = opening(tl, fr, t); return e; });
  st.step(t => { lit(row.tiles.slice(0, S.batch1.plants), t, C.pos); fade(tl, l1, t, 0.4, 0, 6); return t + 1; });
  st.step(t => { lit(row.tiles.slice(S.batch1.plants), t, C.viz2); fade(tl, l2, t, 0.4, 0, 6); return t + 1.2; });
  st.step(t => { lit(legacy, t, C.viz2); fade(tl, l3, t, 0.4, 0, 6); return t + 1.6; });
  return st.done('Batch 1 is the pilot plant plus two, live in Q3 2027. The next seven plants go live in Q2–Q4 2028 after gate 1; the 18 legacy lines are isolated in 2027 and migrated in 2029 after gate 2.');
}

// ---------------- Backup B6: risk matrix (deck appendix A4) ----------------
type Risk = { n: string; name: string; likelihood: string; impact: string; measure: string; codes: string[]; objectives: string[] };
const RL = ['low', 'medium', 'high'];
const heatOf = (l: string, i: string) => { const sc = RL.indexOf(l) + RL.indexOf(i); return sc >= 4 ? C.neg : sc === 3 ? C.warn : sc === 2 ? C.accentMid : C.text4; };
export function bMatrix(root: HTMLElement): Built {
  const c = B('riskmatrix'), st = new Steps(), tl = st.tl;
  const R = (risksData as any).risks as Risk[];
  const W = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten'];
  const nHi = R.filter(r => r.impact === 'high').length;
  const title = c.title.replace('{{N}}', W[R.length][0].toUpperCase() + W[R.length].slice(1)).replace('{{H}}', W[nHi]);
  const fr = frame(root, 'Backup · risk matrix', title, right(6));
  const L = ['low', 'medium', 'high'];
  const gx = 250, gy = 396, cw = 196, chh = 148;  // grid: likelihood left→right, impact bottom→top
  const cellX = (l: string) => gx + L.indexOf(l) * cw, cellY = (i: string) => gy + (2 - L.indexOf(i)) * chh;
  const heat = (l: string, i: string) => { const sc = L.indexOf(l) + L.indexOf(i); return sc >= 4 ? C.neg : sc === 3 ? C.warn : sc === 2 ? C.accentMid : C.text4; };
  const cells: SVGElement[] = [];
  for (const i of L) for (const l of L) cells.push(s('rect', { x: cellX(l) + 2, y: cellY(i) + 2, width: cw - 4, height: chh - 4, fill: heat(l, i), 'fill-opacity': 0.14, stroke: C.layer3, 'stroke-width': 1 }));
  const ax: SVGElement[] = [
    ...L.map(l => s('text', { x: cellX(l) + cw / 2, y: gy + 3 * chh + 40, class: 'chart-label', 'text-anchor': 'middle', text: l })),
    ...L.map(i => s('text', { x: gx - 18, y: cellY(i) + chh / 2 + 9, class: 'chart-label', 'text-anchor': 'end', text: i })),
    s('text', { x: gx + 1.5 * cw, y: gy + 3 * chh + 82, class: 'chart-label', 'text-anchor': 'middle', style: `fill:${C.text1}`, text: c.x + ' →' }),
    s('text', { x: gx - 18, y: gy - 22, class: 'chart-label', 'text-anchor': 'end', style: `fill:${C.text1}`, text: c.y + ' ↑' }),
  ];
  // dots: up to three per row inside a cell
  const seen: Record<string, number> = {};
  const dots = R.map(r => {
    const k = r.likelihood + r.impact, j = seen[k] = (seen[k] ?? -1) + 1;
    const cx = cellX(r.likelihood) + 44 + (j % 3) * 54, cy = cellY(r.impact) + 46 + Math.floor(j / 3) * 56;
    const g = s('g', {}, s('circle', { cx, cy, r: 23, fill: heat(r.likelihood, r.impact) }), s('text', { x: cx, y: cy + 8, 'text-anchor': 'middle', style: `font:500 24px 'Plex Mono',monospace;fill:#0b0b0b`, text: r.n }));
    return g;
  });
  fr.svg.append(...cells, ...ax, ...dots);
  gsap.set([...cells, ...ax, ...dots], { autoAlpha: 0 });
  // list: number, risk, COBIT 2019 objectives
  const rows = R.map((r, i) => {
    const e = h('div', { style: { ...pos(880, 400 + i * 54, 912), position: 'absolute', display: 'grid', gridTemplateColumns: '52px 1fr', alignItems: 'baseline', borderTop: `1px solid ${C.layer2}`, paddingTop: '8px' } },
      h('div', { class: 'mono', text: r.n, style: { fontSize: '24px', color: heat(r.likelihood, r.impact) } }),
      h('div', { text: r.name, style: { fontSize: '26px', color: C.text1, whiteSpace: 'nowrap', overflow: 'hidden', textOverflow: 'ellipsis' } }));
    root.append(e); gsap.set(e, { autoAlpha: 0 }); return e;
  });
  const hdr = h('div', { class: 'caption', style: { ...pos(880, 352, 912), display: 'flex', justifyContent: 'space-between', fontSize: '24px', color: C.text3 } }, h('span', { text: 'Risk' }), h('span', { text: 'COBIT 2019 objectives: next screen' }));
  const src = h('div', { class: 'caption', style: { ...pos(128, 976), fontSize: '22px', color: C.text3 } }); src.append(withLabel(c.source, c.label));
  root.append(hdr, src); gsap.set([hdr, src], { autoAlpha: 0 });
  st.step(t => { const e = opening(tl, fr, t); fade(tl, cells, t + 0.5, 0.4, 0.03, 0); fade(tl, [...ax, src], t + 0.7, 0.4, 0, 0); return e; });
  st.step(t => { tl.fromTo(dots, { autoAlpha: 0, scale: 0, transformOrigin: '50% 50%' }, { autoAlpha: 1, scale: 1, duration: 0.5, ease: 'back.out(2)', stagger: 0.08 }, t); return t + 0.5 + 0.08 * dots.length; });
  st.step(t => { fade(tl, hdr, t, 0.3, 0, 0); return fade(tl, rows, t + 0.1, 0.4, 0.07, 10) + 0.2; });
  return st.done(R.map(r => `${r.n}. ${r.name} (likelihood ${r.likelihood}, impact ${r.impact}): ${r.measure}.`).join(' ') + ' Likelihood and impact are the group\'s assessment before measures.');
}

// ---------------- Backup B7: the COBIT 2019 objectives per risk, by name ----------------
export function bCobit(root: HTMLElement): Built {
  const c = B('riskcobit'), st = new Steps(), tl = st.tl;
  const R = (risksData as any).risks as Risk[];
  const fr = frame(root, 'Backup · risk matrix and COBIT 2019', c.title, right(7));
  const wrap = h('div', { style: { ...pos(128, 356, 1664), position: 'absolute' } });
  const hdr = h('div', { style: { display: 'grid', gridTemplateColumns: '52px 620px 1fr', columnGap: '24px', fontFamily: 'Plex Mono', fontSize: '24px', color: C.text3, paddingBottom: '10px' } },
    h('span', { text: '#' }), h('span', { text: 'Risk' }), h('span', { text: 'COBIT 2019 objectives' }));
  const rows = R.map(r => h('div', { style: { display: 'grid', gridTemplateColumns: '52px 620px 1fr', columnGap: '24px', alignItems: 'baseline', borderTop: `1px solid ${C.layer2}`, padding: '6px 0' } },
    h('div', { class: 'mono', text: r.n, style: { fontSize: '24px', color: heatOf(r.likelihood, r.impact) } }),
    h('div', { text: r.name, style: { fontSize: '26px', color: C.text1 } }),
    h('div', { text: r.objectives.join(' · '), style: { fontSize: '26px', color: C.text2 } })));
  wrap.append(hdr, ...rows); root.append(wrap);
  const src = h('div', { class: 'caption', style: { ...pos(128, 976), fontSize: '22px', color: C.text3 } }); src.append(withLabel(c.source, c.label));
  root.append(src); gsap.set([hdr, ...rows, src], { autoAlpha: 0 });
  st.step(t => { const e = opening(tl, fr, t); fade(tl, [hdr, src], t + 0.5, 0.4, 0, 0); return e; });
  st.step(t => fade(tl, rows, t, 0.4, 0.07, 10) + 0.2);
  return st.done(R.map(r => `${r.n}. ${r.name}: ${r.measure}; anchored in ${r.objectives.join(' and ')}.`).join(' '));
}
