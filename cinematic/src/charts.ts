// Hand-built SVG charts on the fixed 1920x1080 stage. Geometry from d3-scale / d3-shape; every mark animatable.
import { scaleLinear } from 'd3-scale';
import { line, area, curveMonotoneX } from 'd3-shape';
import { s, D, C, fm, fn, gsap } from './lib';

type TL = gsap.core.Timeline;
let uid = 0;

export interface CashOpts { x: number; y: number; w: number; h: number; cum: number[]; ymin: number; ymax: number; years?: number; ghost?: number[] }
/** Cumulative cash-flow chart: zero line, red below / green above, line revealed left to right with a live head. */
export function cashChart(parent: SVGElement, o: CashOpts) {
  const id = 'cc' + uid++;
  const n = o.years ?? o.cum.length;
  const x = scaleLinear().domain([0, n]).range([o.x, o.x + o.w]);
  const y = scaleLinear().domain([o.ymin, o.ymax]).range([o.y + o.h, o.y]);
  const pts: [number, number][] = [[0, 0], ...o.cum.slice(0, n).map((v, i) => [i + 1, v] as [number, number])];
  const ln = line<[number, number]>().x(d => x(d[0])).y(d => y(d[1])).curve(curveMonotoneX);
  const ar = area<[number, number]>().x(d => x(d[0])).y0(y(0)).y1(d => y(d[1])).curve(curveMonotoneX);
  const y0 = y(0);
  const g = s('g', { class: 'cash' });
  const defs = s('defs', {},
    s('clipPath', { id: id + 'r' }, s('rect', { x: o.x - 4, y: o.y - 200, width: 0, height: o.h + 400, class: 'rv' })),
    s('clipPath', { id: id + 'a' }, s('rect', { x: o.x - 10, y: o.y - 400, width: o.w + 20, height: y0 - o.y + 400 })),
    s('clipPath', { id: id + 'b' }, s('rect', { x: o.x - 10, y: y0, width: o.w + 20, height: o.y + o.h - y0 + 400 })),
    s('linearGradient', { id: id + 'gp', x1: 0, x2: 0, y1: 0, y2: 1 }, s('stop', { offset: 0, 'stop-color': C.pos, 'stop-opacity': 0.34 }), s('stop', { offset: 1, 'stop-color': C.pos, 'stop-opacity': 0.04 })),
    s('linearGradient', { id: id + 'gn', x1: 0, x2: 0, y1: 0, y2: 1 }, s('stop', { offset: 0, 'stop-color': C.neg, 'stop-opacity': 0.05 }), s('stop', { offset: 1, 'stop-color': C.neg, 'stop-opacity': 0.34 })));
  g.append(defs);
  // year ticks and labels
  const axis = s('g', { class: 'axis' });
  for (let i = 0; i <= n; i++) axis.append(s('line', { x1: x(i), x2: x(i), y1: y0 - 10, y2: y0 + 10, stroke: C.text4, 'stroke-width': 1.5 }));
  const yl: SVGElement[] = [];
  for (let i = 0; i < n; i++) { const t = s('text', { x: x(i + 0.5), y: o.y + o.h + 52, class: 'ax', 'text-anchor': 'middle', text: String(D.years[0] + i) }); yl.push(t); axis.append(t); }
  const zero = s('line', { x1: o.x, x2: o.x + o.w, y1: y0, y2: y0, stroke: C.text3, 'stroke-width': 2 });
  const zl = s('text', { x: o.x - 18, y: y0 + 8, class: 'ax', 'text-anchor': 'end', text: '0' });
  g.append(zero, zl, axis);
  let ghost: SVGElement | null = null;
  if (o.ghost) {
    const gp: [number, number][] = [[0, 0], ...o.ghost.slice(0, n).map((v, i) => [i + 1, v] as [number, number])];
    ghost = s('path', { d: ln(gp)!, fill: 'none', stroke: C.text3, 'stroke-width': 3, 'stroke-dasharray': '10 10', opacity: 0.9 });
    g.append(ghost);
  }
  const rv = s('g', { 'clip-path': `url(#${id}r)` });
  const areaA = s('path', { d: ar(pts)!, fill: `url(#${id}gp)`, 'clip-path': `url(#${id}a)` });
  const areaB = s('path', { d: ar(pts)!, fill: `url(#${id}gn)`, 'clip-path': `url(#${id}b)` });
  const lineA = s('path', { d: ln(pts)!, fill: 'none', stroke: C.pos, 'stroke-width': 5, 'clip-path': `url(#${id}a)`, 'stroke-linejoin': 'round' });
  const lineB = s('path', { d: ln(pts)!, fill: 'none', stroke: C.neg, 'stroke-width': 5, 'clip-path': `url(#${id}b)`, 'stroke-linejoin': 'round' });
  rv.append(areaA, areaB, lineB, lineA);
  g.append(rv);
  const head = s('circle', { r: 9, fill: C.text1, cx: o.x, cy: y0 });
  const halo = s('circle', { r: 22, fill: 'none', stroke: C.text1, 'stroke-opacity': 0.35, 'stroke-width': 2, cx: o.x, cy: y0 });
  g.append(halo, head);
  parent.append(g);
  // lookup of the drawn curve: y at any x (sample the real path, so markers sit on it)
  const probe = lineA as unknown as SVGPathElement;
  const L = probe.getTotalLength();
  const samp: [number, number][] = [];
  for (let i = 0; i <= 600; i++) { const p = probe.getPointAtLength(L * i / 600); samp.push([p.x, p.y]); }
  samp.sort((a, b) => a[0] - b[0]);
  const yAt = (px: number) => {
    let lo = 0, hi = samp.length - 1;
    while (hi - lo > 1) { const m = (lo + hi) >> 1; if (samp[m][0] < px) lo = m; else hi = m; }
    const [x1, y1] = samp[lo], [x2, y2] = samp[hi];
    return x2 === x1 ? y1 : y1 + (y2 - y1) * (px - x1) / (x2 - x1);
  };
  // payback crossing (on the drawn curve)
  let cross = o.x + o.w;
  for (let px = x(1); px < o.x + o.w; px += 0.5) if (yAt(px) <= y0 && yAt(px - 0.5) > y0) { cross = px; break; }
  const rect = defs.querySelector('.rv') as SVGRectElement;
  const st = { p: 0 };
  const apply = () => {
    const px = o.x + o.w * st.p;
    rect.setAttribute('width', String(o.w * st.p + 4));
    const py = st.p <= 0 ? y0 : yAt(px);
    head.setAttribute('cx', String(px)); head.setAttribute('cy', String(py));
    halo.setAttribute('cx', String(px)); halo.setAttribute('cy', String(py));
    const c = py > y0 + 0.5 ? C.neg : C.pos;
    head.setAttribute('fill', st.p <= 0 ? C.text1 : c);
  };
  apply();
  return {
    g, x, y, y0, zero, zl, axis, yl, ghost, head, halo, cross, yAt,
    /** Draw: reveal the line from fraction a to b */
    reveal(tl: TL, at: number, dur: number, a = 0, b = 1, ease = 'none') {
      tl.fromTo(st, { p: a }, { p: b, duration: dur, ease, onUpdate: apply }, at);
      return at + dur;
    },
    /** time (seconds after `at`) at which a linear reveal of `dur` reaches stage x px */
    tAt(px: number, at: number, dur: number) { return at + dur * (px - o.x) / o.w; },
    set(p: number) { st.p = p; apply(); },
  };
}

/** gate glyph: two posts that slide apart when the gate opens */
export function gateGlyph(cx: number, cy: number, hgt = 56) {
  const g = s('g', { class: 'gate' });
  const a = s('rect', { x: cx - 10, y: cy - hgt / 2, width: 8, height: hgt, fill: C.accentLight });
  const b = s('rect', { x: cx + 2, y: cy - hgt / 2, width: 8, height: hgt, fill: C.accentLight });
  g.append(a, b);
  return { g, a, b, open(tl: TL, at: number) { tl.fromTo(a, { x: 0 }, { x: -12, duration: 0.45, ease: 'prod' }, at); tl.fromTo(b, { x: 0 }, { x: 12, duration: 0.45, ease: 'prod' }, at); } };
}

/** the ten plants as a row of Carbon tiles; returns rects and centres */
export function plantRow(parent: SVGElement, x0: number, y: number, w: number, size = 96, n = D.structure.plants) {
  const gap = (w - n * size) / (n - 1);
  const tiles: SVGElement[] = [], cx: number[] = [];
  const g = s('g', { class: 'plants' });
  for (let i = 0; i < n; i++) {
    const x = x0 + i * (size + gap);
    const t = s('rect', { x, y, width: size, height: size, fill: C.layer2, stroke: C.layer3, 'stroke-width': 1.5 });
    tiles.push(t); cx.push(x + size / 2); g.append(t);
  }
  parent.append(g);
  return { g, tiles, cx, size, y, gap };
}

export const money = (v: number) => fm(v);
export const num = (v: number) => fn(v);
