// Print presenter/presenter-cheatsheet.html to A4 PDF and PNG previews; reports the page count.
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const dir = path.resolve(__dirname, '../presenter'), b = await chromium.launch(), p = await b.newPage();
  await p.goto('file://' + dir + '/presenter-cheatsheet.html'); await p.evaluate(() => document.fonts.ready);
  const over = await p.evaluate(() => [...document.querySelectorAll('.page')].map(s => s.scrollHeight - s.clientHeight));
  await p.pdf({ path: dir + '/presenter-cheatsheet.pdf', format: 'A4', printBackground: true, preferCSSPageSize: true });
  await p.setViewportSize({ width: 794, height: 1123 });
  const pages = await p.$$('.page'); for (let i = 0; i < pages.length; i++) await pages[i].screenshot({ path: `${process.argv[2] || dir}/page${i + 1}.png` });
  console.log('pages', pages.length, 'overflow px per page', over); await b.close();
})();
