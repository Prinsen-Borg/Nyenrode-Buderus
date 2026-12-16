// Stage, scene registry and the deterministic controller (timelines with labelled steps).
import { gsap, h, s, K, T } from './lib';

type TL = gsap.core.Timeline;
export interface Built { tl: TL; starts: number[]; ends: number[]; loop?: boolean; auto?: boolean; notes?: string }
export interface SceneDef { key: string; num: number | null; title: string; kind: 'lobby' | 'film' | 'keynote' | 'end' | 'backup'; build: (root: HTMLElement) => Built }

/** Step builder for presenter-driven scenes: each step is a build. */
export class Steps {
  tl = gsap.timeline({ paused: true });
  starts: number[] = []; ends: number[] = [];
  step(fn: (t: number) => number | void, gap = 0) {
    const t0 = this.tl.duration() + gap;
    this.starts.push(t0);
    const e = fn(t0);
    const end = Math.max(this.tl.duration(), typeof e === 'number' ? e : 0);
    if (end > this.tl.duration()) this.tl.set({}, {}, end);   // pad the timeline to the step's end
    this.ends.push(end);
    return t0;
  }
  done(notes?: string): Built { return { tl: this.tl, starts: this.starts, ends: this.ends, notes }; }
}

export class Player {
  stage: HTMLElement; scenes: SceneDef[]; seq: string[];
  built = new Map<string, { root: HTMLElement; b: Built }>();
  cur = -1; step = 0; drive: gsap.core.Tween | gsap.core.Timeline | null = null; busy = false;
  wipe!: HTMLElement; black!: HTMLElement; notes!: HTMLElement; overview!: HTMLElement; hud!: HTMLElement; layer!: HTMLElement;
  typed = ''; ovSel = 0;
  /** Few-clicks mode: one click plays a whole group of builds. groups[key] = the last build of each group (0-based). */
  few = false; groups: Record<string, number[]> = {};
  /** One-click mode: a click only changes slides; each slide plays all its pictures by itself, holding each for `hold` seconds. */
  one = false; hold = 15;
  onShow: (() => void) | null = null;

  constructor(stage: HTMLElement, scenes: SceneDef[], seq: string[]) {
    this.stage = stage; this.scenes = scenes; this.seq = seq;
    this.layer = h('div', { class: 'layer', id: 'scenes' });
    this.wipe = h('div', { class: 'layer', id: 'wipe' });
    for (let i = 0; i < 16; i++) this.wipe.append(h('i'));
    this.black = h('div', { class: 'layer', id: 'black' });
    this.notes = h('div', { id: 'notes' });
    this.hud = h('div', { id: 'hud' });
    this.overview = h('div', { id: 'overview' });
    stage.append(this.layer, h('div', { class: 'layer', id: 'vignette' }), h('div', { class: 'layer', id: 'grain' }), this.wipe, this.notes, this.overview, this.hud, this.black);
  }
  idx(key: string | number) {
    if (typeof key === 'number' || /^\d+$/.test(String(key))) return this.scenes.findIndex(d => d.num === Number(key));
    return this.scenes.findIndex(d => d.key === key);
  }
  ensure(i: number) {
    const d = this.scenes[i];
    let e = this.built.get(d.key);
    if (!e) {
      const root = h('div', { class: 'scene on', 'data-scene': d.key });
      this.layer.append(root);
      const b = d.build(root);
      e = { root, b };
      this.built.set(d.key, e);
    }
    return e;
  }
  show(i: number) {
    for (const [k, v] of this.built) v.root.classList.toggle('on', k === this.scenes[i].key);
    const prev = this.cur >= 0 ? this.built.get(this.scenes[this.cur].key) : null;
    if (prev && this.cur !== i) { prev.b.tl.pause(); }
    this.cur = i;
    const e = this.ensure(i);
    e.root.classList.add('on');
    this.renderNotes();
    this.onShow?.();
    return e;
  }
  /** The builds where a click stops: every build, or in few-clicks mode only the end of each group. */
  stops(i = this.cur) {
    const d = this.scenes[i], n = this.ensure(i).b.starts.length;
    if (d.kind === 'film' || d.kind === 'lobby') return [...Array(n).keys()];
    if (this.one) return [n - 1];
    if (!this.few) return [...Array(n).keys()];
    const g = (this.groups[d.key] ?? [n - 1]).filter(x => x < n);
    return g[g.length - 1] === n - 1 ? g : [...g, n - 1];
  }
  /** One-click mode: play every picture of the slide in a row, with a hold between pictures. */
  autoPlay(i: number) {
    const d = this.scenes[i], b = this.ensure(i).b, n = b.starts.length;
    const g = (this.groups[d.key] ?? [n - 1]).filter(x => x < n);
    if (g[g.length - 1] !== n - 1) g.push(n - 1);
    this.kill();
    const tl = gsap.timeline({ onComplete: () => { this.drive = null; } });
    let at = b.tl.time();
    g.forEach((e, k) => {
      if (k > 0) tl.to({}, { duration: this.hold });
      const end = b.ends[e];
      tl.to(b.tl, { time: end, duration: Math.max(0.01, (end - at) / (k === 0 && e === 0 ? 1 : 1.25)), ease: 'none', onComplete: () => { this.step = e; } });
      at = end;
    });
    this.step = g[0];
    this.drive = tl;
  }
  kill() { if (this.drive) { this.drive.kill(); this.drive = null; } }
  playTo(tl: TL, end: number, speed = 1) {
    this.kill();
    const d = Math.max(0, end - tl.time());
    if (d === 0) { tl.time(end, false); return; }
    this.drive = gsap.to(tl, { time: end, duration: d / speed, ease: 'none', onComplete: () => { this.drive = null; } });
  }
  /** Deterministic jump: scene, step, seconds into the step (default: the step's end state). */
  go(key: string | number, step = 0, t?: number) {
    const i = typeof key === 'number' && !this.scenes.some(d => d.num === key) ? key : this.idx(key);
    if (i < 0) throw new Error('no scene ' + key);
    this.kill(); this.busy = false;
    const e = this.show(i), b = e.b;
    const st = Math.max(0, Math.min(step, b.starts.length - 1));
    this.step = st;
    const time = t === undefined ? b.ends[st] : Math.min(b.starts[st] + t, b.ends[st]);
    if (b.loop) { b.tl.pause(); b.tl.time(t ?? 0, false); }
    else { b.tl.pause(); b.tl.time(0, false); b.tl.time(time, false); }
    this.flashHud();
    return this.state();
  }
  /** Absolute time in a scene (film: seconds from the start). */
  goTime(key: string | number, t: number) {
    const i = this.idx(key); this.kill(); this.busy = false;
    const b = this.show(i).b; b.tl.pause(); b.tl.time(0, false); b.tl.time(t, false);
    this.step = Math.max(0, b.starts.filter(s0 => s0 <= t + 1e-6).length - 1);
    return this.state();
  }
  /** Enter a scene from the start and play (film plays through; keynote plays its first build). */
  enter(i: number, from: 'fwd' | 'back') {
    const e = this.show(i), b = e.b;
    this.kill();
    if (from === 'back') { this.step = b.starts.length - 1; b.tl.pause(); b.tl.time(b.ends[this.step], false); return; }
    this.step = 0;
    b.tl.pause(); b.tl.time(0, false);
    if (b.loop) { b.tl.play(0); return; }
    if (!b.auto && this.one) { this.autoPlay(i); return; }
    if (!b.auto && this.few) { this.step = this.stops(i)[0]; this.playTo(b.tl, b.ends[this.step], this.step > 0 ? 1.25 : 1); return; }
    this.playTo(b.tl, b.auto ? b.ends[b.ends.length - 1] : b.ends[0]);
  }
  transition(to: number, from: 'fwd' | 'back') {
    if (from === 'back') { this.enter(to, 'back'); this.flashHud(); return; }
    const cols = Array.from(this.wipe.children);
    const kind = this.scenes[this.cur]?.kind;
    this.busy = true;
    if (kind === 'lobby') {
      gsap.timeline({ onComplete: () => { this.busy = false; } })
        .to(this.black, { opacity: 1, duration: 0.7, ease: 'prod' })
        .add(() => { this.enter(to, 'fwd'); })
        .to(this.black, { opacity: 0, duration: 0.01 });
      return;
    }
    gsap.timeline({ onComplete: () => { this.busy = false; } })
      .fromTo(cols, { scaleY: 0, transformOrigin: '50% 100%' }, { scaleY: 1, duration: 0.34, ease: 'enter', stagger: 0.018 })
      .add(() => { this.enter(to, 'fwd'); })
      .to(cols, { scaleY: 0, transformOrigin: '50% 0%', duration: 0.34, ease: 'exit', stagger: 0.018 });
    this.flashHud();
  }
  seqPos() { return this.seq.indexOf(this.scenes[this.cur].key); }
  next() {
    if (this.busy) return;
    const d = this.scenes[this.cur], b = this.built.get(d.key)!.b;
    if (d.kind === 'lobby') return this.transition(this.idx('film'), 'fwd');
    if (d.kind === 'film') {
      const t = b.tl.time();
      const end = b.ends[b.ends.length - 1];
      if (t >= end - 0.05) return this.goSeq(1);
      const k = b.starts.findIndex(s0 => s0 > t + 0.01);
      const target = k < 0 ? end : b.starts[k];
      this.step = Math.max(0, k);
      b.tl.time(target, false); this.playTo(b.tl, end); return;
    }
    if (this.one) { this.kill(); this.goSeq(1); return; }
    const t = b.tl.time();
    if (t < b.ends[this.step] - 0.01) { this.kill(); b.tl.time(b.ends[this.step], false); return; } // finish the running build first
    const nx = this.stops().find(x => x > this.step);
    if (nx !== undefined) { const multi = nx - this.step > 1; this.step = nx; this.playTo(b.tl, b.ends[this.step], multi ? 1.25 : 1); this.flashHud(); return; }
    this.goSeq(1);
  }
  prev() {
    if (this.busy) return;
    const d = this.scenes[this.cur], b = this.built.get(d.key)!.b;
    this.kill();
    if (d.kind === 'film') {
      const t = b.tl.time();
      const k = [...b.starts].reverse().findIndex(s0 => s0 < t - 1.0);
      if (k < 0) return this.goSeq(-1);
      const target = b.starts[b.starts.length - 1 - k];
      b.tl.time(target, false); this.playTo(b.tl, b.ends[b.ends.length - 1]); return;
    }
    if (this.one) { this.goSeq(-1); return; }
    const pv = this.stops().filter(x => x < this.step).pop();
    if (pv !== undefined) { this.step = pv; b.tl.time(b.ends[this.step], false); this.flashHud(); return; }
    this.goSeq(-1);
  }
  goSeq(dir: 1 | -1) {
    const p = this.seqPos();
    if (p < 0) { // a backup scene: back to the end card
      if (dir < 0) return this.transition(this.idx('end'), 'back');
      const bi = this.scenes.filter(s0 => s0.kind === 'backup').map(s0 => this.idx(s0.key));
      const j = bi.indexOf(this.cur);
      if (j >= 0 && j < bi.length - 1) return this.transition(bi[j + 1], 'fwd');
      return;
    }
    const q = p + dir;
    if (q < 0 || q >= this.seq.length) return;
    this.transition(this.idx(this.seq[q]), dir > 0 ? 'fwd' : 'back');
  }
  replay() { const b = this.built.get(this.scenes[this.cur].key)!.b; this.enter(this.cur, 'fwd'); if (b.auto) return; }
  /** Navigation pane: open a scene at its start and play its first build. */
  open(i: number) {
    if (this.busy || i < 0) return;
    if (i === this.cur && this.scenes[i].kind !== 'film') { this.enter(i, 'fwd'); return; }
    this.transition(i, 'fwd');
  }
  /** Navigation pane: play the film from a chapter. */
  filmAt(t: number) {
    if (this.busy) return;
    const b = this.ensure(this.idx('film')).b;
    this.goTime('film', t);
    this.playTo(b.tl, b.ends[b.ends.length - 1]);
  }
  jump(n: number) { const i = this.idx(n); if (i >= 0) { this.overview.classList.remove('on'); this.transition(i, i > this.cur ? 'fwd' : 'back'); } }
  state() { const d = this.scenes[this.cur]; const b = this.built.get(d.key)!.b; return { scene: d.key, num: d.num, step: this.step, steps: b.starts.length, t: +b.tl.time().toFixed(3), duration: +b.tl.duration().toFixed(3), busy: this.busy || !!this.drive }; }
  renderNotes() {
    const d = this.scenes[this.cur]; const b = this.built.get(d.key)?.b;
    this.notes.replaceChildren(h('div', { class: 'h', text: `Notes · ${d.title}` }), h('div', { text: b?.notes || 'No notes for this scene.' }));
  }
  hudTimer: any = 0;
  flashHud() {
    const st = this.state();
    const sp = this.stops();
    this.hud.textContent = this.one ? `${st.num ?? st.scene} · one click per slide` : this.few && sp.length !== st.steps
      ? `${st.num ?? st.scene} · click ${sp.indexOf(st.step) + 1 || '–'}/${sp.length} · few clicks`
      : `${st.num ?? st.scene} · build ${st.step + 1}/${st.steps}${this.few ? ' · few clicks' : ''}`;
    this.hud.classList.add('on'); clearTimeout(this.hudTimer);
    this.hudTimer = setTimeout(() => this.hud.classList.remove('on'), 1200);
    if (!document.body.classList.contains('rehearse')) this.hud.classList.remove('on');
  }
  buildOverview() {
    const g = h('div', { class: 'g' });
    this.scenes.forEach((d, i) => {
      const b = h('button', { 'data-i': i }, h('span', { class: 'n', text: d.num === null ? d.key : String(d.num) }), h('span', { class: 't', text: d.title }));
      b.addEventListener('click', () => { this.overview.classList.remove('on'); this.transition(i, i > this.cur ? 'fwd' : 'back'); });
      g.append(b);
    });
    this.overview.replaceChildren(h('h2', { text: 'Overview · type a number and Enter, or choose' }), g);
  }
  toggleOverview() {
    this.overview.classList.toggle('on');
    if (this.overview.classList.contains('on')) { this.ovSel = this.cur; this.markOv(); }
  }
  markOv() { this.overview.querySelectorAll('button').forEach((b, i) => b.classList.toggle('sel', i === this.ovSel)); }
}

export { s, T, K };
