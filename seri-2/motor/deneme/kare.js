// Tek kare denetimi: node seri-2/motor/deneme/kare.js <a|b> <t> <çıktı.png>
const { chromium } = require('playwright'); const http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..');
const srv = http.createServer((q, res) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); return res.end(); } res.writeHead(200, { 'Content-Type': { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.woff2': 'font/woff2' }[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(res); });
srv.listen(0, '127.0.0.1', async () => {
  const [v, t, out] = process.argv.slice(2); const br = await chromium.launch(), pg = await br.newPage({ viewport: { width: 1920, height: 1080 } });
  const errs = []; pg.on('pageerror', e => errs.push(e.message)); pg.on('console', m => m.type() === 'error' && errs.push(m.text()));
  await pg.goto(`http://127.0.0.1:${srv.address().port}/deneme/index.html?v=${v}${process.env.Q||""}`); await pg.waitForFunction(() => window.READY, null, { timeout: 30000 }).catch(() => {});
  const b64 = await pg.evaluate(t => window.renderAt(+t, 1).toDataURL('image/jpeg', .9).split(',')[1], t).catch(e => (errs.push(String(e)), null));
  if (b64) fs.writeFileSync(out, Buffer.from(b64, 'base64')); if (errs.length) console.log(errs.join('\n')); await br.close(); srv.close();
});
