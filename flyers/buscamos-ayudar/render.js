// Exporta las 3 versiones del flyer a PNG: 1080x1350, 1080x1080 y 1080x1920.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 2000 } });
  for (const [html, png] of [['flyer', 'flyer-buscamos-ayudar'], ['flyer-cuadrado', 'flyer-buscamos-ayudar-cuadrado'], ['flyer-historia', 'flyer-buscamos-ayudar-historia']]) {
    await p.goto('file://' + path.join(__dirname, html + '.html'));
    await p.evaluate(() => document.fonts.ready);
    await p.locator('#flyer').screenshot({ path: path.join(__dirname, png + '.png') });
  }
  await b.close();
})();
