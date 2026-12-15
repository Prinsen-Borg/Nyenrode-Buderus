// Fallbacks: a 1080p video of the film (frame by frame, deterministic) and a PDF with one page per keynote slide (end state).
// Run: node scripts/render_fallbacks.cjs [fps]   -> fallback/film-1080p.mp4, fallback/keynote.pdf
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..');
const FILE = 'file://' + path.join(ROOT, 'dist-single/index.html');
const FR = path.join(ROOT, 'review/frames');
const OUT = path.join(ROOT, 'fallback');
const fps = Number(process.argv[2] || 25);
fs.rmSync(FR, { recursive: true, force: true }); fs.mkdirSync(FR, { recursive: true }); fs.mkdirSync(OUT, { recursive: true });
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto(FILE + '?still=1'); await p.waitForFunction(() => window.stage && window.stage.ready);
  const dur = await p.evaluate(() => window.stage.scenes().find(s => s.key === 'film').duration);
  const n = Math.round(dur * fps);
  for (let i = 0; i <= n; i++) {
    await p.evaluate(t => window.stage.goTime('film', t), i / fps);
    await p.screenshot({ path: path.join(FR, `f${String(i).padStart(5, '0')}.jpg`), type: 'jpeg', quality: 92 });
  }
  execFileSync('ffmpeg', ['-loglevel', 'error', '-y', '-framerate', String(fps), '-i', path.join(FR, 'f%05d.jpg'), '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'slow', '-movflags', '+faststart', path.join(OUT, 'film-1080p.mp4')]);
  // PDF: each keynote slide in its end state, plus the end card; slides whose builds replace content also get the earlier view (6: legend and risk 1, 7: as-is, 8: champions, 9: roadmap and governance)
  const pdf = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await pdf.goto(FILE + '?still=1'); await pdf.waitForFunction(() => window.stage && window.stage.ready);
  const keys = ['slide1', 'slide2', 'slide3', 'slide4', 'slide5', ['slide6', 0], ['slide6', 3], 'slide6', ['slide7', 1], 'slide7', ['slide8', 2], 'slide8', ['slide9', 3], ['slide9', 4], 'slide9', 'slide10', 'end'];
  const imgs = [];
  for (const kk of keys) {
    const [k, st] = Array.isArray(kk) ? kk : [kk, -1];
    await pdf.evaluate(([k, st]) => { const sc = window.stage.scenes().find(s => s.key === k); window.stage.go(k, st < 0 ? sc.steps - 1 : st); }, [k, st]);
    await pdf.waitForTimeout(100);
    const f = path.join(FR, `pdf_${k}_${st}.png`); await pdf.screenshot({ path: f }); imgs.push(f);
  }
  fs.writeFileSync(path.join(FR, 'pdf_list.json'), JSON.stringify(imgs));
  execFileSync('python3', ['-c', `import json,sys
from PIL import Image
fs=json.load(open(sys.argv[1])); im=[Image.open(f).convert('RGB') for f in fs]
im[0].save(sys.argv[2], save_all=True, append_images=im[1:], resolution=144)`, path.join(FR, 'pdf_list.json'), path.join(OUT, 'keynote.pdf')]);
  console.log('frames', n + 1, 'video and pdf written');
  await b.close();
})();
