// Exporta el flyer a PNG 1080x1350.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1400 } });
  await p.goto('file://' + path.join(__dirname, 'flyer.html'));
  await p.evaluate(() => document.fonts.ready);
  await p.locator('#flyer').screenshot({ path: path.join(__dirname, 'flyer-a-que-negocios-sirve.png') });
  await b.close();
})();
