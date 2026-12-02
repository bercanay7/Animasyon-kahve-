// RAF seti, SAHİP-3: P070, P071. Bu dosyayı yalnız bu sahip değiştirir.
// Bugün: kitapçı rafı, aynı fresk paletiyle. Gerçek yayınevi, kitap adı, kapak ya da kanal adı yok. Sırtlarda yalnız "SENECA" (Latin büyük harf);
// öğüt kitaplarının sırtı düz çizgi (okunmaz). Rafta bir yer boş: "on altı yıl" rafta yok.
'use strict';
(() => {
  const F = SEN.FR;
  const ROWS = [140, 400, 660, 920], RH = 230, X0 = -300, X1 = 3200, GAP = { row: 1, x: 1478, w: 46 };
  const COLS = ['#7A3A2A', '#3E4A3A', '#C9A86A', '#4E4A5A', '#8A6A4A', '#D9C8A4', '#2E3A4A', '#A85A3A', '#6E7A55', '#B4402F'];
  // kitaplar (belirlenimci); her rafta birkaç SENECA sırtı (koyu krem zemin, dikey Latin harf), ötekiler öğüt kitapları (iki yatay şerit)
  let BOOKS = null;
  const books = () => {
    if (BOOKS) return BOOKS; BOOKS = []; const r = rng(70);
    ROWS.forEach((y, ri) => { let x = X0; while (x < X1) {
      if (ri === GAP.row && x >= GAP.x - 60 && x < GAP.x) { BOOKS.push({ x: GAP.x - 62, w: 62, h: 196, y, sen: true, col: '#3A2C22', ri }); x = GAP.x; x += GAP.w; BOOKS.push({ x, w: 60, h: 200, y, sen: true, col: '#3A2C22', ri }); x += 60; continue; }
      const w = 34 + r() * 30, h = 150 + r() * 60, sen = r() < .16; BOOKS.push({ x, w, h, y, sen, col: sen ? '#3A2C22' : COLS[Math.floor(r() * COLS.length)], ri, lean: r() < .05 ? .06 : 0 }); x += w + 1; } });
    return BOOKS;
  };
  const spine = (ctx, b, lit = 0) => {
    const yb = b.y + RH; ctx.save(); ctx.translate(b.x, yb); if (b.lean) ctx.rotate(b.lean);
    ctx.fillStyle = b.col; ctx.fillRect(0, -b.h, b.w, b.h); ctx.strokeStyle = 'rgba(20,12,8,.7)'; ctx.lineWidth = 2; ctx.strokeRect(0, -b.h, b.w, b.h);
    if (b.sen) { ctx.fillStyle = '#C9B48A'; ctx.fillRect(4, -b.h + 10, b.w - 8, 6); ctx.fillRect(4, -16, b.w - 8, 6);
      dipinto(ctx, SEN.latin('SENECA'), b.w / 2, -b.h + 30, Math.min(22, b.w * .5), { col: '#E6D3A8', align: 'left', vertical: true, p: 1, w: .1, ls: .3, seed: 7 }); }
    else { ctx.fillStyle = 'rgba(240,226,196,.55)'; ctx.fillRect(5, -b.h * .78, b.w - 10, 5); ctx.fillRect(5, -b.h * .7, b.w - 10, 3); ctx.fillStyle = 'rgba(20,12,8,.25)'; ctx.fillRect(5, -26, b.w - 10, 12); }
    if (lit) { ctx.fillStyle = `rgba(255,230,180,${(.2 * lit).toFixed(3)})`; ctx.fillRect(0, -b.h, b.w, b.h); }
    ctx.restore();
  };
  const shelf = (ctx, t, o = {}) => {
    SEN.brushRect(ctx, X0 - 200, -200, X1 - X0 + 400, 1600, '#3A2A20', 701, { dens: .5 });
    for (const y of ROWS) { ctx.fillStyle = '#2A1E16'; ctx.fillRect(X0 - 200, y, X1 - X0 + 400, RH); }
    // boşluğun içi: arka tahta; 'rafta'da ışık düşer (dikey ılık bant; hale değil)
    if (o.gapLit > 0) { const gx = GAP.x, gy = ROWS[GAP.row], g = ctx.createLinearGradient(0, gy, 0, gy + RH); g.addColorStop(0, `rgba(255,214,150,${(.15 * o.gapLit).toFixed(3)})`); g.addColorStop(1, `rgba(255,214,150,${(.75 * o.gapLit).toFixed(3)})`); ctx.fillStyle = g; ctx.fillRect(gx, gy + 10, GAP.w, RH - 10); }
    let out = null;
    for (const b of books()) { if (o.out && b === o.out.b) { out = b; continue; } spine(ctx, b); }
    for (const y of ROWS) { SEN.brushRect(ctx, X0 - 200, y + RH, X1 - X0 + 400, 30, '#8A6A48', 702 + y, { strokes: false }); ctx.fillStyle = 'rgba(20,12,8,.4)'; ctx.fillRect(X0 - 200, y + RH + 30, X1 - X0 + 400, 10); }
    if (out) { const k = o.out.k; ctx.save(); ctx.translate(out.x + out.w / 2, out.y + RH); ctx.scale(1 + .22 * k, 1 + .22 * k); ctx.translate(-out.x - out.w / 2, -(out.y + RH) + 30 * k);
      ctx.fillStyle = `rgba(10,6,4,${(.4 * k).toFixed(3)})`; ctx.fillRect(out.x + 8, out.y + RH - out.h + 8, out.w, out.h); spine(ctx, out, k); ctx.restore(); }
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, o.lx ?? 960, 300, 1100, 'rgba(255,220,170,.5)'); ctx.restore();
  };
  // P070 · geniş · H05 · Bugün: kitapçı rafı; SENECA sırtlı kitaplar, öğüt kitapları
  //   H05@raflarda: kamera raf boyunca kayar. H05@sakin: bir SENECA kitabı öne çıkar.
  plan('P070', (ctx, st) => {
    const t = st.t, tR = PE('P070', 0), tS = PE('P070', 1), k = ramp(t, tR - .3, st.end, E.io2);
    baseT(ctx); camAt(ctx, lerp(820, 1330, k), lerp(560, 520, k), lerp(1.0, 1.06, k));
    const b = books().find(q => q.sen && q.ri === 2 && q.x > 1050 && q.x < 1500) || books().find(q => q.sen);
    shelf(ctx, t, { out: { b, k: ramp(t, tS - .1, tS + .7, E.io2) }, lx: lerp(820, 1330, k) });
  });
  // P071 · yakın · H06 · Rafta bir boşluk: SENECA kitapları arasında bir kitap yeri boş
  //   H06@rafta: boşluk aydınlanır.
  plan('P071', (ctx, st) => {
    const t = st.t, tR = PE('P071', 0);
    baseT(ctx); camAt(ctx, lerp(1490, 1500, E.sine(st.p)), lerp(520, 515, E.sine(st.p)), lerp(2.6, 2.75, E.sine(st.p)));
    shelf(ctx, t, { gapLit: ramp(t, tR - .1, tR + .8, E.io2), lx: 1500 });
  });
})();
