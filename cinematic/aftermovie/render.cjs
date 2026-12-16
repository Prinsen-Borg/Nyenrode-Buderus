// After-movie: node aftermovie/render.cjs  -> fallback/aftermovie-group3.mp4 (1080x1920, 30 fps, H.264 + AAC, WhatsApp-ready)
const { chromium } = require('playwright'); const { execFileSync, spawn } = require('child_process');
const fs = require('fs'), path = require('path'), os = require('os');
const DIR = __dirname, ROOT = path.join(DIR, '..'), FPS = 30;
(async () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'after-')); const shots = path.join(tmp, 'shots'); fs.mkdirSync(shots);
  const b = await chromium.launch();
  const d = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await d.goto('file://' + path.join(ROOT, 'dist-single/index.html') + '?still=1'); await d.waitForFunction(() => window.stage && window.stage.ready);
  for (const [k, st] of [['slide1', -1], ['slide4', -1], ['slide6', 0], ['slide7', -1], ['slide8', -1], ['slide9', 3], ['slide10', -1]]) {
    await d.evaluate(([k, st]) => { const sc = window.stage.scenes().find(s => s.key === k); window.stage.go(k, st < 0 ? sc.steps - 1 : st); }, [k, st]);
    await d.waitForTimeout(120); await d.screenshot({ path: path.join(shots, k + '.jpg'), type: 'jpeg', quality: 90 });
  }
  await d.close();
  const commits = execFileSync('git', ['rev-list', '--count', 'HEAD'], { cwd: ROOT }).toString().trim();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.join(DIR, 'aftermovie.html') + '?shots=' + encodeURIComponent('file://' + shots) + '&commits=' + commits);
  await p.waitForFunction(() => window.ready);
  const dur = await p.evaluate(() => window.DUR), n = Math.round(dur * FPS);
  if (process.argv[2] === 'stills') { for (const t of process.argv.slice(3)) { await p.evaluate(t => window.seek(t), Number(t)); await p.screenshot({ path: path.join(process.env.OUT || tmp, `still_${t}.png`) }); } await b.close(); return; }
  execFileSync('python3', [path.join(DIR, 'music.py'), path.join(tmp, 'music.wav'), String(dur)]);
  const out = path.join(ROOT, 'fallback/aftermovie-group3.mp4');
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-', '-i', path.join(tmp, 'music.wav'),
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '23', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-level', '4.0', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', '-shortest', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let i = 0; i < n; i++) { await p.evaluate(t => window.seek(t), i / FPS); const buf = await p.screenshot({ type: 'jpeg', quality: 95 }); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r)); }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close();
  console.log('frames', n, '->', out, (fs.statSync(out).size / 1e6).toFixed(1) + ' MB');
})();
