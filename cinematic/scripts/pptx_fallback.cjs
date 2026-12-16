// PowerPoint fallback: node scripts/pptx_fallback.cjs  -> fallback/keynote.pptx
// Small version (under 5 MB, JPEG images, film not embedded): node scripts/pptx_fallback.cjs small  -> fallback/keynote-small.pptx
// The film (video), every slide view of the PDF fallback, the end card and the backups B1-B7, as full-screen images with speaker notes.
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs'), path = require('path'), os = require('os');
const ROOT = path.join(__dirname, '..');
const SMALL = process.argv[2] === 'small', EXT = SMALL ? 'jpg' : 'png', SHOT = SMALL ? { type: 'jpeg', quality: 88 } : {};
(async () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'pptx-'));
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: SMALL ? 1 : 2 });
  await p.goto('file://' + path.join(ROOT, 'dist-single/index.html') + '?still=1');
  await p.waitForFunction(() => window.stage && window.stage.ready);
  const keys = ['slide1', 'slide2', 'slide3', 'slide4', 'slide5', ['slide6', 0], ['slide6', 3], 'slide6', ['slide7', 1], 'slide7', ['slide8', 2], 'slide8', ['slide9', 3], ['slide9', 4], 'slide9', 'slide10', 'end', 'b1', 'b2', 'b3', 'b4', 'b5', 'b6', 'b7'];
  const list = [];
  for (const kk of keys) {
    const [k, st] = Array.isArray(kk) ? kk : [kk, -1];
    await p.evaluate(([k, st]) => { const sc = window.stage.scenes().find(s => s.key === k); window.stage.go(k, st < 0 ? sc.steps - 1 : st); }, [k, st]);
    await p.waitForTimeout(120);
    const notes = await p.evaluate(() => document.querySelector('#notes div:last-child')?.textContent || '');
    const f = path.join(dir, `${list.length}.${EXT}`); await p.screenshot({ path: f, ...SHOT });
    list.push({ key: k, img: f, notes });
  }
  // poster for the film: the title shot
  await p.evaluate(() => window.stage.goTime('film', 5.5)); await p.waitForTimeout(120);
  const poster = path.join(dir, 'poster.' + EXT); await p.screenshot({ path: poster, ...SHOT });
  await b.close();
  fs.writeFileSync(path.join(dir, 'list.json'), JSON.stringify({ list, poster, film: SMALL ? null : path.join(ROOT, 'fallback/film-1080p.mp4'), out: path.join(ROOT, SMALL ? 'fallback/keynote-small.pptx' : 'fallback/keynote.pptx') }));
  console.log(execFileSync('python3', [path.join(__dirname, 'pptx_fallback.py'), path.join(dir, 'list.json')]).toString());
})();
