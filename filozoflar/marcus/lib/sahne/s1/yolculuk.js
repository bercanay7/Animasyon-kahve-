// YOLCULUK seti, SAHİP-1: P007. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Bugün: masada açık bir kitap; telifli kapak ve çeviri metni yok (sayfada yalnız başlık ΤΑ ΕΙΣ ΕΑΥΤΟΝ ve okunmaz baskı çizgileri,
// sonra Leopold 1908 Yunancası: I.1 başı). Okurun eli koyu siluet, yüz kadraj dışı.
'use strict';
(() => {
  const O = window.s1ortak, STY = MAR.STY_FR;
  const M = new DOMMatrix().translate(960, 560).scale(1, .62).rotate(-4);
  const PW = 560, PH = 760;
  const GRK = ['ΠΑΡΑ ΤΟΥ ΠΑΠΠΟΥ', 'ΟΥΗΡΟΥ ΤΟ ΚΑΛΟΗΘΕΣ', 'ΚΑΙ ΑΟΡΓΗΤΟΝ', 'ΠΑΡΑ ΤΗΣ ΔΟΞΗΣ ΚΑΙ', 'ΜΝΗΜΗΣ ΤΗΣ ΠΕΡΙ ΤΟΥ', 'ΓΕΝΝΗΣΑΝΤΟΣ ΤΟ', 'ΑΙΔΗΜΟΝ ΚΑΙ', 'ΑΡΡΕΝΙΚΟΝ'];
  // sayfa yüzü (yerel: x 0..PW sağa, y -PH/2..PH/2); kind: 'text' baskı çizgileri, 'title' başlık + satırlar; pap: papirüse dönüş 0..1
  function face(c, kind, pap, seed) {
    c.fillStyle = mixCol('#F4EEDE', '#EFE0B4', pap); c.fillRect(0, -PH / 2, PW, PH);
    if (pap > 0) { const r = rng(12); c.lineWidth = 2; for (let i = 0; i < 60; i++) { const y = -PH / 2 + r() * PH; c.strokeStyle = `rgba(150,120,70,${(.15 * pap).toFixed(3)})`; c.beginPath(); c.moveTo(0, y); c.lineTo(PW, y + (r() - .5) * 4); c.stroke(); } }
    const r = rng(seed); let y0 = -PH / 2 + 80;
    if (kind === 'title') { dipinto(c, 'ΤΑ ΕΙΣ ΕΑΥΤΟΝ', PW / 2, -PH / 2 + 110, 34, { col: '#2A1A10', w: .08, ls: .3, seed: 7 }); y0 = -PH / 2 + 220; }
    for (let i = 0; i < (kind === 'title' ? 8 : 15); i++) {
      const y = y0 + i * 36, L = (PW - 120) * (i === 14 ? .5 : .82 + r() * .18);
      if (pap < 1) { c.fillStyle = `rgba(90,80,70,${(.45 * (1 - pap)).toFixed(3)})`; c.fillRect(60, y - 4, L, 8); }
      if (pap > 0 && kind === 'title' && i < GRK.length) dipinto(c, GRK[i], 60, y, 20, { col: `rgba(42,26,16,${pap.toFixed(3)})`, align: 'left', w: .08, ls: .24, seed: 20 + i });
    }
  }
  plan('P007', (ctx, st) => {
    const t = st.t, u = st.p, tK = PE('P007', 0), tN = PE('P007', 1);
    const flip = ramp(t, tK - .4, tK + 1.1, E.io2), lift = ramp(t, tN - .3, st.end, E.io2);
    baseT(ctx); camAt(ctx, lerp(1000, 980, lift), lerp(560, 520, lift), lerp(1.42, 1.06, lift) + .02 * E.sine(u));
    // masa (açık ahşap) ve sıcak yumuşak ışık (lamba görünmez)
    ctx.fillStyle = '#B48E62'; ctx.fillRect(-400, -400, 2800, 1900);
    { const r = rng(9); ctx.strokeStyle = 'rgba(120,84,46,.22)'; ctx.lineWidth = 3; for (let i = 0; i < 40; i++) { const y = -300 + i * 42 + r() * 10; ctx.beginPath(); ctx.moveTo(-400, y); ctx.bezierCurveTo(400, y + 18, 1200, y - 14, 2400, y + 6); ctx.stroke(); } }
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 1400, 200, 1100, 'rgba(255,214,150,.6)'); ctx.restore();
    const M0 = ctx.getTransform(); ctx.save(); ctx.setTransform(M0.multiply(M));
    // kitap: kalınlık ve gölge, iki sayfa
    ctx.fillStyle = 'rgba(70,45,25,.3)'; ctx.fillRect(-PW - 30, -PH / 2 + 20, 2 * PW + 70, PH + 30);
    ctx.fillStyle = '#D8CDB4'; ctx.fillRect(-PW - 12, -PH / 2 + 8, 2 * PW + 24, PH + 8);
    const pap = lift;
    ctx.save(); ctx.scale(-1, 1); face(ctx, 'text', 0, 3); ctx.restore(); // sol sayfa (aynalı çizim: satırlar sağdan sola görünmesin diye yeniden)
    ctx.fillStyle = '#F4EEDE'; ctx.fillRect(-PW, -PH / 2, PW, PH); { const r = rng(3); for (let i = 0; i < 15; i++) { ctx.fillStyle = 'rgba(90,80,70,.45)'; ctx.fillRect(-PW + 60, -PH / 2 + 80 + i * 36 - 4, (PW - 120) * (.82 + r() * .18), 8); } }
    face(ctx, 'title', pap, 5); // sağ sayfa: altta başlık sayfası (çevrilen sayfanın ardından görünür)
    // çevrilen sayfa: sırttan (x=0) kalkar, sola yatar; ön yüz önce, sonra arka yüz
    let edge = null;
    if (flip < 1) {
      const a = flip * PI, cx = Math.cos(a), w = PW * cx, curl = Math.sin(a) * 60;
      ctx.save();
      if (cx > 0) { ctx.beginPath(); ctx.moveTo(0, -PH / 2); ctx.quadraticCurveTo(w * .6, -PH / 2 - curl, w, -PH / 2 - curl * .4); ctx.lineTo(w, PH / 2 - curl * .4); ctx.quadraticCurveTo(w * .6, PH / 2 - curl, 0, PH / 2); ctx.closePath(); ctx.clip(); ctx.transform(cx, 0, 0, 1, 0, 0); face(ctx, 'text', 0, 11); }
      else { ctx.beginPath(); ctx.moveTo(0, -PH / 2); ctx.quadraticCurveTo(w * .6, -PH / 2 - curl, w, -PH / 2 - curl * .4); ctx.lineTo(w, PH / 2 - curl * .4); ctx.quadraticCurveTo(w * .6, PH / 2 - curl, 0, PH / 2); ctx.closePath(); ctx.clip(); ctx.fillStyle = '#EDE5D2'; ctx.fillRect(-PW, -PH / 2 - 80, PW, PH + 80); }
      ctx.restore();
      ctx.fillStyle = `rgba(70,45,25,${(.18 * Math.sin(a)).toFixed(3)})`; ctx.fillRect(Math.min(0, w), -PH / 2, Math.abs(w) * .25, PH);
      edge = [w, PH / 2 - 60 - curl * .4];
    }
    ctx.strokeStyle = 'rgba(90,70,50,.5)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(0, -PH / 2); ctx.lineTo(0, PH / 2); ctx.stroke();
    ctx.restore();
    // okurun eli: sayfanın sağ alt köşesini tutar, sayfayla döner, sonra kadrajdan çekilir (koyu siluet; yüz yok)
    const toW = q => { const p = M.transformPoint(new DOMPoint(q[0], q[1])); return [p.x, p.y]; };
    const rest = toW([PW - 40, PH / 2 - 60]), h = edge ? toW(edge) : toW([-PW + 40, PH / 2 - 60]);
    const away = ramp(t, tK + 1.1, tK + 2.2, E.io2), hp = lerp2(t < tK - .4 ? rest : h, [h[0] + 900, h[1] + 700], away);
    if (away < 1) { // kol sağ alttan girer (koyu kazak), el sayfa köşesini başparmakla işaret parmağı arasında tutar
      const ang = Math.atan2(1500 - hp[1], 2300 - hp[0]);
      ctx.save(); ctx.translate(hp[0], hp[1]); ctx.rotate(ang);
      ctx.fillStyle = '#4A3A30'; ctx.beginPath(); ctx.moveTo(40, -40); ctx.lineTo(1600, -95); ctx.lineTo(1600, 95); ctx.lineTo(40, 40); ctx.closePath(); ctx.fill();
      ctx.strokeStyle = 'rgba(210,168,110,.35)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(60, -26); ctx.quadraticCurveTo(70, 0, 60, 26); ctx.stroke(); // yen ağzı
      ctx.fillStyle = STY.fill; ctx.beginPath(); spline(ctx, [[50, -26], [10, -30], [-30, -22], [-52, -8], [-54, 8], [-30, 22], [10, 28], [50, 24]], true, .8); ctx.fill(); // avuç (yandan)
      for (const [dy, L] of [[-14, 30], [-2, 34], [10, 30]]) { ctx.beginPath(); ctx.ellipse(-56 - L / 2 + 8, dy, L / 2, 6, 0, 0, TAU); ctx.fill(); } // parmaklar (kapalı, yan yana)
      ctx.beginPath(); ctx.ellipse(-40, -30, 22, 7, -.3, 0, TAU); ctx.fill(); // başparmak (sayfanın üstünde)
      ctx.strokeStyle = STY.cut; ctx.lineWidth = 1.6; ctx.beginPath(); ctx.moveTo(-50, -8); ctx.lineTo(-86, -8); ctx.moveTo(-50, 4); ctx.lineTo(-90, 4); ctx.stroke();
      ctx.restore(); }
  });
})();
