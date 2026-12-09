// node tools/ozet.js [çıktı klasörü] — her planın ortasından bir kare (tam boy PNG) + ölçek/zaman listesi; yerel sunucu
const { chromium } = require('playwright'); const path = require('path'), http = require('http'), fs = require('fs');
const ROOT = path.resolve(__dirname, '..'); const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.png': 'image/png', '.woff2': 'font/woff2' };
(async () => { const out = process.argv[2] || path.join(ROOT, 'kurgu/kareler'); fs.mkdirSync(out, { recursive: true }); const only = (process.env.ONLY || '').split(',').filter(Boolean);
  const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (!f.startsWith(ROOT) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); }).listen(0);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } }); p.on('pageerror', e => console.log('HATA', e.message)); p.on('console', m => { if (/plan|ust|kelime yok/.test(m.text())) console.log(m.text()); });
  await p.goto(`http://127.0.0.1:${srv.address().port}/film.html?render=1`); await p.waitForFunction(() => window.READY, null, { timeout: 60000 });
  const shots = await p.evaluate(() => { shotAt(0); return SHOTS.map((s, i) => ({ id: s.id, at: s.at, olcek: s.olcek, end: SHOTS[i + 1] ? SHOTS[i + 1].at : DUR })); });
  const list = []; let prev = null;
  for (const s of shots) { if (only.length && !only.includes(s.id)) continue; const t = s.at + (s.end - s.at) * (+(process.env.K || .6));
    const d = await p.evaluate(t => renderFrame(t).toDataURL('image/png'), t); fs.writeFileSync(path.join(out, s.id + '.png'), Buffer.from(d.split(',')[1], 'base64'));
    list.push(`${s.id}\t${s.olcek}\t${s.at.toFixed(1)}\t${(s.end - s.at).toFixed(1)}${prev === s.olcek ? '\tARDIŞIK AYNI ÖLÇEK' : ''}${s.olcek === 'K' && s.end - s.at > 8 ? '\tKART > 8 SN' : ''}`); prev = s.olcek; }
  fs.writeFileSync(path.join(out, 'liste.tsv'), list.join('\n') + '\n'); console.log(list.filter(l => /ARDIŞIK|KART/.test(l)).join('\n') || 'kural ihlali yok', '\n', list.length, 'plan'); await b.close(); srv.close(); })();
