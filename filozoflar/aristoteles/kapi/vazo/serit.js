// araclar/hareket/serit.js uyarlaması (Aristoteles kapısı): figürü izleyen büyütülmüş kare şeridi; yerel http sunucusuyla (file:// yok).
//   node serit.js <cikti.png> <t0> <t1> [kare=8] [--kutu 520x640] [--odak x,y]
// Odak: --odak > window.SERIT_ODAK(t) (O planında Aristoteles) > kare ortası. Bakılacaklar: basan ayak yerinde mi, öndeki bacak üstte mi, sıçrama var mı.
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '../..');
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.woff2': 'font/woff2' };
function serve() { return new Promise(r => { const s = http.createServer((q, res) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); return res.end(); } res.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(res); }).listen(0, '127.0.0.1', () => r(s)); }); }
const a = process.argv.slice(2), arg = (ad, v) => { const i = a.indexOf('--' + ad); if (i < 0) return v; const x = a[i + 1]; a.splice(i, 2); return x; };
const kutu = arg('kutu', '520x640').split('x').map(Number), odak = arg('odak', null);
const [cikti, t0s, t1s, ns] = a; const t0 = +t0s, t1 = +t1s, n = Math.max(2, +(ns || 8));
(async () => {
  const srv = await serve(), port = srv.address().port, b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  p.on('pageerror', e => console.log('[hata]', e.message));
  await p.goto(`http://127.0.0.1:${port}/kapi/vazo/index.html?render=1`); await p.waitForFunction(() => window.READY, null, { timeout: 60000 });
  const png = await p.evaluate(({ t0, t1, n, kutu, odak }) => {
    const c = document.getElementById('c'), [w, h] = kutu, out = document.createElement('canvas'); out.width = w * n + 4 * (n - 1); out.height = h + 34;
    const o = out.getContext('2d'); o.fillStyle = '#888'; o.fillRect(0, 0, out.width, out.height);
    const sabit = odak ? odak.split(',').map(Number) : null;
    for (let i = 0; i < n; i++) { const t = t0 + (t1 - t0) * i / (n - 1); window.renderAt(t, 1);
      const [cx, cy] = sabit || (window.SERIT_ODAK ? window.SERIT_ODAK(t) : [960, 540]); const x = i * (w + 4);
      o.drawImage(c, cx - w / 2, cy - h / 2, w, h, x, 0, w, h);
      o.strokeStyle = 'rgba(0,160,255,.9)'; o.lineWidth = 2; o.beginPath(); o.moveTo(x, h - 72); o.lineTo(x + w, h - 72); o.stroke(); // zemin çentiği
      o.fillStyle = '#111'; o.fillRect(x, h, w, 34); o.fillStyle = '#fff'; o.font = '20px monospace'; o.fillText(`t=${t.toFixed(3)} #${i}`, x + 8, h + 24); }
    return out.toDataURL('image/png').split(',')[1];
  }, { t0, t1, n, kutu, odak });
  fs.writeFileSync(cikti, Buffer.from(png, 'base64')); await b.close(); srv.close(); console.log('Hazır:', cikti);
})();
