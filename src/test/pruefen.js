const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const ROOT = process.argv[2], SITE = path.join(ROOT, 'site');
const cfg = JSON.parse(fs.readFileSync(path.join(ROOT, 'src/config.json'), 'utf8'));
const base = `https://${cfg.owner.toLowerCase()}.github.io/`;
async function route(page) {
  await page.route('**/*', (r) => {
    const u = new URL(r.request().url());
    if (cfg.liga_api && u.href.split('?')[0] === cfg.liga_api) return r.fulfill({ status: 200, contentType: 'application/json', headers: { 'Access-Control-Allow-Origin': '*' }, body: '{"gesamt":[],"fall":[],"schlange":[],"feld":[]}' });
    if (!u.href.startsWith(base)) return r.fulfill({ status: 404, body: '' });
    const p = decodeURIComponent(u.pathname).replace(`/${cfg.repo}/`, '');
    let f = path.join(SITE, p || 'index.html');
    if (!fs.existsSync(f) && fs.existsSync(f + '.html')) f += '.html';
    if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) return r.fulfill({ status: 404, body: '' });
    const ct = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.png': 'image/png' }[path.extname(f)] || 'application/octet-stream';
    r.fulfill({ status: 200, contentType: ct, body: fs.readFileSync(f) });
  });
}
(async () => {
  const b = await chromium.launch(); let bad = 0;
  const files = fs.readdirSync(SITE).filter((f) => f.endsWith('.html'));
  for (const w of [360, 1024]) {
    const ctx = await b.newContext({ viewport: { width: w, height: 800 } }); const page = await ctx.newPage(); await route(page);
    const errs = []; page.on('pageerror', (e) => errs.push(e.message)); page.on('console', (m) => m.type() === 'error' && errs.push(m.text()));
    for (const f of files) {
      errs.length = 0;
      await page.goto(base + cfg.repo + '/' + f); await page.waitForTimeout(400);
      const ov = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
      if (errs.length || ov > 1) { bad++; console.log('FEHLER', w, f, ov, errs.slice(0, 2)); }
    }
    await ctx.close();
  }
  const ctx = await b.newContext({ viewport: { width: 400, height: 900 } }); const page = await ctx.newPage(); await route(page);
  page.on('pageerror', (e) => console.log('JS', e.message));
  for (const tf of fs.readdirSync(path.join(ROOT, 'src/content')).filter((x) => x.endsWith('-test.json'))) {
    const T = JSON.parse(fs.readFileSync(path.join(ROOT, 'src/content', tf)));
    const right = Object.fromEntries(T.questions.map((q) => [q.q, q.options[q.correct]]));
    await page.goto(base + cfg.repo + '/' + tf.replace('-test.json', '-lc'));
    await page.fill('#name', 'Test Person'); await page.fill('#klasse', 'KLASSE').catch(() => {});
    await page.check('#rules'); await page.click('#start-btn'); await page.waitForTimeout(300);
    const cards = await page.$$('#questions .card');
    for (const c of cards) {
      const q = await c.$eval('p b', (e) => e.textContent);
      for (const l of await c.$$('label.opt')) if ((await l.$eval('span', (e) => e.textContent)) === right[q]) await l.click();
    }
    await page.click('#submit-btn'); await page.click('#submit-yes'); await page.waitForTimeout(400);
    const res = await page.$eval('#result', (e) => e.innerText);
    const code = await page.$eval('#code', (e) => e.textContent);
    console.log(tf, res.split('\n').slice(0, 3).join(' | '), 'Code:', code);
    const nb = await ctx.newPage(); await route(nb); nb.on('pageerror', (e) => console.log('NB-JS', e.message));
    await nb.goto(base + cfg.repo + '/notenbuch.html'); await nb.waitForTimeout(800);
    await nb.fill('#inp', 'Test Person ' + code);
    const btn = await nb.$('button:has-text("Einlesen")'); if (btn) await btn.click(); await nb.waitForTimeout(600);
    const txt = await nb.evaluate(() => document.body.innerText);
    console.log('Notenbuch:', (txt.match(/Test Person[^\n]*/g) || []).slice(0, 3), (txt.match(/100 ?%/) || [''])[0]);
    await nb.screenshot({ path: '/tmp/vltest/notenbuch.png', fullPage: true });
  }
  console.log('Seiten mit Problemen:', bad, 'von', files.length * 2);
  await b.close();
})();
