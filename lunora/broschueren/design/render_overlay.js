// Rendert eine HTML-Datei ohne Hintergrund als PDF (Seitengröße aus @page), z. B. als Überlagerung
// für eine vorhandene Druck-PDF. Aufruf: node design/render_overlay.js <ein.html> <aus.pdf>
const { chromium } = require('playwright');
(async () => {
  const [ein, aus] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + ein, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({ path: aus, preferCSSPageSize: true, printBackground: true });
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
