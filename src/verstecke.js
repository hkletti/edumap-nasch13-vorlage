// Liste der Kirsch-Arcade-Verstecke für die Lehrkraft-Map.
// Aufruf (nach build.py): node src/verstecke.js   → src/verstecke.json
// Öffnet jede Seite aus site/ in Playwright (ohne Server), liest das versteckte Emoji (span.kx) und ob es eine 🐬-Frage gibt.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..'), SITE = path.join(ROOT, 'site');
const cfg = JSON.parse(fs.readFileSync(path.join(__dirname, 'config.json'), 'utf8'));
const NAMES = { fall: 'Kirschfall', schlange: 'Kirschschlange', feld: 'Wurmfeld' };
(async () => {
  const b = await chromium.launch(), page = await b.newPage();
  const base = `https://${cfg.owner.toLowerCase()}.github.io/${cfg.repo}/`;
  await page.route('**/*', (r) => {
    const u = new URL(r.request().url());
    if (!u.href.startsWith(base)) return r.abort();
    let f = path.join(SITE, decodeURIComponent(u.pathname.replace(`/${cfg.repo}/`, '')) || 'index.html');
    if (fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, 'index.html');
    if (!fs.existsSync(f) && fs.existsSync(f + '.html')) f += '.html';
    if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' });
    const ext = path.extname(f), ct = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.png': 'image/png' }[ext] || 'application/octet-stream';
    r.fulfill({ status: 200, contentType: ct + (ct.startsWith('text') ? '; charset=utf-8' : ''), body: fs.readFileSync(f) });
  });
  const out = [];
  const files = fs.readdirSync(SITE).filter((f) => f.startsWith(cfg.pfx) && f.endsWith('.html') && !f.endsWith('-lc.html')).sort();
  for (const f of ['index.html', ...files]) {
    await page.goto(base + f.replace(/\.html$/, '').replace(/^index$/, ''), { waitUntil: 'load' });
    await page.waitForTimeout(300);
    const v = await page.evaluate(() => {
      const s = document.querySelector('span.kx'); if (!s) return null;
      const card = s.closest('.card, .flow, footer');
      const h = card && card.querySelector('h2, .kicker, .flow-h');
      return { e: s.textContent, where: h ? h.textContent.replace(/\s+/g, ' ').replace('🔊 Vorlesen', '').trim() : '', g: s.getAttribute('data-spiel'),
               bonus: !!document.querySelector('details.kq'), code: (document.querySelector('.meta .tag, .code') || {}).textContent || '' };
    });
    if (v) out.push({ s: f, code: f === 'index.html' ? 'Übersicht' : f.replace('.html', ''), e: v.e, where: v.where, g: NAMES[v.g] || v.g, bonus: v.bonus });
  }
  fs.writeFileSync(path.join(__dirname, 'verstecke.json'), JSON.stringify(out, null, 1));
  console.log(out.length, 'Verstecke');
  await b.close();
})();
