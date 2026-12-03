// KACIS seti, SAHİP-1: P004. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Ortak yardımcılar: window.S1 (s1/atina.js).
'use strict';
(() => {
  // ══════════ P004 · geniş · A03 · Kırmızı figür Aristoteles kapıdan çıkar, omzunda torba, elinde rulo; geriye bakar (kapak A'nın sağ yarısı) ══════════
  //   plan başından: Lykeion kapısının eşiğinden çıkıp sağa, denize inen yola yürür (araclar/hareket)
  //   A03@dedi: ara eylem (başla 'ikinci' arası 5,3 sn idi): bir rüzgâr eser, çınar salınır, himation kıpırdar, yapraklar yoldan savrulur (kapı P033'teki gibi açık kalır)
  //   A03@ikinci: durur, başını geriye (kente) çevirir
  //   A03@istemiyorum: yürümeye devam eder, baş öne döner
  // Hassasiyet: omuzda sopa yok (haç); torba omuzdan yumuşak bir iple kalçanın arkasına sarkar. Gece değil alacakaranlık (açık zemin); dışarısı parlak beyaz değil.
  const G4 = 842, S4 = 3.6, DOOR = { x0: 250, x1: 440, y0: 500 };
  // P033 (SAHİP-2, s2/kacis.js + s2/atina.js K.bag) ile aynı dil: aynı kaçış anının iki çekimi. Aşağıdaki üç parça oradan kopyadır (düzenlenmedi):
  // omuz torbası (sopa yok): yakın omuzdan uzak kalçaya çapraz kayış, torba kalçanın arkasında; ip yumuşak
  const bag = (G, J) => {
    const a = add(J.shoulder, rot([1.6, -1.2], J.T)), b = add(J.hip, rot([-7.6, -4.2], J.T)), m = lerp2(a, b, .5);
    G.paint(c => { c.moveTo(...a); c.quadraticCurveTo(m[0] + 1.2, m[1] + .8, ...b); }, '#6A4A2C', 1.25, false);
    G.paint(c => { c.moveTo(...a); c.quadraticCurveTo(m[0] + 1.2, m[1] + .8, ...b); }, SK.ink, .3, false);
    const c0 = add(b, [-1.2, -.6]);
    G.part(c => spline(c, [[c0[0] - 2.6, c0[1] - 1], [c0[0] + 2.2, c0[1] - 1.4], [c0[0] + 3.8, c0[1] + 3], [c0[0] + 2.8, c0[1] + 7.6], [c0[0] - 2.4, c0[1] + 8], [c0[0] - 4.4, c0[1] + 3.4]], true, .8), { fill: '#B08A5A', cutW: .3 });
    G.paint(c => { c.moveTo(c0[0] - 2.2, c0[1] + .6); c.quadraticCurveTo(c0[0], c0[1] + 1.4, c0[0] + 2.2, c0[1] + .4); }, SK.ink, .26, false);
  };
  // alacakaranlık göğü: açık krem → sıcak pembe-okra (karanlık değil)
  function dusk(ctx, y1) { const g = ctx.createLinearGradient(0, -300, 0, y1); g.addColorStop(0, '#F2E2C6'); g.addColorStop(1, '#E8BE96'); ctx.fillStyle = g; ctx.fillRect(-1000, -500, 4000, y1 + 500); }
  // alacakaranlığın alçak sıcak ışığı (sağdan, denizden)
  function duskLight(ctx) { ctx.save(); ctx.globalCompositeOperation = 'multiply'; const g = ctx.createLinearGradient(-200, 0, 2400, 0); g.addColorStop(0, 'rgba(214,180,150,.35)'); g.addColorStop(1, 'rgba(255,255,255,0)'); ctx.fillStyle = g; ctx.fillRect(-1000, -500, 4000, 2000); ctx.restore(); }
  S1.bag = bag;
  plan('P004', (ctx, st) => {
    const t = st.t, tD = Wd('A03', 'dedi'), tI = PE('P004', 0), tIs = PE('P004', 1);
    // tur 4: kancanın en güçlü cümlesi yakında. 'Atinalıların'da kamera figüre yaklaşır (orta-yakın, yüz kadrajın sol üçte birinde), 'istemiyorum'da en yakın
    const tAt = Wd('A03', 'Atinalıların');
    const yol = S1.once('P004' + st.at, () => S1.pinned(xx => yurur({ t0: st.at - 1.2, t1: st.end + 1, x0: xx, dir: 1, s: S4,
      go: t2 => 1 - ramp(t2, tI - .6, tI - .05, E.io2) + ramp(t2, tIs + .05, tIs + .7, E.io2) }), st.at, 345));
    { const fx = yol(t).x, hy = G4 - 86 * S4, near = ramp(t, tAt - .3, tAt + 1.1, E.io2), close = ramp(t, tIs - .3, tIs + .6, E.io2);
      const wide = [lerp(780, 990, clamp((t - st.at) / (st.end - st.at))), 566, lerp(1.0, 1.05, clamp((t - st.at) / (st.end - st.at)))];
      const z = lerp(wide[2], lerp(2.7, 3.3, close), near), mid = [fx + 320 / z, hy + 120 / z];
      baseT(ctx); camAt(ctx, lerp(wide[0], mid[0], near), lerp(wide[1], mid[1], near), z); }
    // alacakaranlık göğü (açık: krem → sıcak kum), uzakta deniz ve Akropolis
    lightGround(ctx, { x: 1200, y: 400, r: 1500 }); dusk(ctx, 640);
    acropolis(ctx, 760, 616, .8);
    ctx.fillStyle = '#B9B7A6'; ctx.fillRect(1080, 600, 1400, 44); // deniz (soluk gri-mavi şerit)
    ctx.strokeStyle = 'rgba(90,62,42,.35)'; ctx.lineWidth = 1.6; for (let k = 0; k < 5; k++) { const y = 610 + k * 7, ph = (t * 18 + k * 37) % 120; ctx.beginPath(); for (let x = 1100 - ph; x < 2400; x += 120) { ctx.moveTo(x, y); ctx.lineTo(x + 40, y); } ctx.stroke(); }
    ctx.fillStyle = '#D8BA90'; ctx.beginPath(); ctx.moveTo(-400, 640); ctx.lineTo(1080, 640); ctx.quadraticCurveTo(1300, 646, 2400, 644); ctx.lineTo(2400, 1500); ctx.lineTo(-400, 1500); ctx.closePath(); ctx.fill();
    ctx.fillStyle = '#D2AC80'; ctx.fillRect(-400, G4 - 30, 2800, 700);
    // yol: kapıdan denize inen açık şerit
    ctx.fillStyle = '#E2C8A0'; ctx.beginPath(); ctx.moveTo(240, G4 + 6); ctx.quadraticCurveTo(1100, G4 - 30, 1700, 660); ctx.lineTo(1780, 662); ctx.quadraticCurveTo(1200, G4 + 20, 470, G4 + 120); ctx.lineTo(180, G4 + 120); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = 'rgba(122,58,34,.35)'; ctx.lineWidth = 2.2; ctx.beginPath(); ctx.moveTo(-400, G4 - 30); ctx.lineTo(2400, G4 - 30); ctx.stroke();
    // çınar (uzak, sağ): rüzgârla salınır
    const gust = ramp(t, tD - .1, tD + .5, E.io2) * (1 - ramp(t, tD + 1.6, tD + 3.2, E.io2));
    ctx.save(); ctx.translate(1330, 780); ctx.rotate(gust * .035 * Math.sin(t * 5)); planeTree(ctx, 0, 0, 260, 7, { lw: 1.8 }); ctx.restore();
    // Lykeion duvarı ve kapısı (beyaz zemin dili: açık taş + sepya)
    ctx.fillStyle = ST.stone; ctx.fillRect(-400, 380, 920, G4 - 30 - 380 + 30); ctx.strokeStyle = ST.line; ctx.lineWidth = 2.6; ctx.strokeRect(-400, 380, 920, G4 - 380);
    ctx.strokeStyle = 'rgba(90,62,42,.28)'; ctx.lineWidth = 1.6; for (let r = 1; r < 6; r++) { const y = 380 + r * 77; ctx.beginPath(); ctx.moveTo(-400, y); ctx.lineTo(520, y); ctx.stroke(); } // P033 gibi yalnız yatay taş sıraları
    ctx.fillStyle = ST.roof; ctx.strokeStyle = ST.line; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.moveTo(-420, 382); ctx.lineTo(-400, 340); ctx.lineTo(520, 340); ctx.lineTo(546, 382); ctx.closePath(); ctx.fill(); ctx.stroke(); // stoanın damı (P033 gibi)
    // kapı açıklığı: içeride avlu (bir ton koyu kum, bir sütun), parlak ışık değil
    const { x0, x1, y0 } = DOOR, w = x1 - x0, h = G4 - y0;
    // kapının içi (P033 ile aynı): nişlerde yatık rulolar (paralel, birbirine geçmez)
    ctx.fillStyle = ST.inner; ctx.fillRect(x0, y0, w, h);
    for (let r = 0; r < 3; r++) { const y = y0 + 30 + r * 100; ctx.fillStyle = 'rgba(122,82,52,.28)'; ctx.fillRect(x0 + 12, y, w - 24, 60);
      for (let k = 0; k < 3; k++) { const yy = y + 50 - k * 15, xx = x0 + 22 + (k % 2) * 12; ctx.fillStyle = SK.papyrus; ctx.strokeStyle = SK.sepia; ctx.lineWidth = 1.6; ctx.beginPath(); ctx.roundRect(xx, yy - 6, w - 56, 12, 5); ctx.fill(); ctx.stroke();
        ctx.fillStyle = SK.papyrusD; ctx.fillRect(xx + 2, yy - 5, 7, 10); } }
    ctx.fillStyle = ST.stoneD; ctx.fillRect(x0 - 22, y0 - 30, w + 44, 30); ctx.strokeStyle = ST.line; ctx.lineWidth = 2.6; ctx.strokeRect(x0 - 22, y0 - 30, w + 44, 30); ctx.strokeRect(x0, y0, w, h);
    // kanat: içeri açık, P033'teki gibi açık kalır (rüzgâr yalnız yaprakları ve ağacı oynatır)
    ctx.fillStyle = '#6E331B'; ctx.fillRect(x0, y0, 32, h); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.2; ctx.strokeRect(x0, y0, 32, h);
    // Aristoteles: eşikten çıkar, sağa yürür; 'ikinci'de durur, başını geriye çevirir; 'istemiyorum'da yürür
    const back = t > tI - .05 && t < tIs + .35; // 'ikinci'de baş geriye (kente) döner, 'istemiyorum'da öne
    const f = walkerFig(yol(t), G4, S4, 1, { sty: STY_ARI, lk: LK_ARI, seed: 46, idle: .4, hold: null, // rulo torbada (tur 3: elde kalça hizasında yatay rulo yok)
     
      p: { headBack: back, headBackA: .16, neck: back ? .06 : 0, wind: gust * .6 } });
    f.extra = bag;
    // yakında ¾ baş (Atinalıların'dan sonra): geriye bakarken ayna (kapıya), sonra öne
    if (t > tAt - .1) f.head34 = (G, J) => G.at(J.neckT, J.headA, () => { if (back) G.g.scale(-1, 1); head34(G, { pal: PAL_ARI, blink: blinkAt(t, 46) }); });
    figure(ctx, f);
    // savrulan yapraklar ('dedi'den sonra, soldan sağa)
    if (gust > 0) { const r = rng(404); ctx.fillStyle = '#A9814F'; ctx.strokeStyle = 'rgba(90,62,42,.7)'; ctx.lineWidth = 1.4;
      for (let k = 0; k < 9; k++) { const r1 = r(), r2 = r(), r3 = r(), r4 = r(), t0 = tD + r1 * .8, u = (t - t0) / 2.4; if (u < 0 || u > 1) continue; const x = 300 + u * 1300 + r2 * 200, y = G4 - 20 - Math.sin(u * PI) * (60 + r3 * 120) + r4 * 40, a = u * 9 + k;
        ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.beginPath(); ctx.ellipse(0, 0, 9, 4.5, 0, 0, TAU); ctx.fill(); ctx.stroke(); ctx.restore(); } }
    duskLight(ctx);
  }, { mb: 4 });
})();
