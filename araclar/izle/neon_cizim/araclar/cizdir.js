// Neon sahnesini Playwright ile kare kare çizer: node cizdir.js sahne.html cikti_klasoru 30 9 [t1 t2 ...]
// Sözleşme: canvas#c 1920x1080, window.renderFrame(t), ?render=1 ile döngü yok. Belirlenimciliği de sınar.
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const [html, out, fpsS, durS, ...ts] = process.argv.slice(2);
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  const errs = [];
  p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.goto('file://' + path.resolve(html) + '?render=1');
  await p.evaluate(() => window.ready || true);
  // belirlenimcilik denetimi: aynı t iki kez -> aynı piksel
  const det = await p.evaluate(() => { renderFrame(4.321); const a = document.getElementById('c').toDataURL(); renderFrame(1.0); renderFrame(4.321); return a === document.getElementById('c').toDataURL(); });
  console.log('belirlenimci:', det);
  const list = ts.length ? ts.map(Number) : Array.from({ length: Math.round(+durS * +fpsS) }, (_, i) => i / +fpsS);
  let i = 0; const t0 = Date.now();
  for (const t of list) {
    const b64 = await p.evaluate(t => { renderFrame(t); return document.getElementById('c').toDataURL('image/png').split(',')[1]; }, t);
    fs.writeFileSync(path.join(out, ts.length ? `t${t.toFixed(2)}.png` : `f${String(i).padStart(4, '0')}.png`), Buffer.from(b64, 'base64')); i++;
  }
  console.log('kare', i, 'sure ms', Date.now() - t0, 'hatalar', JSON.stringify(errs.slice(0, 5)));
  await b.close();
})();
