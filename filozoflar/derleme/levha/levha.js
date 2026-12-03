// Levhaları üretir: node levha.js <çıktı_klasörü> [--kare]   (--kare: her levhadan 3 PNG, video yok)
// Çıktı: levha_<n>.mp4 (1920×1080, 30 fps, yuv420p BT.709, sessiz; ses birleşimde eklenir)
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const L = require('./levhalar.json');
const out = path.resolve(process.argv[2] || 'cikti'); fs.mkdirSync(out, { recursive: true });
const KARE = process.argv.includes('--kare');
const MIME = { '.html': 'text/html; charset=utf-8', '.woff2': 'font/woff2' };
const srv = http.createServer((q, r) => { const f = path.join(__dirname, decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); });
srv.listen(0, '127.0.0.1', async () => {
  const port = srv.address().port, b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  for (const l of L) {
    await p.goto(`http://127.0.0.1:${port}/levha.html?` + new URLSearchParams({ ust: l.ust, ad: l.ad, soru: l.soru || '', dur: l.dur, seffaf: l.seffaf ? '1' : '0' }));
    await p.waitForFunction(() => window.READY);
    if (KARE) {
      for (const t of [0.3, 1.2, l.dur - 0.1]) { const b64 = await p.evaluate(t => window.renderAt(t).toDataURL('image/png').split(',')[1], t); fs.writeFileSync(path.join(out, `levha_${l.n}_${t.toFixed(1)}.png`), Buffer.from(b64, 'base64')); }
      continue;
    }
    if (l.seffaf) {  // saydam katman: PNG akışı, alfalı .mov (birleştirmede filmin planının üstüne bindirilir)
      const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '30', '-i', '-', '-c:v', 'png', '-pix_fmt', 'rgba', path.join(out, `levha_${l.n}.mov`)], { stdio: ['pipe', 'ignore', 'inherit'] });
      const N = Math.round(l.dur * 30);
      for (let i = 0; i < N; i++) { const b64 = await p.evaluate(t => window.renderAt(t).toDataURL('image/png').split(',')[1], i / 30); ff.stdin.write(Buffer.from(b64, 'base64')); }
      ff.stdin.end(); await new Promise(r => ff.on('close', r)); console.log(`levha_${l.n}.mov (${N} kare, saydam)`); continue;
    }
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '30', '-i', '-', '-vf', 'scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', path.join(out, `levha_${l.n}.mp4`)], { stdio: ['pipe', 'ignore', 'inherit'] });
    const N = Math.round(l.dur * 30);
    for (let i = 0; i < N; i++) { const b64 = await p.evaluate(t => window.renderAt(t).toDataURL('image/jpeg', 0.97).split(',')[1], i / 30); ff.stdin.write(Buffer.from(b64, 'base64')); }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
    console.log(`levha_${l.n}.mp4 (${N} kare)`);
  }
  await b.close(); srv.close();
});
