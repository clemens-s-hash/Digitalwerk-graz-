// Rendert html/*.html zu Lunora_Broschuere_*.pdf und meldet Seiten, deren Inhalt überläuft.
// Aufruf aus lunora/broschueren: node src/render.js
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
(async () => {
  const root = path.resolve(__dirname, '..');
  const dir = path.join(root, 'html');
  const browser = await chromium.launch();
  const page = await browser.newPage();
  let bad = 0;
  for (const f of fs.readdirSync(dir).filter(x => x.endsWith('.html')).sort()) {
    await page.goto('file://' + path.join(dir, f), { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready);
    const over = await page.evaluate(() => [...document.querySelectorAll('.inner')].map((el, i) =>
      ({ seite: i + 1, ueber_px: el.scrollHeight - el.clientHeight, frei_px: el.clientHeight - [...el.children].reduce((m, c) => Math.max(m, c.offsetTop + c.offsetHeight), 0) })));
    const out = path.join(root, 'Lunora_Broschuere_' + f.replace('.html', '.pdf'));
    await page.pdf({ path: out, preferCSSPageSize: true, printBackground: true, tagged: true });
    const o = over.filter(x => x.ueber_px > 0);
    if (o.length) bad++;
    console.log(f, o.length ? 'ÜBERLAUF ' + JSON.stringify(o) : 'ok', 'frei:', over.map(x => x.frei_px).join('/'));
  }
  await browser.close();
  process.exit(bad ? 2 : 0);
})().catch(e => { console.error(e); process.exit(1); });
