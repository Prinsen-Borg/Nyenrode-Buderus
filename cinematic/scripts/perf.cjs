// Performance: play the film's busiest stretch with 4x CPU throttling and count frames.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto(process.env.BASE || 'http://localhost:4173/'); await p.waitForFunction(() => window.stage && window.stage.ready);
  const cdp = await p.context().newCDPSession(p);
  const res = {};
  for (const rate of [1, 4]) {
    await cdp.send('Emulation.setCPUThrottlingRate', { rate });
    for (const [name, t0] of [['tranches+curve', 37], ['ten traces', 11], ['lobby', -1]]) {
      await p.evaluate(t0 => { if (t0 < 0) { window.stage.goTime('lobby', 0); } else { window.stage.goTime('film', t0); window.stage.play(); } }, t0);
      const r = await p.evaluate(() => new Promise(done => { const ts = []; const s = performance.now(); const f = t => { ts.push(t); if (t - s < 6000) requestAnimationFrame(f); else { const d = ts.slice(1).map((x, i) => x - ts[i]); done({ fps: +(d.length / ((ts.at(-1) - ts[0]) / 1000)).toFixed(1), worst: +Math.max(...d).toFixed(1), over50: d.filter(x => x > 50).length }); } }; requestAnimationFrame(f); }));
      res[`${name} @${rate}x`] = r;
    }
  }
  console.log(JSON.stringify(res, null, 1)); await b.close();
})();
