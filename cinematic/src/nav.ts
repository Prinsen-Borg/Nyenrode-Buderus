// Navigation pane: jump to any section, film chapter, slide or backup. Lives outside the scaled stage.
import { h, K, T } from './lib';
import type { Player } from './engine';

const mmss = (t: number) => Math.floor(t / 60) + ':' + String(Math.floor(t % 60)).padStart(2, '0');

export function buildNav(P: Player) {
  const pane = h('nav', { id: 'nav', 'aria-label': 'Sections' });
  const btn = h('button', { id: 'nav-btn', type: 'button', title: 'Sections (M)', 'aria-controls': 'nav', 'aria-expanded': 'false' },
    h('span', { class: 'bars' }), h('span', { text: 'Sections' }));
  const items: { el: HTMLElement; key: string }[] = [];
  const list = h('div', { class: 'list' });

  const group = (title: string) => list.append(h('div', { class: 'grp', text: title }));
  const item = (key: string, n: string, label: string, act: () => void, sub = false) => {
    const b = h('button', { type: 'button', class: 'it' + (sub ? ' sub' : '') }, h('span', { class: 'n', text: n }), h('span', { class: 't', text: label }));
    b.addEventListener('click', () => { act(); close(); });
    list.append(b); if (!sub) items.push({ el: b, key }); return b;
  };
  const idx = (k: string) => P.scenes.findIndex(d => d.key === k);

  group('Opening');
  item('lobby', '', 'Lobby', () => P.open(idx('lobby')));
  item('film', '0', 'Film · ' + K.film.seconds + ' s, plays by itself', () => P.open(idx('film')));
  for (const sh of K.film.shots as any[]) item('film', mmss(sh.start), T(sh.text), () => { P.filmAt(sh.start); }, true);

  let sec = '';
  (K.keynote.slides as any[]).forEach((sl, i) => {
    if (sl.section !== sec) { sec = sl.section; group(sec); }
    item('slide' + (i + 1), String(i + 1), T(sl.headline), () => P.open(idx('slide' + (i + 1))));
    if (i === 5) item('b6', '', 'Risk matrix (backup B6)', () => P.open(idx('b6')), true);
  });
  group('Close');
  item('end', '11', 'End card · five decisions', () => P.open(idx('end')));
  group('Backups');
  P.scenes.filter(d => d.kind === 'backup').map(d => d.title.replace(/^Backup B\d+ · /, '')).forEach((t, i) => item('b' + (i + 1), 'B' + (i + 1), t, () => P.open(idx('b' + (i + 1)))));

  const prev = h('button', { type: 'button', class: 'pn', text: '← Back' }); prev.addEventListener('click', () => P.prev());
  const next = h('button', { type: 'button', class: 'pn', text: 'Next →' }); next.addEventListener('click', () => P.next());
  const shut = h('button', { type: 'button', class: 'x', title: 'Close (M or Esc)', text: '×' }); shut.addEventListener('click', () => close());
  pane.append(h('div', { class: 'hd' }, h('span', { text: 'Sections' }), shut), list, h('div', { class: 'ft' }, prev, next), h('div', { class: 'hint', text: 'M opens and closes · G shows all scenes as a grid' }));
  document.body.append(btn, pane);

  const mark = () => {
    const key = P.scenes[P.cur]?.key;
    for (const it of items) it.el.classList.toggle('cur', it.key === key);
  };
  P.onShow = mark;
  function open() { pane.classList.add('on'); btn.setAttribute('aria-expanded', 'true'); mark(); pane.querySelector<HTMLElement>('.it.cur')?.scrollIntoView({ block: 'center' }); }
  function close() { pane.classList.remove('on'); btn.setAttribute('aria-expanded', 'false'); }
  const toggle = () => (pane.classList.contains('on') ? close() : open());
  btn.addEventListener('click', toggle);
  mark();
  return { toggle, close, isOpen: () => pane.classList.contains('on') };
}
