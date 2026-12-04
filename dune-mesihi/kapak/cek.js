// node dune-mesihi/kapak/cek.js A B C ...  → kapak/kapak_X.jpg (1280×720) ; sunucu kökü depo kökü
const { chromium } = require('playwright'); const path = require('path'), http = require('http'), fs = require('fs'), { execFileSync } = require('child_process');
const ROOT = path.resolve(__dirname, '../..'), OUT = __dirname;
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.woff2': 'font/woff2' };
(async () => {
  const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (!f.startsWith(ROOT) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': MIME[path.extname(f).toLowerCase()] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); }).listen(0);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  p.on('console', m => { if (/\[kapak|HATA/.test(m.text())) console.log(m.text()); }); p.on('pageerror', e => console.log('HATA', e.message));
  for (const k of process.argv.slice(2)) {
    await p.goto(`http://127.0.0.1:${srv.address().port}/dune-mesihi/kapak/kapak.html?k=${k}`); await p.waitForFunction(() => window.READY, null, { timeout: 90000 });
    const png = path.join(OUT, `.tmp_${k}.png`); await p.screenshot({ path: png });
    const jpg = path.join(OUT, `kapak_${k}.jpg`);
    execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', png, '-vf', 'scale=1280:720:flags=lanczos', '-q:v', '2', jpg]); fs.unlinkSync(png);
    console.log(k, 'genişlik', JSON.stringify(await p.evaluate(() => window.GENISLIK)), (fs.statSync(jpg).size / 1024).toFixed(0) + ' KB');
  }
  await b.close(); srv.close();
})();
