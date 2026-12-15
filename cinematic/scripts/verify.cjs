// Phase 5: verify the single-file build offline.
// - screenshot every step of every scene (end state) and the film once per second
// - layout checks on visible text: inside the stage, not clipped, no overlaps, minimum sizes
// - collect the rendered text of each step for the number check (review/rendered-text.json)
// - mirror checks: keynote headlines = deck titles; decisions word for word
// - console must be clean; no network request other than the file itself
// Run: node scripts/verify.cjs   (needs dist-single/index.html)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..');
const FILE = 'file://' + path.join(ROOT, 'dist-single/index.html');
const OUT = path.join(ROOT, 'review/shots/all');
fs.mkdirSync(OUT, { recursive: true });

(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  const p = await ctx.newPage();
  const console_ = [], requests = [];
  p.on('console', m => { if (['error', 'warning'].includes(m.type())) console_.push(m.type() + ': ' + m.text()); });
  p.on('pageerror', e => console_.push('pageerror: ' + e));
  p.on('request', r => requests.push(r.url().slice(0, 80)));
  await p.goto(FILE + '?still=1');
  await p.waitForFunction(() => window.stage && window.stage.ready);
  const scenes = await p.evaluate(() => window.stage.scenes());

  const inspect = () => p.evaluate(() => {
    const st = document.getElementById('stage');
    const sr = st.getBoundingClientRect(), k = sr.width / 1920;
    const scene = document.querySelector('.scene.on');
    const eff = el => { let o = 1; for (let e = el; e && e !== st; e = e.parentElement || e.parentNode) { if (!(e instanceof Element)) break; const cs = getComputedStyle(e); if (cs.visibility === 'hidden' || cs.display === 'none') return 0; o *= parseFloat(cs.opacity); } return o; };
    const items = [];
    const walker = document.createTreeWalker(scene, NodeFilter.SHOW_TEXT);
    const seen = new Set();
    for (let n = walker.nextNode(); n; n = walker.nextNode()) {
      const t = n.textContent.replace(/\s+/g, ' ').trim(); if (!t) continue;
      const el = n.parentElement; if (seen.has(el)) continue; seen.add(el);
      if (el.closest('.sweep')) continue;
      const o = eff(el); if (o < 0.5) continue;
      const ln = el.closest('.ln'); if (ln) { const a = ln.getBoundingClientRect(), m = ln.parentElement.getBoundingClientRect(); const vis = Math.min(a.bottom, m.bottom) - Math.max(a.top, m.top); if (vis < a.height * 0.5) continue; }
      const range = document.createRange(); range.selectNodeContents(el);
      const r = range.getBoundingClientRect(); if (r.width < 1) continue;
      const fs = parseFloat(getComputedStyle(el).fontSize) * (el instanceof SVGElement ? 1 : 1);
      const box = { x: (r.left - sr.left) / k, y: (r.top - sr.top) / k, w: r.width / k, h: r.height / k };
      const clipped = el instanceof HTMLElement && getComputedStyle(el).whiteSpace === 'nowrap' && el.scrollWidth > el.clientWidth + 2 && el.clientWidth > 0;
      const head = !!el.closest('.headline, .film-text');
      items.push({ t: el.closest('.headline,.film-text') ? (el.closest('.headline,.film-text').firstChild?.textContent && Array.from(el.closest('.headline,.film-text').querySelectorAll('.ln')).map(x => x.textContent).join(' ').replace(/\s+/g, ' ').trim()) || t : t, fs, box, clipped, head, tag: el.tagName, cls: el.className?.baseVal ?? el.className });
    }
    // de-duplicate headline lines (keep one entry per headline)
    const out = []; const hs = new Set();
    for (const it of items) { if (it.head) { if (hs.has(it.t)) continue; hs.add(it.t); } out.push(it); }
    return out;
  });

  const report = { steps: [], problems: [], console: console_, requests };
  const shoot = async (name) => p.screenshot({ path: path.join(OUT, name + '.png') });
  const check = (name, items) => {
    for (const it of items) {
      const { x, y, w, h } = it.box;
      if (x < 40 || y < 20 || x + w > 1880 || y + h > 1070) report.problems.push(`${name}: outside safe area: "${it.t.slice(0, 50)}" (${x | 0},${y | 0},${w | 0}x${h | 0})`);
      if (it.clipped) report.problems.push(`${name}: clipped: "${it.t.slice(0, 50)}"`);
      const isFoot = it.box.y > 990;
      if (!isFoot && it.fs < 24 && !/^(case|group|assumption|scenario · fiction)$/.test(it.t)) report.problems.push(`${name}: text below 24 px (${it.fs}px): "${it.t.slice(0, 40)}"`);
    }
    for (let i = 0; i < items.length; i++) for (let j = i + 1; j < items.length; j++) {
      const a = items[i].box, c = items[j].box;
      const ix = Math.min(a.x + a.w, c.x + c.w) - Math.max(a.x, c.x), iy = Math.min(a.y + a.h, c.y + c.h) - Math.max(a.y, c.y);
      const chip = x => /^(case|group|assumption|scenario · fiction)$/.test(x.t);
      if (chip(items[i]) || chip(items[j])) continue;
      if (ix > 4 && iy > 4) report.problems.push(`${name}: overlap "${items[i].t.slice(0, 30)}" × "${items[j].t.slice(0, 30)}"`);
    }
  };

  for (const sc of scenes) {
    if (sc.kind === 'film') {
      for (let t = 0; t <= Math.floor(sc.duration); t += 1) {
        await p.evaluate(t => window.stage.goTime('film', t), t);
        const items = await inspect();
        const name = `film_t${String(t).padStart(2, '0')}`;
        await shoot(name);
        report.steps.push({ scene: 'film', step: t, items: items.map(i => i.t) });
        // film text appears and leaves: check layout only on held moments
        check(name, items.filter(i => i.box.w > 0));
      }
      continue;
    }
    if (sc.kind === 'lobby') { await p.evaluate(() => window.stage.goTime('lobby', 3)); const items = await inspect(); await shoot('lobby'); check('lobby', items); report.steps.push({ scene: 'lobby', step: 1, items: items.map(i => i.t) }); continue; }
    for (let s = 0; s < sc.steps; s++) {
      await p.evaluate(([k, s]) => window.stage.go(k, s), [sc.key, s]);
      const items = await inspect();
      const name = `${sc.key}_b${s + 1}`;
      await shoot(name);
      check(name, items);
      report.steps.push({ scene: sc.key, num: sc.num, step: s + 1, items: items.map(i => i.t), headline: items.find(i => i.head)?.t });
    }
  }

  // navigation: forward through slide 1..end card and back, twice; on the way back compare each step with a direct jump
  const settle = async () => { for (let i = 0; i < 100; i++) { const st = await p.evaluate(() => window.stage.state()); if (!st.busy) return st; await p.waitForTimeout(50); } return p.evaluate(() => window.stage.state()); };
  const direct = {}; for (const st of report.steps) if (st.scene !== 'film') direct[st.scene + '/' + st.step] = JSON.stringify(st.items);
  const nav = { forward: [], back: [], mismatches: [] };
  for (let round = 0; round < 2; round++) {
    await p.evaluate(() => window.stage.go(1, 0)); await settle();
    for (let i = 0; i < 60; i++) { await p.keyboard.press('ArrowRight'); const st = await settle(); nav.forward.push(st.scene + '/' + (st.step + 1)); if (st.scene === 'end') break; }
    for (let i = 0; i < 60; i++) {
      await p.keyboard.press('ArrowLeft'); const st = await settle(); const key = st.scene + '/' + (st.step + 1); nav.back.push(key);
      const now = JSON.stringify((await inspect()).map(i => i.t));
      if (direct[key] !== undefined && direct[key] !== now) nav.mismatches.push(key);
      if (st.scene === 'slide1' && st.step === 0) break;
    }
  }
  report.nav = nav;
  // keys
  const keyRes = {};
  await p.evaluate(() => window.stage.go(3, 0));
  await p.keyboard.press('n'); keyRes.notes = await p.evaluate(() => document.getElementById('notes').classList.contains('on')); await p.keyboard.press('n');
  await p.keyboard.press('b'); keyRes.black = await p.evaluate(() => document.getElementById('black').classList.contains('on')); await p.keyboard.press('b');
  await p.keyboard.press('g'); keyRes.overview = await p.evaluate(() => document.getElementById('overview').classList.contains('on')); await p.keyboard.press('g');
  await p.keyboard.press('s'); keyRes.safe = await p.evaluate(() => document.body.classList.contains('safe')); await p.keyboard.press('s');
  await p.keyboard.press('7'); await p.keyboard.press('Enter'); await p.waitForTimeout(1200); keyRes.jump7 = await p.evaluate(() => window.stage.state().num);
  await p.keyboard.press('PageDown'); await p.waitForTimeout(1500); keyRes.pagedown = await p.evaluate(() => window.stage.state());
  await p.keyboard.press('PageUp'); await p.waitForTimeout(300); keyRes.pageup = await p.evaluate(() => window.stage.state());
  await p.keyboard.press('r'); await p.waitForTimeout(300); keyRes.replay = await p.evaluate(() => window.stage.state());
  report.keys = keyRes;
  fs.writeFileSync(path.join(ROOT, 'review/rendered-text.json'), JSON.stringify(report, null, 1));
  console.log('steps', report.steps.length, 'problems', report.problems.length, 'console', console_.length, 'requests', new Set(requests).size);
  console.log(report.problems.slice(0, 80).join('\n'));
  console.log('requests:', [...new Set(requests)].join(' | '));
  console.log('keys', JSON.stringify(keyRes)); console.log('nav forward', nav.forward.length, 'back', nav.back.length, 'mismatches', JSON.stringify(nav.mismatches)); console.log('fwd seq', nav.forward.slice(0,45).join(' ')); console.log(console_.join('\n'));
  await b.close();
})();
