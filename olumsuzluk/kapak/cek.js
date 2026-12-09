// node olumsuzluk/kapak/cek.js A B C E F → kapak/kapak_X.jpg (1280×720)
const { chromium } = require('playwright'); const path = require('path'), http = require('http'), fs = require('fs'), { execFileSync } = require('child_process');
const ROOT = path.resolve(__dirname, '..'), OUT = __dirname; const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.woff2': 'font/woff2' };
(async () => { const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (!f.startsWith(ROOT) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); }).listen(0);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } }); p.on('pageerror', e => console.log('HATA', e.message));
  for (const k of process.argv.slice(2)) { await p.goto(`http://127.0.0.1:${srv.address().port}/kapak/kapak.html?render=1&k=${k}`); await p.waitForFunction(() => window.READY, null, { timeout: 90000 });
    await p.evaluate(async () => { await document.fonts.load('300px "Bebas Neue"', 'İŞĞÜÖÇ'); kapakCiz(); });
    const png = path.join(OUT, `.t_${k}.png`); await (await p.$('#k')).screenshot({ path: png }); const jpg = path.join(OUT, `kapak_${k}.jpg`);
    execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', png, '-vf', 'scale=1280:720:flags=lanczos', '-q:v', '2', jpg]); fs.unlinkSync(png);
    console.log(k, JSON.stringify(await p.evaluate(() => window.GENISLIK)), (fs.statSync(jpg).size / 1024).toFixed(0) + ' KB'); }
  await b.close(); srv.close(); })();
