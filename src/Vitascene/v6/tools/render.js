// Rendert SVG-Dateien zu PNG (gleicher Name, Endung .png). Aufruf: node render.js a.svg b.svg ...
const { chromium } = require('playwright');
const fs = require('fs');

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1700, height: 1000 }, deviceScaleFactor: 1.5 });
  for (const file of process.argv.slice(2)) {
    const svg = fs.readFileSync(file, 'utf8');
    await page.setContent(`<html><body style="margin:0">${svg}</body></html>`);
    await page.locator('svg').screenshot({ path: file.replace(/\.svg$/, '.png') });
  }
  await browser.close();
})();
