// KACIS seti, SAHİP-1: P004. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Ortak yardımcılar: window.S1 (s1/atina.js).
'use strict';
(() => {
  // ══════════ P004 · geniş · A03 · Kırmızı figür Aristoteles kapıdan çıkar, omzunda torba, elinde rulo; geriye bakar (kapak A'nın sağ yarısı) ══════════
  //   plan başından: Lykeion kapısının eşiğinden çıkıp sağa, denize inen yola yürür (araclar/hareket)
  //   A03@dedi: ara eylem (başla 'ikinci' arası 5,3 sn idi): bir rüzgâr eser, arkasındaki kapı kanadı yavaşça kapanır, yapraklar yoldan savrulur
  //   A03@ikinci: durur, başını geriye (kente) çevirir
  //   A03@istemiyorum: yürümeye devam eder, baş öne döner
  // Hassasiyet: omuzda sopa yok (haç); torba omuzdan yumuşak bir iple kalçanın arkasına sarkar. Gece değil alacakaranlık (açık zemin); dışarısı parlak beyaz değil.
  const G4 = 842, S4 = 3.6, DOOR = { x0: 250, x1: 440, y0: 500 };
  const bag = (G, J) => { // omuz askılı torba (figür yereli): ip omuzdan çapraz kalçanın arkasına, torba arkada sarkar
    const R = q => rot(q, J.T);
    const a = R([2.2, -28.8]), b = R([-1.0, -15.0]), c = R([-6.8, -3.4]);
    G.part(x => { x.moveTo(a[0] - .8, a[1]); x.quadraticCurveTo(b[0] - .8, b[1], c[0] - .6, c[1]); x.lineTo(c[0] + .7, c[1] + .5); x.quadraticCurveTo(b[0] + .8, b[1] + .3, a[0] + .8, a[1] + .2); x.closePath(); }, { fill: '#C09A68', cutW: .3 });
    const sk = R([-9.6, -1.2]);
    G.part(x => spline(x, [[sk[0] - 2.2, sk[1] - 3.6], [sk[0] + 2.4, sk[1] - 3.4], [sk[0] + 3.6, sk[1] + .8], [sk[0] + 3.0, sk[1] + 5.2], [sk[0] - .2, sk[1] + 6.6], [sk[0] - 3.4, sk[1] + 5.0], [sk[0] - 4.0, sk[1] + .6]], true, .85), { fill: '#B08A5A', cutW: .3 });
    G.paint(x => { x.moveTo(sk[0] - 2.6, sk[1] - 1.6); x.quadraticCurveTo(sk[0], sk[1] - .6, sk[0] + 2.8, sk[1] - 1.5); }, SK.ink, .28, false);
  };
  S1.bag = bag;
  plan('P004', (ctx, st) => {
    const t = st.t, tD = Wd('A03', 'dedi'), tI = PE('P004', 0), tIs = PE('P004', 1);
    S1.camK(ctx, [[st.at, 780, 566, 1.0], [tI, 900, 562, 1.035], [st.end, 990, 560, 1.05]], t);
    // alacakaranlık göğü (açık: krem → sıcak kum), uzakta deniz ve Akropolis
    const sg = ctx.createLinearGradient(0, -200, 0, 640); sg.addColorStop(0, '#F2E3C6'); sg.addColorStop(1, '#E6C196'); ctx.fillStyle = sg; ctx.fillRect(-400, -400, 2800, 1040);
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
    ctx.strokeStyle = 'rgba(90,62,42,.28)'; ctx.lineWidth = 1.6; for (let r = 0; r < 9; r++) { const y = 380 + r * 51; ctx.beginPath(); ctx.moveTo(-400, y); ctx.lineTo(520, y); ctx.stroke(); for (let x = -400 + (r % 2) * 70; x < 520; x += 140) { ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y + 51); ctx.stroke(); } }
    ctx.fillStyle = ST.stoneD; ctx.fillRect(-420, 352, 960, 30); ctx.strokeStyle = ST.line; ctx.lineWidth = 2.6; ctx.strokeRect(-420, 352, 960, 30);
    // kapı açıklığı: içeride avlu (bir ton koyu kum, bir sütun), parlak ışık değil
    const { x0, x1, y0 } = DOOR, w = x1 - x0, h = G4 - y0;
    ctx.fillStyle = '#C9A57C'; ctx.fillRect(x0, y0, w, h); stoaColumn(ctx, x0 + w * .62, y0 + 40, G4, 34);
    ctx.fillStyle = ST.stoneD; ctx.fillRect(x0 - 22, y0 - 30, w + 44, 30); ctx.strokeStyle = ST.line; ctx.strokeRect(x0 - 22, y0 - 30, w + 44, 30); ctx.strokeRect(x0, y0, w, h);
    // kanat: menteşe solda; 'dedi'deki rüzgârla yavaşça kapanır (görünen genişlik artar)
    const cl = ramp(t, tD + .1, tD + 2.4, E.io2), pw = w * lerp(.22, .96, cl);
    ctx.fillStyle = '#8A5432'; ctx.fillRect(x0, y0, pw, h); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.2; ctx.strokeRect(x0, y0, pw, h);
    ctx.strokeStyle = 'rgba(14,9,7,.4)'; ctx.lineWidth = 1.4; for (let k = 1; k < 4; k++) { ctx.beginPath(); ctx.moveTo(x0 + pw * k / 4, y0 + 6); ctx.lineTo(x0 + pw * k / 4, G4 - 6); ctx.stroke(); }
    // Aristoteles: eşikten çıkar, sağa yürür; 'ikinci'de durur, başını geriye çevirir; 'istemiyorum'da yürür
    const yol = S1.once('P004' + st.at, () => S1.pinned(xx => yurur({ t0: st.at - 1.2, t1: st.end + 1, x0: xx, dir: 1, s: S4,
      go: t2 => 1 - ramp(t2, tI - .6, tI - .05, E.io2) + ramp(t2, tIs + .05, tIs + .7, E.io2) }), st.at, 345));
    const back = t > tI - .2 && t < tIs + .25;
    const f = walkerFig(yol(t), G4, S4, 1, { sty: STY_ARI, lk: LK_ARI, seed: 46, idle: .4, hold: { N: rollHold },
      p: { headBack: back, headBackA: .12, wind: gust * .6 } });
    f.preArm = bag;
    figure(ctx, f);
    // savrulan yapraklar ('dedi'den sonra, soldan sağa)
    if (gust > 0) { const r = rng(404); ctx.fillStyle = '#A9814F'; ctx.strokeStyle = 'rgba(90,62,42,.7)'; ctx.lineWidth = 1.4;
      for (let k = 0; k < 9; k++) { const r1 = r(), r2 = r(), r3 = r(), r4 = r(), t0 = tD + r1 * .8, u = (t - t0) / 2.4; if (u < 0 || u > 1) continue; const x = 300 + u * 1300 + r2 * 200, y = G4 - 20 - Math.sin(u * PI) * (60 + r3 * 120) + r4 * 40, a = u * 9 + k;
        ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.beginPath(); ctx.ellipse(0, 0, 9, 4.5, 0, 0, TAU); ctx.fill(); ctx.stroke(); ctx.restore(); } }
  }, { mb: 4 });
})();
