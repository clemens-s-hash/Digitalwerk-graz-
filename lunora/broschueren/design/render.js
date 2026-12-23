// Rendert design/<Name>.html → PDF (A4, mit Hintergründen) und prüft, dass nichts in die Fußzeile ragt.
// Aufruf aus lunora/broschueren: node design/render.js [Name]   (Standard: aktuelle Version v3)
const { chromium } = require('playwright');
const path = require('path');
const name = process.argv[2] || 'Lunora_Broschuere_01_Friseur_v3';
(async () => {
  const dir = __dirname;
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.join(dir, name + '.html'), { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  const issues = await page.evaluate(() => {
    const out = [];
    document.querySelectorAll('.page').forEach((p, i) => {
      const pr = p.getBoundingClientRect();
      const f = p.querySelector('.foot');
      const limit = f ? f.getBoundingClientRect().top : pr.bottom - 10 * 3.78;   // Titelseite: 10 mm Rand
      const kids = [...p.querySelectorAll(':scope > *:not(.foot)')];
      kids.forEach(el => {
        const b = el.getBoundingClientRect().bottom;
        if (b > limit - 1) out.push(`Seite ${i + 1}: ${el.className} ragt ${((b - limit) / 3.78).toFixed(1)} mm zu weit`);
      });
      const last = Math.max(...kids.map(el => el.getBoundingClientRect().bottom));
      out.push(`Seite ${i + 1}: Abstand nach unten ${((limit - last) / 3.78).toFixed(1)} mm`);
    });
    return out;
  });
  console.log(issues.join('\n'));
  await page.pdf({ path: path.join(dir, name + '.pdf'), preferCSSPageSize: true, printBackground: true, tagged: true });
  await browser.close();
  console.log('PDF fertig: ' + name + '.pdf');
})().catch(e => { console.error(e); process.exit(1); });
