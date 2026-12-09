// Rendert design/Lunora_Broschuere_01_Friseur.html → PDF (A4, 4 Seiten, mit Hintergründen).
// Aufruf aus lunora/broschueren: node design/render.js
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const dir = __dirname;
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.join(dir, 'Lunora_Broschuere_01_Friseur.html'), { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  // Überlauf-Check: kein Inhalt darf unter die Fußzeile ragen
  const issues = await page.evaluate(() => {
    const out = [];
    document.querySelectorAll('.page').forEach((p, i) => {
      const foot = p.querySelector('.foot').getBoundingClientRect().top;
      p.querySelectorAll(':scope > *:not(.foot)').forEach(el => {
        const b = el.getBoundingClientRect().bottom;
        if (b > foot - 1) out.push(`Seite ${i + 1}: ${el.className} ragt ${(b - foot).toFixed(0)}px in die Fußzeile`);
      });
      const last = [...p.querySelectorAll(':scope > *:not(.foot)')].pop().getBoundingClientRect().bottom;
      out.push(`Seite ${i + 1}: Abstand zur Fußzeile ${((foot - last) / 3.78).toFixed(1)} mm`);
    });
    return out;
  });
  console.log(issues.join('\n'));
  await page.pdf({ path: path.join(dir, 'Lunora_Broschuere_01_Friseur.pdf'), preferCSSPageSize: true, printBackground: true, tagged: true });
  await browser.close();
  console.log('PDF fertig');
})().catch(e => { console.error(e); process.exit(1); });
