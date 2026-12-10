// Screenshot exact moments: node scripts/shoot.cjs <outdir> <spec...>
// spec: film@47.5 | slide3/2 (end of build 2) | slide3/2@0.6 | end/1 | b3/4 | lobby@4
// Uses the window.stage hook; runs against BASE (default http://localhost:4173/?still=1).
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [out, ...specs] = process.argv.slice(2);
  const base = process.env.BASE || 'http://localhost:4173/?still=1';
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: Number(process.env.DSF || 1) });
  const errs = [];
  p.on('console', m => { if (m.type() === 'error' || m.type() === 'warning') errs.push(m.text()); });
  p.on('pageerror', e => errs.push(String(e)));
  await p.goto(base); await p.waitForFunction(() => window.stage && window.stage.ready);
  for (const sp of specs) {
    const m = sp.match(/^([\w]+)(?:\/(\d+))?(?:@([\d.]+))?$/);
    const [_, sc, st, t] = m;
    await p.evaluate(([sc, st, t]) => {
      if (st === undefined) window.stage.goTime(sc, t === undefined ? 0 : Number(t));
      else window.stage.go(sc, Number(st) - 1, t === undefined ? undefined : Number(t));
    }, [sc, st, t]);
    await p.waitForTimeout(120);
    await p.screenshot({ path: path.join(out, sp.replace(/[\/@]/g, '_') + '.png') });
  }
  if (errs.length) console.log('console:', errs.join('\n'));
  await b.close();
})();
