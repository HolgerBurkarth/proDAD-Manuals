// Rendert eine HTML-Datei mit Chromium (Playwright) als A4-PDF mit Kopf- und Fusszeile.
// Aufruf: node render.js <in.html> <out.pdf> <titel> <datum>
const { chromium } = require('playwright');
(async () => {
  const [inp, out, title, date] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + inp, { waitUntil: 'networkidle' });
  await p.evaluate(() => {
    for (const i of document.images) {
      const f = i.src.toLowerCase().includes('prodad') ? 2 : 1.5;
      i.style.width = (i.naturalWidth / f) + 'px';
    }
  });
  const esc = s => s.replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]));
  await p.pdf({
    path: out, format: 'A4', printBackground: true, displayHeaderFooter: true,
    margin: { top: '1.5cm', bottom: '1.5cm', left: '1cm', right: '1cm' },
    headerTemplate: `<div style="font-size:9px;width:100%;margin:0 1cm;display:flex;justify-content:space-between"><span>${esc(title)}</span><span>${esc(date)}</span></div>`,
    footerTemplate: '<div style="font-size:9px;width:100%;text-align:center"><span class="pageNumber"></span> / <span class="totalPages"></span></div>',
  });
  await b.close();
})();
