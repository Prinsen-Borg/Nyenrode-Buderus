// Shared helpers: data, formatting, DOM and the five moves.
import gsap from 'gsap';
import { SplitText } from 'gsap/SplitText';
import { DrawSVGPlugin } from 'gsap/DrawSVGPlugin';
import { CustomEase } from 'gsap/CustomEase';
import buca from './data/buca.json';
import decisions from './data/decisions.json';
import content from './content.en.json';
import { C, M } from './tokens';

gsap.registerPlugin(SplitText, DrawSVGPlugin, CustomEase);
export { gsap, C };
export const D: any = buca;
export const K: any = content;
export const DEC: { title: string; text: string }[] = decisions.decisions;

// ---------- formatting (English, as in the board deck: €55.3m, 2.9 years) ----------
const get = (p: string) => p.split('.').reduce((o: any, k) => (o == null ? undefined : o[k]), D);
export const fm = (x: number, d = 1) => (x < 0 ? '−' : '') + '€' + Math.abs(x).toFixed(d) + 'm';
export const fn = (x: number, d = 1) => (x < 0 ? '−' : '') + Math.abs(x).toFixed(d);
export function T(s: string): string {
  return s.replace(/\{\{(\w+):([\w.]+)\}\}/g, (_, f, p) => {
    const v = get(p);
    if (v === undefined || v === null) throw new Error('content token without data: ' + p);
    switch (f) {
      case 'm': return fm(v);
      case 'n': return fn(v);
      case 'i': return String(Math.round(v));
      case 'y': return v.toFixed(1) + ' years';
      case 'p': return Math.round(v * 100) + '%';
      case 'p1': return (v * 100).toFixed(1) + '%';
      case 's': return String(v);
    }
    throw new Error('unknown format ' + f);
  });
}

// ---------- DOM ----------
type Attrs = Record<string, any>;
export function h(tag: string, a: Attrs = {}, ...kids: (Node | string | null | undefined)[]): HTMLElement {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(a)) {
    if (k === 'style' && typeof v === 'object') Object.assign(e.style, v);
    else if (k === 'text') e.textContent = v;
    else e.setAttribute(k, String(v));
  }
  for (const c of kids) if (c != null) e.append(c);
  return e;
}
const NS = 'http://www.w3.org/2000/svg';
export function s(tag: string, a: Attrs = {}, ...kids: (Node | string | null | undefined)[]): SVGElement {
  const e = document.createElementNS(NS, tag) as SVGElement;
  for (const [k, v] of Object.entries(a)) {
    if (k === 'text') e.textContent = v; else e.setAttribute(k, String(v));
  }
  for (const c of kids) if (c != null) e.append(c);
  return e;
}
export const pos = (x: number, y: number, w?: number, hh?: number) =>
  ({ left: x + 'px', top: y + 'px', ...(w ? { width: w + 'px' } : {}), ...(hh ? { height: hh + 'px' } : {}) });
/** text with an optional [label] chip, e.g. "OT is critical" + group */
export function withLabel(t: string, label?: string) {
  const f = document.createDocumentFragment();
  f.append(T(t));
  if (label) f.append(h('span', { class: 'label', text: K.meta.labels[label] || label }));
  return f;
}

// ---------- motion vocabulary ----------
const bez = (cb: string) => { const [a, b, c, d] = cb.match(/[\d.]+/g)!.map(Number); return `M0,0 C${a},${b} ${c},${d} 1,1`; };
CustomEase.create('enter', bez(M.entranceExpressive));
CustomEase.create('std', bez(M.standardExpressive));
CustomEase.create('exit', bez(M.exitExpressive));
CustomEase.create('prod', bez(M.standardProductive));
CustomEase.create('prodIn', bez(M.entranceProductive));
export const DUR = { slow: parseFloat(M.slow02) / 1000, mid: parseFloat(M.slow01) / 1000, fast: parseFloat(M.moderate02) / 1000 };

type TL = gsap.core.Timeline;
const splits = new WeakMap<Element, SplitText>();
function lines(el: HTMLElement) {
  let sp = splits.get(el);
  if (!sp) { sp = SplitText.create(el, { type: 'lines', mask: 'lines', linesClass: 'ln', deepSlice: false }); splits.set(el, sp); }
  return sp.lines as HTMLElement[];
}
/** Line reveal: a statement is made. Lines rise from behind a mask, one by one. */
export function reveal(tl: TL, el: HTMLElement, at: number, stagger = 0.11, dur = 0.95) {
  const ls = lines(el);
  tl.fromTo(ls, { yPercent: 112 }, { yPercent: 0, duration: dur, ease: 'enter', stagger }, at);
  return at + dur + stagger * (ls.length - 1);
}
export function unreveal(tl: TL, el: HTMLElement, at: number, dur = 0.5) {
  const ls = lines(el);
  tl.to(ls, { yPercent: -112, duration: dur, ease: 'exit', stagger: 0.05 }, at);
  return at + dur;
}
/** Count-up: a number is earned. */
export function countUp(tl: TL, el: Element, to: number, f: (v: number) => string, at: number, dur = 1.5, from = 0) {
  const o = { v: from };
  el.textContent = f(from);
  tl.fromTo(o, { v: from }, { v: to, duration: dur, ease: 'power3.out', onUpdate: () => { el.textContent = f(o.v); } }, at);
  return at + dur;
}
/** Draw: time passes. A path draws along its length. */
export function draw(tl: TL, el: Element | Element[], at: number, dur = 1.6, ease = 'std', stagger = 0) {
  tl.fromTo(el, { drawSVG: '0%' }, { drawSVG: '100%', duration: dur, ease, stagger }, at);
  return at + dur;
}
/** Spring: value lands. Reserved for business-case highlights and the five decisions. */
export function spring(tl: TL, el: Element | Element[], at: number, stagger = 0.14, dur = 0.9) {
  tl.fromTo(el, { autoAlpha: 0, y: 46, scale: 0.94 }, { autoAlpha: 1, y: 0, scale: 1, duration: dur, ease: 'back.out(1.5)', stagger }, at);
  return at + dur;
}
export function springBar(tl: TL, el: Element | Element[], at: number, origin = '50% 100%', stagger = 0.18, dur = 0.85) {
  tl.fromTo(el, { scaleY: 0, transformOrigin: origin }, { scaleY: 1, duration: dur, ease: 'back.out(1.35)', stagger }, at);
  return at + dur;
}
/** Small state change or supporting text: productive fade. */
export function fade(tl: TL, el: Element | Element[], at: number, dur = 0.5, stagger = 0.08, dy = 14) {
  tl.fromTo(el, { autoAlpha: 0, y: dy }, { autoAlpha: 1, y: 0, duration: dur, ease: 'prodIn', stagger }, at);
  return at + dur;
}
export function out(tl: TL, el: Element | Element[], at: number, dur = 0.4) {
  tl.to(el, { autoAlpha: 0, duration: dur, ease: 'prod' }, at);
  return at + dur;
}
/** Light sweep over a headline (key moments only). */
export function sweep(tl: TL, host: HTMLElement, at: number, dur = 1.3) {
  const sw = h('div', { class: 'sweep', text: host.textContent || '' });
  sw.style.font = 'inherit';
  host.style.position = host.style.position || 'absolute';
  host.append(sw);
  gsap.set(sw, { autoAlpha: 0 });
  tl.fromTo(sw, { autoAlpha: 1, backgroundPosition: '-200% 0' }, { backgroundPosition: '300% 0', duration: dur, ease: 'std', immediateRender: false }, at);
  tl.set(sw, { autoAlpha: 0 }, at + dur);
}
export const hidden = (el: Element | Element[]) => gsap.set(el, { autoAlpha: 0 });

// seeded random for deterministic traces
export function rng(seed: number) { let x = seed % 2147483647; if (x <= 0) x += 2147483646; return () => (x = (x * 16807) % 2147483647) / 2147483647; }
