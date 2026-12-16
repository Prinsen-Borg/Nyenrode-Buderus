import './styles.css';
import { gsap, h, s, K, T, rng } from './lib';
import { Player } from './engine';
import type { SceneDef } from './engine';
import { buildFilm } from './film';
import { SLIDES } from './keynote';
import { buildNav } from './nav';
import { lobby, endcard, bGates, bSens, bDown, bRisk, bRoad, bMatrix, bCobit } from './extras';

const stage = document.getElementById('stage')!;
const q = new URLSearchParams(location.search);
if (q.has('still')) document.body.classList.add('still');
if (q.has('safe')) document.body.classList.add('safe');

// ---------- fixed 1920x1080 stage, scaled and letterboxed ----------
function fit() {
  const sc = Math.min(innerWidth / 1920, innerHeight / 1080);
  stage.style.transform = `translate(${(innerWidth - 1920 * sc) / 2}px, ${(innerHeight - 1080 * sc) / 2}px) scale(${sc})`;
}
addEventListener('resize', fit); fit();

// ---------- backdrop: Carbon 2x grid (16 columns, 32 px gutters, 128 px margins) with a slow drift ----------
const back = h('div', { class: 'layer', id: 'backdrop' });
const gw = h('div', { class: 'gridwrap' });
const gs = s('svg', { width: 2040, height: 1200, viewBox: '0 0 2040 1200' });
const colW = (1664 - 15 * 32) / 16;
for (let i = 0; i < 16; i++) {
  const x = 60 + 128 + i * (colW + 32);
  gs.append(s('line', { x1: x, x2: x, y1: 0, y2: 1200 }), s('line', { x1: x + colW, x2: x + colW, y1: 0, y2: 1200, class: 'r' }));
}
for (let y = 60; y <= 1140; y += 128) gs.append(s('line', { x1: 0, x2: 2040, y1: y, y2: y, class: 'r' }));
gw.append(gs); back.append(gw); stage.append(back);
const drift = gsap.timeline({ repeat: -1, yoyo: true }).to(gw, { x: -36, y: -18, duration: 28, ease: 'sine.inOut' });
if (document.body.classList.contains('still')) drift.pause(0);

// ---------- grain: a deterministic noise tile ----------
function grainTile() {
  const c = document.createElement('canvas'); c.width = c.height = 256;
  const x = c.getContext('2d')!; const img = x.createImageData(256, 256); const r = rng(42);
  for (let i = 0; i < img.data.length; i += 4) { const v = Math.floor(r() * 255); img.data[i] = img.data[i + 1] = img.data[i + 2] = v; img.data[i + 3] = 255; }
  x.putImageData(img, 0, 0); return c.toDataURL('image/png');
}

// ---------- scenes ----------
const slides = K.keynote.slides as any[];
export const BACKUPS = ['Gates and targets', 'Sensitivity', 'Downside scenario', 'Risk limits', 'Roadmap', 'Risk matrix', 'Risk matrix · COBIT 2019 objectives'];
const scenes: SceneDef[] = [
  { key: 'lobby', num: null, title: 'Lobby', kind: 'lobby', build: lobby },
  { key: 'film', num: 0, title: 'Film · ' + K.film.seconds + ' s', kind: 'film', build: buildFilm },
  ...SLIDES.map((b, i) => ({ key: 'slide' + (i + 1), num: i + 1, title: slides[i].section.replace(/^\d+ · /, '') + ' · ' + T(slides[i].headline).slice(0, 60) + '…', kind: 'keynote' as const, build: b })),
  { key: 'end', num: 11, title: 'End card · five decisions', kind: 'end', build: endcard },
  ...[bGates, bSens, bDown, bRisk, bRoad, bMatrix, bCobit].map((b, i) => ({ key: 'b' + (i + 1), num: 12 + i, title: 'Backup B' + (i + 1) + ' · ' + BACKUPS[i], kind: 'backup' as const, build: b })),
];
const seq = ['lobby', 'film', ...SLIDES.map((_, i) => 'slide' + (i + 1)), 'end'];

document.fonts.ready.then(() => {
  const P = new Player(stage, scenes, seq);
  (document.getElementById('grain') as HTMLElement).style.backgroundImage = `url(${grainTile()})`;
  // Few-clicks mode (?clicks=few, or the few-clicks file): one click shows a whole picture.
  // A slide whose later builds replace the picture keeps one click per picture.
  P.few = q.get('clicks') === 'few' || !!(window as any).__FEW;
  P.one = q.get('clicks') === 'one' || !!(window as any).__ONE;
  if (P.one) P.few = false;
  if (q.get('clicks') === 'all') P.few = P.one = false;
  if (q.has('hold')) P.hold = Math.max(2, Number(q.get('hold')) || 15);
  P.groups = { slide3: [0, 3], slide6: [0, 3, 4], slide7: [1, 4], slide8: [2, 3], slide9: [3, 4, 5] };
  if (P.few) document.body.classList.add('few');
  P.buildOverview();
  const NAV = buildNav(P);
  (window as any).stage = {
    go: (scene: string | number, step = 0, t?: number) => P.go(scene, step, t),
    goTime: (scene: string | number, t: number) => P.goTime(scene, t),
    state: () => P.state(),
    few: (on?: boolean) => { if (on !== undefined) P.few = on; return P.few; },
    one: (on?: boolean) => { if (on !== undefined) P.one = on; return P.one; },
    stops: () => P.stops(),
    scenes: () => scenes.map(d => ({ key: d.key, num: d.num, kind: d.kind, title: d.title, steps: P.ensure(scenes.indexOf(d)).b.starts.length, duration: P.ensure(scenes.indexOf(d)).b.tl.duration() })),
    play: () => { const b = P.built.get(scenes[P.cur].key)!.b; P.playTo(b.tl, b.ends[b.ends.length - 1]); },
    next: () => P.next(), prev: () => P.prev(),
    ready: true,
  };
  // start from the URL: ?scene=4&step=2&t=1.5  (scene: number as in the overview, or a key such as lobby, film, end, b3)
  const sc = q.get('scene');
  if (sc !== null) {
    const step = q.has('step') ? Math.max(0, Number(q.get('step')) - 1) : 0;
    const t = q.has('t') ? Number(q.get('t')) : undefined;
    const key = /^\d+$/.test(sc) ? Number(sc) : sc;
    if (sc === 'film' || key === 0) { if (q.has('step')) P.go('film', step, t); else P.goTime('film', t ?? 0); }
    else P.go(key as any, step, t);
    if (q.has('play')) (window as any).stage.play();
  } else P.enter(scenes.findIndex(d => d.key === 'lobby'), 'fwd');

  // ---------- keys (clickers send PageUp / PageDown) ----------
  addEventListener('keydown', e => {
    const k = e.key;
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    const ovOn = P.overview.classList.contains('on');
    if ((e.target as HTMLElement).closest?.('#nav') && (k === 'Enter' || k === ' ')) return; // a focused pane button handles it
    if (k === 'm' || k === 'M') { NAV.toggle(); return; }
    if (k === 'Escape' && NAV.isOpen()) { NAV.close(); return; }
    if (/^\d$/.test(k)) { P.typed = (P.typed + k).slice(-2); return; }
    if (k === 'Enter') { if (P.typed) { P.jump(Number(P.typed)); P.typed = ''; return; } if (ovOn) { const b = P.overview.querySelectorAll('button')[P.ovSel] as HTMLElement; b.click(); return; } }
    if (k === 'f' || k === 'F') { if (!document.fullscreenElement) document.documentElement.requestFullscreen?.().catch(() => {}); else document.exitFullscreen?.(); return; }
    if (k === 'b' || k === 'B' || k === '.') { P.black.classList.toggle('on'); return; }
    if (k === 'g' || k === 'G' || (k === 'Escape' && ovOn)) { P.toggleOverview(); return; }
    if (k === 'n' || k === 'N') { P.notes.classList.toggle('on'); return; }
    if (k === 's' || k === 'S') { document.body.classList.toggle('safe'); if (document.body.classList.contains('safe')) drift.pause(0); else drift.play(); return; }
    if (k === 'c' || k === 'C') { // cycle: all clicks → few clicks → one click per slide
      if (P.one) { P.one = false; P.few = false; } else if (P.few) { P.few = false; P.one = true; } else P.few = true;
      document.body.classList.toggle('few', P.few); P.flashHud(); P.hud.classList.add('on'); clearTimeout(P.hudTimer); P.hudTimer = setTimeout(() => P.hud.classList.remove('on'), 1500); return; }
    if (k === 'h' || k === 'H') { document.body.classList.toggle('rehearse'); return; }
    if (ovOn) {
      if (k === 'ArrowRight') P.ovSel = Math.min(scenes.length - 1, P.ovSel + 1);
      else if (k === 'ArrowLeft') P.ovSel = Math.max(0, P.ovSel - 1);
      else if (k === 'ArrowDown') P.ovSel = Math.min(scenes.length - 1, P.ovSel + 4);
      else if (k === 'ArrowUp') P.ovSel = Math.max(0, P.ovSel - 4);
      P.markOv(); e.preventDefault(); return;
    }
    if (k === 'r' || k === 'R') { P.replay(); return; }
    P.typed = '';
    if (scenes[P.cur].kind === 'lobby' && !['Shift', 'Escape', 'ArrowLeft', 'PageUp', 'Tab'].includes(k)) { e.preventDefault(); P.next(); return; }
    if (['ArrowRight', ' ', 'PageDown', 'ArrowDown'].includes(k)) { e.preventDefault(); P.next(); }
    else if (['ArrowLeft', 'PageUp', 'ArrowUp', 'Backspace'].includes(k)) { e.preventDefault(); P.prev(); }
  });
  stage.addEventListener('click', ev => { if (!P.overview.classList.contains('on') && (ev.target as HTMLElement).closest('#overview') == null) P.next(); });

  // hide the cursor after two seconds without movement
  let idle: any = 0;
  const wake = () => { document.body.classList.remove('idle'); clearTimeout(idle); idle = setTimeout(() => document.body.classList.add('idle'), 2000); };
  addEventListener('mousemove', wake); wake();
});
