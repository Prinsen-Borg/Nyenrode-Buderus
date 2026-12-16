// Print ebook/buderus-ebook.html to A4 PDF; reports overflow and spare room per page. Optional arg: folder for page previews.
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(), p = await b.newPage();
  await p.goto('file://' + path.join(__dirname, 'buderus-ebook.html')); await p.evaluate(() => document.fonts.ready);
  const r = await p.evaluate(() => [...document.querySelectorAll('.page .in')].map(s => { const last = s.lastElementChild.getBoundingClientRect().bottom, box = s.getBoundingClientRect(); return Math.round(last - box.bottom); }));
  await p.pdf({ path: path.join(__dirname, 'buderus-ebook.pdf'), format: 'A4', printBackground: true, preferCSSPageSize: true });
  if (process.argv[2]) { await p.setViewportSize({ width: 794, height: 1123 }); const pages = await p.$$('.page'); for (let i = 0; i < pages.length; i++) await pages[i].screenshot({ path: `${process.argv[2]}/p${String(i + 1).padStart(2, '0')}.png` }); }
  console.log('pages', r.length, 'px over (+) or spare (−) per page:', r.join(' ')); await b.close();
})();
