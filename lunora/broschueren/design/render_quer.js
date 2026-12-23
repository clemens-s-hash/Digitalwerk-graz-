// Rendert design/<Name>.html → PDF im Querformat (Seitengröße aus @page, mit Hintergründen)
// und prüft, dass kein Textblock in die Folio-Zeile ragt. Aufruf: node design/render_quer.js <Name>
const { chromium } = require('playwright');
const path = require('path');
const name = process.argv[2] || 'Lunora_Broschuere_01_Friseur_v5.0';
(async () => {
  const dir = __dirname;
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.join(dir, name + '.html'), { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  const out = await page.evaluate(() => {
    const mm = 96 / 25.4, res = [];
    document.querySelectorAll('.page').forEach((p, i) => {
      const trim = p.querySelector('.trim').getBoundingClientRect();
      const grenze = trim.top + 194 * mm;                         // Folio beginnt bei ca. 197 mm
      let tief = 0;
      p.querySelectorAll('.inhalt *').forEach(el => {
        if (el.closest('svg')) return;                              // Muster in der Karte ist beschnitten
        const r = el.getBoundingClientRect();
        if (r.height && r.bottom > tief) tief = r.bottom;
        if (r.right > trim.right - 12 * mm + 0.5) res.push(`Seite ${i + 1}: ${el.className || el.tagName} ragt rechts in den Rand`);
      });
      if (tief) res.push(`Seite ${i + 1}: Text endet bei ${((tief - trim.top) / mm).toFixed(1)} mm` + (tief > grenze ? '  ← ZU TIEF' : ''));
    });
    return res;
  });
  console.log(out.join('\n'));
  await page.pdf({ path: path.join(dir, name + '.pdf'), preferCSSPageSize: true, printBackground: true, tagged: true });
  await browser.close();
  console.log('PDF fertig: ' + name + '.pdf');
})().catch(e => { console.error(e); process.exit(1); });
