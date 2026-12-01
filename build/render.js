// node build/render.js [--shots]  → output/MBZ_Homeschool_Workbook.pdf (+ overflow report, optional PNG previews)
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const root = path.resolve(__dirname, '..');
  const name = process.argv.find(a => a.endsWith('.html')) || 'MBZ_Homeschool_Workbook.html';
  const html = 'file://' + path.join(root, 'output', name);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 900, height: 1200 } });
  await page.goto(html, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  // overflow check: any element extending below the page's footer zone
  const issues = await page.evaluate(() => {
    const out = [];
    document.querySelectorAll('.page').forEach((pg, i) => {
      const pr = pg.getBoundingClientRect();
      const ft = pg.querySelector('.ft');
      const limit = (ft ? ft.getBoundingClientRect().top : pr.bottom) - 1;
      let worst = 0;
      pg.querySelectorAll('.card, table, .ph, .speech, .g2, .g3, .g4, .rw, .wsi, .wsh, .tile').forEach(el => {
        const r = el.getBoundingClientRect();
        if (r.bottom - limit > worst) worst = r.bottom - limit;
      });
      // inner overflow of cards
      pg.querySelectorAll('.card, .wsb').forEach(el => {
        if (el.scrollHeight - el.clientHeight > 2) worst = Math.max(worst, el.scrollHeight - el.clientHeight);
      });
      if (worst > 1) out.push(`page ${i + 1}: overflow ${worst.toFixed(0)}px — ${pg.querySelector('h2')?.textContent || 'cover'}`);
    });
    return out;
  });
  console.log(issues.length ? issues.join('\n') : 'No overflow detected');
  if (process.argv.includes('--shots')) {
    const pages = await page.$$('.page');
    for (let i = 0; i < pages.length; i++) await pages[i].screenshot({ path: path.join(process.env.SHOTS || '/tmp', `p${String(i + 1).padStart(2, '0')}.png`) });
  }
  await page.pdf({ path: path.join(root, 'output', name.replace('.html', '.pdf')), format: 'A4', printBackground: true, preferCSSPageSize: true });
  await browser.close();
  console.log('PDF written');
})();
