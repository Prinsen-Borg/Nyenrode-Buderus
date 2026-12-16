// Pictures for the ebook: node ebook/shots.cjs <outdir>
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const out = process.argv[2], b = await chromium.launch();
  const d = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await d.goto('file://' + path.join(__dirname, '../dist-single/index.html') + '?still=1'); await d.waitForFunction(() => window.stage && window.stage.ready);
  for (const [n, k, st] of [['s1', 'slide1', -1], ['s3', 'slide3', -1], ['s4', 'slide4', -1], ['s5', 'slide5', -1], ['s6', 'slide6', 0], ['s7a', 'slide7', 1], ['s7', 'slide7', -1], ['s8', 'slide8', -1], ['s9', 'slide9', 3], ['s9g', 'slide9', 4], ['end', 'end', -1], ['b3', 'b3', -1]]) {
    await d.evaluate(([k, st]) => { const sc = window.stage.scenes().find(s => s.key === k); window.stage.go(k, st < 0 ? sc.steps - 1 : st); }, [k, st]);
    await d.waitForTimeout(120); await d.screenshot({ path: path.join(out, n + '.jpg'), type: 'jpeg', quality: 86 });
  }
  await d.evaluate(() => window.stage.goTime('film', 5.5)); await d.waitForTimeout(120); await d.screenshot({ path: path.join(out, 'film.jpg'), type: 'jpeg', quality: 86 });
  await b.close();
})();
