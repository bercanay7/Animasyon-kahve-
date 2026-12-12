// motor_sessiz.js: ADAY B "yükseltilmiş sessiz film" ressamı. Motor: olumsuzluk/lib/sessiz.bundle.js (LemoLab silent-film, MIT; Ölümsüzlük yükseltmesi:
// kare kayması, tek karelik çizik). Bundle içe aktarılır, DEĞİŞTİRİLMEZ; olumsuzluk/lib/film.js'teki renderFrameTo hattı burada ressam sözleşmesine uyarlandı.
// Hat: ton resmi (1440×1080, 4:3 kapı) → Redraw (mürekkep, yıkama, tarama) → tek renk (kehribar, çizginin altında) → FilmPost (sepya, gren, titreme)
// → perde/tiyatro → kapıya yansıtma. Sahne 1920 tasarlanır; 4:3 kapı ortadan keser (ox = -240).
'use strict';
const SESSIZ = (() => {
  const FW = 1440, FH = 1080, GATE = { x: 240, y: 0, w: FW, h: FH }, OX = -240;
  const TC = makeCanvas(FW, FH), tg = TC.getContext('2d'), RC = makeCanvas(FW, FH), rg = RC.getContext('2d'), MC = makeCanvas(FW, FH), mg = MC.getContext('2d');
  let RD = null, FP = null, cam = { x: W / 2, y: H / 2, z: 1 }, p = 1, renkVar = false, st0 = null;
  const LOOK = { strength: .34, sepia: .2 }, REDRAW = { gap: 7.5, h1: .7, h2: .83, h3: .94, hatch: .4 };
  const gri = (v, a = 1) => { const c = Math.round(clamp(v) * 255); return `rgba(${c},${c},${c},${a})`; };
  const AMBER = 'rgb(205,128,38)';
  const her = fn => { fn(tg); fn(rg); };
  const R = {
    ad: 'sessiz',
    basla(st, c) { st0 = st; cam = c; renkVar = false;
      her(g => { g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; g.filter = 'none'; g.lineWidth = 1; g.setLineDash([]); g.textAlign = 'left'; g.textBaseline = 'alphabetic'; });
      tg.fillStyle = '#fff'; tg.fillRect(0, 0, FW, FH); rg.clearRect(0, 0, FW, FH); R.kat(0, 1); },
    kat(k, pp = 1) { p = pp; her(g => { g.setTransform(1, 0, 0, 1, 0, 0); katDonusum(g, cam, p, OX); }); },
    ton(P, v, a = 1) { tg.save(); tg.globalAlpha = a; tg.fillStyle = gri(v); tg.fill(P); tg.restore(); R._ort(P); },
    tonGrad(P, v0, v1, y0, y1) { const gr = tg.createLinearGradient(0, y0, 0, y1); gr.addColorStop(0, gri(v0)); gr.addColorStop(1, gri(v1)); tg.fillStyle = gr; tg.fill(P); },
    koyu(P) { for (const q of (P.l || [P])) { tg.fillStyle = gri(.07); tg.fill(q); R._ort(q); } },
    vurgu(P, a = 1) { renkVar = true; for (const q of (P.l || [P])) { tg.save(); tg.globalAlpha = a; tg.fillStyle = gri(.5); tg.fill(q); tg.restore(); rg.save(); rg.globalAlpha = a; rg.fillStyle = AMBER; rg.fill(q); rg.restore(); } },
    acik(P, w = 3) { for (const q of (P.l || [P])) { tg.fillStyle = gri(.95); tg.fill(q); tg.strokeStyle = gri(.08); tg.lineWidth = w; tg.stroke(q); R._ort(q); } },
    cizgi(P, w = 3, v = 0, a = 1) { tg.save(); tg.globalAlpha = a; tg.strokeStyle = gri(v); tg.lineWidth = w; tg.lineCap = 'round'; tg.lineJoin = 'round'; tg.stroke(P); tg.restore(); },
    isik(x, y, r, a = .5) { const gr = tg.createRadialGradient(x, y, 0, x, y, r); gr.addColorStop(0, `rgba(255,255,255,${a})`); gr.addColorStop(1, 'rgba(255,255,255,0)'); tg.fillStyle = gr; tg.fillRect(x - r, y - r, 2 * r, 2 * r); },
    _ort(P) { rg.save(); rg.globalCompositeOperation = 'destination-out'; rg.fill(P); rg.restore(); },
    kisi(o) { const k = KISI.yap(o); if (k.arka && k.arka.l.length) R.vurgu(k.arka); R.koyu(k.koyu); if (k.acik.l.length) R.acik(k.acik, Math.max(2, k.boy * .005)); if (k.vurgu.l.length) R.vurgu(k.vurgu); return k; },
    yazi(s, x, y, px, v = 0, o = {}) { const g = tg; g.save(); g.font = o.font || `600 ${px}px "Cormorant Garamond"`; g.fillStyle = gri(o.vurgu ? .5 : v); g.textAlign = o.align || 'center'; g.textBaseline = 'middle';
      if (o.rot) { g.translate(x, y); g.rotate(o.rot); } else g.translate(x, y); g.fillText(s, 0, 0); if (o.vurgu) { renkVar = true; rg.save(); rg.setTransform(g.getTransform()); rg.font = g.font; rg.textAlign = g.textAlign; rg.textBaseline = 'middle'; rg.fillStyle = AMBER; rg.fillText(s, 0, 0); rg.restore(); } g.restore(); },
    klip(xb) { her(g => { g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.beginPath(); g.rect(xb + OX, -20, W - xb + 40, H + 40); g.clip(); katDonusum(g, cam, p, OX); }); },
    klipBitir() { her(g => g.restore()); },
    bitir(ctx, st) {
      RD = RD || new SFR.Redraw(FW, FH); FP = FP || new SFP.FilmPost(FW, FH);
      const t = st.t, frame = Math.floor(t * 24 + 1e-6), kq = Math.floor(t * 15 + 1e-6);
      const src = RD.render(TC, { frame, ...REDRAW });
      let mask = null;
      if (renkVar) { mg.setTransform(1, 0, 0, 1, 0, 0); mg.globalCompositeOperation = 'source-over'; mg.clearRect(0, 0, FW, FH); mg.drawImage(RC, 0, 0); mg.globalCompositeOperation = 'multiply'; mg.filter = 'contrast(.55) brightness(1.65)'; mg.drawImage(src, 0, 0); mg.filter = 'none';
        mg.globalCompositeOperation = 'destination-in'; mg.drawImage(RC, 0, 0); mg.globalCompositeOperation = 'source-over'; mask = MC; }
      const dev = FP.render(src, { frame, strength: OLCUM ? 0 : LOOK.strength, sepia: LOOK.sepia, scratches: 0, crank: 1, exposure: 1, halation: 1 }, mask);
      ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over';
      SFC.theatre(ctx, 1920, 1080, GATE, Math.max(.3, FP.mean), 1);
      ctx.beginPath(); ctx.roundRect(GATE.x, GATE.y, GATE.w, GATE.h, 22); ctx.clip();
      const hs = n => { const v = Math.sin(n * 127.1 + 311.7) * 43758.5453; return v - Math.floor(v); };
      const wx = OLCUM ? 0 : (hs(kq) - .5) * 2.4, wy = OLCUM ? 0 : (hs(kq + 91) - .5) * 3.2;
      ctx.drawImage(dev, GATE.x + wx, GATE.y + wy);
      if (!OLCUM && hs(kq * 7 + 3) < .16) { const cx = GATE.x + 60 + hs(kq * 13) * (FW - 120), ac = hs(kq * 5) < .7; ctx.save(); ctx.globalAlpha = .28 + hs(kq * 3) * .3; ctx.strokeStyle = ac ? '#efe8da' : '#1a1612'; ctx.lineWidth = .8 + hs(kq * 17) * 1.4;
        ctx.beginPath(); const y0 = GATE.y + hs(kq * 19) * 300; ctx.moveTo(cx, y0); ctx.bezierCurveTo(cx + 3, y0 + 300, cx - 2, y0 + 600, cx + (hs(kq * 23) - .5) * 8, y0 + 500 + hs(kq * 29) * 500); ctx.stroke(); ctx.restore(); }
      if (!OLCUM) SFP.damage(ctx, GATE.x, GATE.y, FW, FH, frame, LOOK.strength);
      ctx.restore();
    },
    gecis: {
      // zaman sıçraması: iris kapanır / açılır (sessiz film dilinin kendi geçişi)
      zaman(ctx, eski, pp) { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); if (pp < .5) { ctx.drawImage(eski, 0, 0); SFC.iris(ctx, 1920, 1080, 960, 540, (1 - E.io2(pp * 2)) * 900, 4); } else SFC.iris(ctx, 1920, 1080, 960, 540, E.io2((pp - .5) * 2) * 900 + 1, 4); ctx.restore(); },
    },
    pozT: t => Math.floor(t * 15 + 1e-6) / 15,
  };
  return R;
})();
