// motor_kolaj.js: ADAY A "arşiv kolajı" ressamı. Her katman ayrı bir kâğıt parçasıdır: kâğıt dokusu + katmanlar arası gölge (masaya
// yapıştırılmış kesik kâğıt). Siluetler siyah kâğıttan kesilmiş gibi: ince fildişi kesim payı (birleşik dış kontur; eklem çizgisi yok).
// Hareket: figür ve nesne "ikişerli" (15 poz/sn: elle kaydırılmış kesik kâğıt), kamera akıcı (30 kare/sn).
// Ton eşlemesi: v (0 mürekkep .. 1 kâğıt) → sıcak arşiv paleti; tek vurgu rengi kehribar.
'use strict';
const KOLAJ = (() => {
  const NK = 6;                                    // katman sayısı (0 arka zemin .. 5 ön)
  const mkL = () => { const c = makeCanvas(DW, DH); return { c, g: c.getContext('2d') }; };
  const L = Array.from({ length: NK }, () => ({ ton: mkL(), siyah: mkL(), ust: mkL(), kullan: false, p: 1, golge: 1 }));
  const tmp = mkL();
  const PAL = [[27, 22, 17], [74, 60, 46], [128, 108, 84], [176, 156, 124], [214, 198, 166], [238, 228, 205]];
  const renk = (v, a = 1) => { v = clamp(v) * (PAL.length - 1); const i = Math.min(PAL.length - 2, Math.floor(v)), u = v - i, c = PAL[i].map((x, k) => Math.round(lerp(x, PAL[i + 1][k], u))); return `rgba(${c[0]},${c[1]},${c[2]},${a})`; };
  const VURGU = 'rgb(200,128,40)', KAGIT = 'rgb(238,228,205)', SIYAH = 'rgb(24,19,15)';
  // kâğıt dokusu (bir kez): lif + leke + gren; katmanlara 'multiply' ile ve yalnız boyalı yerlere (source-atop)
  let DOKU = null;
  function doku() {
    if (DOKU) return DOKU; const w = 640, h = 360, c = makeCanvas(w, h), x = c.getContext('2d'), id = x.createImageData(w, h);
    for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const m = noise2(i / 70, j / 70, 3) * .55 + noise2(i / 14, j / 14, 7) * .3 + noise2(i / 2.2, j / 40, 9) * .15;
      const v = 255 - Math.round(m * 46 + hash2(i, j, 5) * 14); const k = (j * w + i) * 4; id.data[k] = v; id.data[k + 1] = v - 4; id.data[k + 2] = v - 12; id.data[k + 3] = 255; }
    x.putImageData(id, 0, 0); return (DOKU = c);
  }
  let cam = { x: W / 2, y: H / 2, z: 1 }, kat = 0, st0 = null;
  const R = {
    ad: 'kolaj', VURGU, renk,
    basla(st, c) { cam = c; st0 = st; for (const l of L) { for (const q of [l.ton, l.siyah, l.ust]) { q.g.setTransform(1, 0, 0, 1, 0, 0); q.g.clearRect(0, 0, DW, DH); q.g.globalAlpha = 1; } l.kullan = false; l.p = 1; l.golge = 1; } R.kat(0, 1); },
    // katman seç: p paralaks payı, golge 0..1 (katmanın altındaki gölge gücü)
    kat(k, p = 1, golge) { kat = k; const l = L[k]; l.kullan = true; l.p = p; if (golge != null) l.golge = golge;
      for (const q of [l.ton, l.siyah, l.ust]) { baseT(q.g); katDonusum(q.g, cam, p); } },
    g: () => L[kat].ton.g,
    // ekran x ≥ xb bölgesine kırp (sağdan silme geçişi)
    klip(xb) { const l = L[kat]; for (const q of [l.ton, l.siyah, l.ust]) { q.g.save(); baseT(q.g); q.g.beginPath(); q.g.rect(xb, -20, W - xb + 40, H + 40); q.g.clip(); katDonusum(q.g, cam, l.p); } },
    klipBitir() { const l = L[kat]; for (const q of [l.ton, l.siyah, l.ust]) q.g.restore(); },
    ton(P, v, a = 1) { const g = L[kat].ton.g; g.fillStyle = renk(v, a); g.fill(P); },
    tonGrad(P, v0, v1, y0, y1) { const g = L[kat].ton.g, gr = g.createLinearGradient(0, y0, 0, y1); gr.addColorStop(0, renk(v0)); gr.addColorStop(1, renk(v1)); g.fillStyle = gr; g.fill(P); },
    koyu(P) { const g = L[kat].siyah.g; g.fillStyle = SIYAH; if (P.l) for (const p of P.l) g.fill(p); else g.fill(P); },
    vurgu(P, a = 1) { const g = L[kat].ust.g; g.save(); g.globalAlpha = a; g.fillStyle = VURGU; if (P.l) for (const p of P.l) g.fill(p); else g.fill(P); g.restore(); },
    acik(P, w = 3) { const g = L[kat].ust.g; g.fillStyle = KAGIT; g.strokeStyle = SIYAH; g.lineWidth = w; for (const p of (P.l || [P])) { g.fill(p); g.stroke(p); } },
    cizgi(P, w = 3, v = 0, a = 1) { const g = L[kat].ton.g; g.save(); g.globalAlpha = a; g.strokeStyle = renk(v); g.lineWidth = w; g.lineCap = 'round'; g.lineJoin = 'round'; g.stroke(P); g.restore(); },
    isik(x, y, r, a = .5) { const g = L[kat].ton.g, gr = g.createRadialGradient(x, y, 0, x, y, r); gr.addColorStop(0, `rgba(255,236,196,${a})`); gr.addColorStop(1, 'rgba(255,236,196,0)'); g.fillStyle = gr; g.fillRect(x - r, y - r, 2 * r, 2 * r); },
    kisi(o) { const k = KISI.yap(o); R.koyu(k.koyu); if (k.acik.l.length) R.acik(k.acik, Math.max(2, k.boy * .005)); if (k.vurgu.l.length) R.vurgu(k.vurgu); return k; },
    yazi(s, x, y, px, v = 0, o = {}) { const g = L[kat].ton.g; g.save(); g.font = o.font || `600 ${px}px "Cormorant Garamond"`; g.fillStyle = o.vurgu ? VURGU : renk(v); g.textAlign = o.align || 'center'; g.textBaseline = 'middle'; if (o.rot) { g.translate(x, y); g.rotate(o.rot); g.fillText(s, 0, 0); } else g.fillText(s, x, y); g.restore(); },
    // kare bitişi: katmanlar arkadan öne; her katman: ton (+doku) → siyah kâğıt (kesim payı + doku) → üst; altına gölge
    bitir(ctx) {
      const D = doku();
      ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
      for (const l of L) { if (!l.kullan) continue;
        // ton katmanına doku
        { const mx = tmp.g; mx.setTransform(1, 0, 0, 1, 0, 0); mx.globalCompositeOperation = 'source-over'; mx.clearRect(0, 0, DW, DH); mx.drawImage(D, 0, 0, DW, DH);
          mx.globalCompositeOperation = 'destination-in'; mx.drawImage(l.ton.c, 0, 0); mx.globalCompositeOperation = 'source-over';
          const tg = l.ton.g; tg.save(); tg.setTransform(1, 0, 0, 1, 0, 0); tg.globalCompositeOperation = 'multiply'; tg.drawImage(tmp.c, 0, 0); tg.restore(); }
        // siyah kâğıt: kesim payı (dış kontur genişletme: 8 yönde kaydırılmış fildişi kopya), sonra siyah
        const sg = l.siyah.g; const tx = tmp.g; tx.setTransform(1, 0, 0, 1, 0, 0); tx.clearRect(0, 0, DW, DH);
        const pay = 3.2 * RS; for (let k = 0; k < 8; k++) { const a = k / 8 * TAU; tx.drawImage(l.siyah.c, Math.cos(a) * pay, Math.sin(a) * pay); }
        tx.globalCompositeOperation = 'source-in'; tx.fillStyle = 'rgb(232,222,198)'; tx.fillRect(0, 0, DW, DH); tx.globalCompositeOperation = 'source-over'; tx.drawImage(l.siyah.c, 0, 0);
        // gölge: tüm katman (ton + siyah + üst) birlikte, aşağı sağa
        if (l.golge > 0) { ctx.save(); ctx.shadowColor = `rgba(20,12,6,${.55 * l.golge})`; ctx.shadowBlur = 14 * RS; ctx.shadowOffsetX = 5 * RS; ctx.shadowOffsetY = 7 * RS; ctx.drawImage(l.ton.c, 0, 0); ctx.drawImage(tmp.c, 0, 0); ctx.restore(); }
        else { ctx.drawImage(l.ton.c, 0, 0); ctx.drawImage(tmp.c, 0, 0); }
        ctx.drawImage(l.ust.c, 0, 0);
      }
      ctx.restore();
    },
    // son işlem: hafif vinyet + kâğıt lekesi (ekrana sabit), sıcak ton
    son(ctx) { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); const g = ctx.createRadialGradient(DW / 2, DH * .5, DH * .4, DW / 2, DH / 2, DW * .62); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(30,18,8,.38)'); ctx.fillStyle = g; ctx.fillRect(0, 0, DW, DH); ctx.restore(); },
    gecis: {
      // zaman sıçraması: yeni kâğıt sayfası alttan değil SAĞDAN kayar ve eskiyi örter (dosyada sayfa çevirmek); kenarda gölge
      zaman(ctx, eski, p) { const e = E.io3(p), x0 = DW * (1 - e); const yeni = makeCanvas.cache || (makeCanvas.cache = makeCanvas(DW, DH)); const yx = yeni.getContext('2d');
        yx.setTransform(1, 0, 0, 1, 0, 0); yx.clearRect(0, 0, DW, DH); yx.drawImage(ctx.canvas, 0, 0);
        ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(eski, 0, 0);
        ctx.shadowColor = 'rgba(15,9,4,.6)'; ctx.shadowBlur = 30 * RS; ctx.shadowOffsetX = -12 * RS; ctx.drawImage(yeni, x0, (1 - e) * 40 * RS, DW, DH); ctx.restore(); },
      cozul(ctx, eski, p) { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1 - E.io2(p); ctx.drawImage(eski, 0, 0); ctx.restore(); },
    },
    // figürler 15 poz/sn (kesik kâğıt hissi): sahne bu zamanı kullanır
    pozT: t => Math.floor(t * 15 + 1e-6) / 15,
  };
  return R;
})();
