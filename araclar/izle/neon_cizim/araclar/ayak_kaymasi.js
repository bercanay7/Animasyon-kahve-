// Ayak kayması ölçümü (Neon sahnesi): sahnede renderFrame içinde window.__dbg={nA,fA (IK bilek), nT,fT (hedef bilek), nS,fS (salınımda mı)} yazılmalı.
// Kullanım: node ayak_kaymasi.js sahne_dbg.html  -> basış fazında bilek kayması (px) ve IK hedef kaçırma (px)
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
await p.goto('file://' + path.resolve(process.argv[2]) + '?render=1');
const r = await p.evaluate(() => { const o = []; for (let i = 0; i < 270; i++) { renderFrame(i / 30); o.push(JSON.parse(JSON.stringify(window.__dbg))); } return o; });
let slipN = 0, slipF = 0, missN = 0, missF = 0, maxN = 0, maxF = 0;
for (let i = 1; i < r.length; i++) {
  const a = r[i - 1], c = r[i];
  if (!a.nS && !c.nS) { const d = Math.hypot(c.nA[0] - a.nA[0], c.nA[1] - a.nA[1]); slipN += d; maxN = Math.max(maxN, d); }
  if (!a.fS && !c.fS) { const d = Math.hypot(c.fA[0] - a.fA[0], c.fA[1] - a.fA[1]); slipF += d; maxF = Math.max(maxF, d); }
}
for (const c of r) { missN = Math.max(missN, Math.hypot(c.nA[0] - c.nT[0], c.nA[1] - c.nT[1])); missF = Math.max(missF, Math.hypot(c.fA[0] - c.fT[0], c.fA[1] - c.fT[1])); }
console.log(JSON.stringify({ basisKaymasiToplam_px: [slipN.toFixed(1), slipF.toFixed(1)], kareBasinaEnCok_px: [maxN.toFixed(2), maxF.toFixed(2)], hedefeUlasamama_enCok_px: [missN.toFixed(1), missF.toFixed(1)] }));
await b.close(); })();
