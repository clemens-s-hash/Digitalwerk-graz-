// Rendert html/*.html zu PDFs (Text-Skripte mit Seitenzahl in der Fußzeile).
// Aufruf aus lunora/broschueren: node src/render.js
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
(async () => {
  const root = path.resolve(__dirname, '..');
  const dir = path.join(root, 'html');
  const browser = await chromium.launch();
  const page = await browser.newPage();
  for (const f of fs.readdirSync(dir).filter(x => x.endsWith('.html')).sort()) {
    await page.goto('file://' + path.join(dir, f), { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready);
    const title = (await page.title()).replace(/[<>&]/g, '');
    const name = f.startsWith('00_') ? 'Lunora_Leitfaden_Psychologie.pdf' : 'Lunora_Skript_' + f.replace('.html', '.pdf');
    await page.pdf({
      path: path.join(root, name), preferCSSPageSize: true, printBackground: true, tagged: true,
      displayHeaderFooter: true, headerTemplate: '<div></div>',
      footerTemplate: `<div style="font:7px Inter,sans-serif;color:#9a9187;width:100%;padding:0 16mm;display:flex;justify-content:space-between">` +
        `<span>${title} · Entwurf v2</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>`,
    });
    console.log(name);
  }
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
