// LYKEION seti, SAHİP-1: P006, P008, P009, P010. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Ortak yardımcılar: window.S1 (s1/atina.js).
'use strict';
(() => {
  // ══════════ P006 · yakın · A05 · Aristoteles'in ¾ yüzü, gezinti yolunda durmuş; kuryenin bakışı ══════════
  //   plan başından: nefes, kumaş, stoanın duvarında çınar gölgesi kayar; kamera çok yavaş
  //   A05@kaçan: başını hafifçe kaldırır (bakış ufka)
  //   A05@bakıyorum: kamera yavaş yaklaşır
  plan('P006', (ctx, st) => {
    const t = st.t, tB = PE('P006', 0), tK = Wd('A05', 'kaçan');
    S1.camK(ctx, [[st.at, 930, 520, 1.0], [tB, 950, 500, 1.03], [st.end + .4, 990, 455, 1.16]], t);
    skyLight(ctx, 900);
    stoa(ctx, -700, 2700, 1020, 860, 150, 9);
    // çınar gölgesi: duvarda yavaş kayan yumuşak lekeler (yalnız mimarinin üstünde, figürün arkasında)
    ctx.save(); ctx.globalCompositeOperation = 'multiply'; const r = rng(66);
    for (let k = 0; k < 14; k++) { const x = -200 + r() * 2300 + Math.sin(t * .35 + k) * 40 + (t - st.at) * 14, y = 200 + r() * 700, rr = 60 + r() * 90;
      const g = ctx.createRadialGradient(x, y, 0, x, y, rr); g.addColorStop(0, 'rgba(150,110,70,.28)'); g.addColorStop(1, 'rgba(150,110,70,0)'); ctx.fillStyle = g; ctx.fillRect(x - rr, y - rr, rr * 2, rr * 2); }
    ctx.restore();
    ctx.fillStyle = '#D6B286'; ctx.fillRect(-400, 1020, 2800, 400);
    const s = 15, lift = ramp(t, tK - .1, tK + .7, E.io2);
    const f = { x: 880, y: 1090, s, dir: 1, sty: STY_ARI, lk: LK_ARI, seed: 48, idle: .35,
      p: { torso: -.02, neck: .02 - .05 * lift, head: .02 - .04 * lift, shN: .06, elN: .35, shF: -.04, elF: .3, handN: 'flat', handF: 'flat', mouthFlat: true },
      ik: { fN: [880 + 4 * s, 1090 + 44 * s, 0], fF: [880 - 4 * s, 1090 + 44 * s, 0] } };
    f.head34 = (G, J) => G.at(J.neckT, J.headA, () => head34(G, { pal: PAL_ARI, blink: blinkAt(t, 48) }));
    figure(ctx, f);
  }, { mb: 4 });

  // ══════════ P008 · geniş · B02 · Lykeion stoası, uzakta Akropolis (kapı G1) ══════════
  //   B02@likeyon: üç figür yürümeye başlar (sceneG, lib/ari.js; değiştirilmedi)
  // tur 3: lib/ari.js sceneG'nin kopyası; tek fark ortadaki öğrencinin rulosu: göğüs önünde dik (tur 4: S2K.chest tutuşu; omuz arkasında uzun nesne yok)
  plan('P008', (ctx, st) => {
    const t = st.t, P = { t0: st.at, t1: st.end }, tL = PE('P008', 0);
    baseT(ctx);
    const u = clamp((t - P.t0) / (P.t1 - P.t0));
    camAt(ctx, lerp(1090, 1150, E.sine(u)), lerp(600, 620, E.sine(u)), lerp(1.12, 1.2, E.sine(u)));
    skyLight(ctx, 760);
    const ridge = [[-300, 700], [200, 672], [700, 688], [1100, 660], [1500, 682], [1900, 656], [2300, 690]];
    ctx.fillStyle = '#DCC09A'; ctx.beginPath(); spline(ctx, ridge, false, .8); ctx.lineTo(2300, 800); ctx.lineTo(-300, 800); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = 'rgba(90,62,42,.3)'; ctx.lineWidth = 2; ctx.beginPath(); spline(ctx, ridge, false, .8); ctx.stroke();
    acropolis(ctx, 560, 722, 1.2);
    ctx.fillStyle = '#D9BC92'; ctx.fillRect(-400, 724, 2800, 200);
    ctx.strokeStyle = 'rgba(90,62,42,.35)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-400, 724); ctx.lineTo(2400, 724); ctx.stroke();
    for (const [x, h, sd] of [[900, 150, 3], [1000, 120, 4]]) planeTree(ctx, x, 736, h, sd, { lw: 1.6, crown: '#B99468', trunk: '#9A7050' });
    stoa(ctx, 1080, 2060, G_FL - 12, 290, 40, 10);
    ctx.fillStyle = '#D2AC80'; ctx.fillRect(-400, G_FL - 2, 2800, 600);
    ctx.fillStyle = '#E2C8A0'; ctx.beginPath(); ctx.moveTo(-400, G_FL + 40); ctx.quadraticCurveTo(900, G_FL + 10, 2400, G_FL + 20); ctx.lineTo(2400, G_FL + 120); ctx.quadraticCurveTo(900, G_FL + 150, -400, G_FL + 190); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = 'rgba(122,58,34,.4)'; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.moveTo(-400, G_FL - 2); ctx.lineTo(2400, G_FL - 2); ctx.stroke();
    const rs = rng(31); ctx.fillStyle = 'rgba(122,58,34,.2)'; for (let k = 0; k < 70; k++) { ctx.beginPath(); ctx.ellipse(-200 + rs() * 2400, G_FL + 30 + rs() * 320, 4 + rs() * 6, 2 + rs() * 2, 0, 0, TAU); ctx.fill(); }
    const s = 2.25, gy = G_FL - 12;
    [[lkOgr(1), 2, 1110, 0, .92, { head: .32, neck: .1 }], [LK_ARI, 0, 1450, 20, 1, { headBack: 1, headBackA: .1 }], [lkOgr(0), 1, 1300, 34, 1.04, { head: -.08 }]].forEach(([lk, i, x0, dy, k, pp]) => {
      const yk = S1.once('P008y' + i + st.at, () => yurur({ t0: P.t0 - 1 - i * .37, t1: P.t1 + 1, x0, dir: 1, s: s * k, go: t2 => ramp(t2, tL - .2 + i * .12, tL + .5 + i * .12, E.lin) }));
      figure(ctx, walkerFig(yk(t), gy + dy, s * k, 1, { sty: STY_ARI, lk, seed: 40 + i, idle: .5, hold: i === 1 ? { N: S1.rollUp } : null, p: i === 1 ? { ...pp, ...S1.chest } : pp }));
    });
  });

  // ══════════ P009 · orta · B03 · Yürüyerek ders (kapı O; derinlikli, geride olan basamakta) ══════════
  // lib/ari.js sceneO'nun kopyası; iki fark:
  //  - ikinci 'öğrencilere dönüş' sabit kaydırma (öğrencileriyle + 2,4 sn) yerine B03@Okulu kelimesine bağlandı (ara eylem: 'öğrencileriyle' → 'Peripatos' arası 5,3 sn idi);
  //  - 'anayasasını' jesti bu plandan çıktı (o sözcük P010'da; jest P010'daki ele taşındı).
  //   B03@öğrencileriyle: Aristoteles başını öğrencilere çevirir
  //   B03@Okulu: yine geriye, öğrencilere döner; konuşan el göğüs altında açılır
  //   B03@Peripatos: durur ve geri döner (ἀνακάμπτοντα); öğrenciler 0,2 / 0,4 sn arayla
  const OF = 975, OS = 5.5;
  function oPaths(P) {
    const tPe = PE('P009', 1), hz = HAREKET.yuruyus({ tip: 'surun' }).hiz * OS * 45 / 46;
    const D = [{ lk: LK_ARI, x: 790, ds: 0, seed: 41, ari: true, dy: 0, k: 1 }, { lk: lkOgr(0), x: 460, ds: .2, seed: 42, dy: 18, k: 1.04, look: { head: -.07 } }, { lk: lkOgr(1), x: 70, ds: .4, seed: 43, dy: -44, k: .92, look: { head: .34, neck: .12 } }];
    return D.map((d, i) => {
      const tStop = tPe - .75 + d.ds, tTurn = tPe + .3 + d.ds * .7, tGo = tPe + 1.1 + (.4 - d.ds) * 1.0, tb = P.t0 - 2 - i * .41;
      const y1 = yurur({ t0: tb, t1: tTurn, x0: d.x - hz * d.k * (P.t0 - tb), dir: 1, s: OS * d.k, go: t => 1 - ramp(t, tStop, tStop + .6, E.io2) });
      const y2 = yurur({ t0: tTurn, t1: P.t1 + 1, x0: y1(tTurn).x, dir: -1, s: OS * d.k, go: t => ramp(t, tGo, tGo + .6, E.io2) });
      return { ...d, i, tStop, tTurn, tGo, y1, y2 };
    });
  }
  plan('P009', (ctx, st) => {
    const t = st.t, P = { t0: st.at, t1: st.end }, tOg = PE('P009', 0), tOk = Wd('B03', 'okulu');
    const WS = S1.once('P009' + st.at, () => oPaths(P));
    const u = clamp((t - P.t0) / (P.t1 - P.t0));
    baseT(ctx); camAt(ctx, lerp(960, 990, E.sine(u)), lerp(560, 570, E.sine(u)), lerp(1.0, 1.05, E.sine(u)));
    skyLight(ctx, 960);
    ctx.fillStyle = '#DCC09A'; ctx.beginPath(); spline(ctx, [[-300, 700], [300, 676], [800, 690], [1300, 668], [1800, 684], [2300, 672]], false, .8); ctx.lineTo(2300, 900); ctx.lineTo(-300, 900); ctx.closePath(); ctx.fill();
    stoa(ctx, -300, 2300, OF - 84, 640, 84, 12);
    ctx.fillStyle = '#D6B286'; ctx.fillRect(-400, OF - 60, 2800, 600);
    ctx.strokeStyle = 'rgba(122,58,34,.45)'; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.moveTo(-400, OF - 60); ctx.lineTo(2400, OF - 60); ctx.stroke();
    ctx.fillStyle = 'rgba(122,58,34,.15)'; const rs = rng(17); for (let k = 0; k < 50; k++) { ctx.beginPath(); ctx.ellipse(-200 + rs() * 2400, OF + 10 + rs() * 200, 5 + rs() * 7, 2 + rs() * 2, 0, 0, TAU); ctx.fill(); }
    for (const w of WS.slice().sort((a, b) => a.dy - b.dy)) {
      const leg2 = t >= w.tTurn, sw = leg2 ? w.y2(t) : w.y1(t), dir = leg2 ? -1 : 1;
      const lookTurn = !leg2 && t > w.tStop + .35;
      const lookOg = w.ari && ((t > tOg - .1 && t < tOg + 1.4) || (t > tOk - .1 && t < tOk + 1.4));
      const talk = w.ari ? Math.max(0, Math.sin(t * 7.3) * Math.sin(t * 2.1)) * .25 : 0;
      const teach = w.ari ? (.5 + .5 * Math.sin(t * 1.7)) * clamp(sw.go) : 0;
      const ok = w.ari ? ramp(t, tOk, tOk + .4, E.io2) * (1 - ramp(t, tOk + 1.3, tOk + 1.8, E.io2)) * clamp(sw.go) : 0; // 'Okulu'nda el göğüs altında açılır (avuç aşağı, kimseye uzanmaz)
      const extra = w.ari ? { shN: .1 + .08 * teach + .12 * ok, elN: .85 + .15 * teach + .25 * ok, handN: 'flat' } : {};
      figure(ctx, walkerFig(sw, OF - 40 + w.dy, OS * w.k, dir, { sty: STY_ARI, lk: w.lk, seed: w.seed, idle: .4, hold: w.i === 1 ? { N: S1.rollUp } : null,
        p: { ...(lookTurn ? {} : (w.look || {})), headBack: lookTurn || lookOg, headBackA: .1, mouthOpen: talk, ...extra, ...(w.i === 1 ? S1.chest : {}) } }));
    }
  }, { mb: 4 });

  // ══════════ P010 · ayrıntı · B04 · Masada rulolar, her birinde bir şehir adı (Yunanca); el bir ruloyu yığına ekler ══════════
  //   plan başından: Aristoteles'in eli (kil ten, koyu himation yeni) bir ruloyu yığına koyar
  //   B04@yüz: rulolar çoğalır (yığına teker teker yenileri düşer)
  //   B04@anayasasını: yığın masayı doldurur; el geri gelir, en üste bir rulo daha koyar ve avucuyla yığına dokunur (P009'dan taşınan jest; göğüs hizasının altında)
  // Etiketler (sillybos) şehirlerin adı, aksansız büyük harf: ΑΘΗΝΑΙΩΝ (DL V.2, kaynak/diogenes_laertios_V_1-35_grc.txt satır 9), ΣΑΜΙΩΝ (Athenaios XV 696f, satır 25),
  //   ΘΗΒΑΙΩΝ (Diodoros XVIII.11, kaynak/diodoros_XVIII_8-10_grc.txt satır 38). DL V.27: Πολιτεῖαι πόλεων δυοῖν δεούσαιν ρξʼ (158 şehrin anayasası).
  const TB = { y0: 560, y1: 830, front: 830 }; // masa üstü (y0 arka kenar, y1 ön kenar)
  const RL = 280, RR = 24;
  const ROLLS = (() => { // [x, y (merkez), uzunluk, görünme sırası grubu: 0 baştan, 1 'yüz', 2 'anayasasını', 3 elin ilk koyduğu, 4 elin son koyduğu]
    const r = rng(1010), L = [];
    const row = (n, y, x0, dx, g) => { for (let i = 0; i < n; i++) L.push([x0 + i * dx + (r() - .5) * 24, y, RL * (.85 + r() * .25), g]); };
    row(3, 778, 720, 250, 0); row(2, 734, 840, 250, 0);
    L.push([960, 690, RL, 3]);
    row(4, 778, 470, 250, 1); row(3, 734, 590, 250, 1); row(2, 690, 720, 250, 1);
    row(3, 778, 70, 250, 2); row(2, 778, 1720, 250, 2); row(3, 734, 220, 250, 2); row(2, 734, 1590, 250, 2); row(3, 690, 360, 250, 2); row(2, 690, 1340, 250, 2); row(2, 646, 600, 250, 2); row(2, 646, 1100, 240, 2);
    L.push([960, 602, RL, 4]);
    return L;
  })();
  const TAGS = { 0: 'ΑΘΗΝΑΙΩΝ', 2: 'ΣΑΜΙΩΝ', 4: 'ΘΗΒΑΙΩΝ' };
  function roll(ctx, x, y, L, i) {
    ctx.save(); ctx.translate(x, y);
    ctx.fillStyle = SK.papyrus; ctx.strokeStyle = SK.sepia; ctx.lineWidth = 2.4;
    ctx.beginPath(); ctx.roundRect(-L / 2, -RR, L, RR * 2, RR * .5); ctx.fill(); ctx.stroke();
    ctx.fillStyle = 'rgba(160,130,80,.22)'; ctx.fillRect(-L / 2 + 6, RR * .25, L - 12, RR * .6);
    ctx.strokeStyle = 'rgba(74,48,32,.45)'; ctx.lineWidth = 1.4; ctx.beginPath(); ctx.moveTo(-L / 2 + 30 + (i % 3) * 20, -RR + 3); ctx.quadraticCurveTo(-L / 2 + 34 + (i % 3) * 20, 0, -L / 2 + 28 + (i % 3) * 20, RR - 3); ctx.stroke(); // yaprağın kenarı
    ctx.fillStyle = SK.papyrusD; ctx.beginPath(); ctx.ellipse(L / 2 - 4, 0, 8, RR - 2, 0, 0, TAU); ctx.fill(); ctx.strokeStyle = SK.sepia; ctx.stroke();
    ctx.strokeStyle = 'rgba(74,48,32,.5)'; ctx.beginPath(); ctx.ellipse(L / 2 - 4, 0, 4, RR * .55, 0, 0, TAU); ctx.stroke();
    ctx.restore();
  }
  function tag(ctx, x, y, s) { // sillybos: rulonun ucundan sarkan küçük parşömen etiket
    ctx.save(); ctx.translate(x, y); ctx.rotate(.05);
    ctx.strokeStyle = SK.sepia; ctx.lineWidth = 1.6; ctx.beginPath(); ctx.moveTo(0, -18); ctx.quadraticCurveTo(-6, -4, -4, 6); ctx.stroke();
    const w = GLW(s, 19) + 26; ctx.fillStyle = '#F4E6C4'; ctx.beginPath(); ctx.roundRect(-w / 2, 6, w, 34, 4); ctx.fill(); ctx.stroke();
    dipinto(ctx, s, 0, 23, 19, { col: 'rgba(58,36,22,.9)', w: .11, seed: s.length });
    ctx.restore();
  }
  const GLW = (s, h, ls = .22) => [...s].reduce((a, c) => a + ((DIP[c] || DIP[' '])[0] + ls) * h, 0) - ls * h;
  plan('P010', (ctx, st) => {
    const t = st.t, tY = PE('P010', 0), tAn = PE('P010', 1), tD = Se('B04');
    S1.camK(ctx, [[st.at, 1000, 660, 1.3], [tY, 980, 656, 1.24], [tAn + .3, 960, 640, 1.05], [st.end + .4, 960, 632, 1.0]], t);
    lightGround(ctx, { x: 960, y: 380, r: 1200 });
    stoaColumn(ctx, 160, 40, 600, 150); stoaColumn(ctx, 1780, 40, 600, 150);
    ctx.fillStyle = 'rgba(122,82,52,.1)'; ctx.fillRect(-400, 420, 2800, 160);
    // masa
    ctx.fillStyle = '#A26A3C'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 3;
    ctx.beginPath(); ctx.moveTo(-200, TB.y1); ctx.lineTo(-120, TB.y0); ctx.lineTo(2040, TB.y0); ctx.lineTo(2120, TB.y1); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.strokeStyle = 'rgba(70,40,20,.25)'; ctx.lineWidth = 2; for (let k = 1; k < 6; k++) { const y = lerp(TB.y0, TB.y1, k / 6); ctx.beginPath(); ctx.moveTo(-200, y); ctx.lineTo(2120, y + 4 * Math.sin(k)); ctx.stroke(); }
    ctx.fillStyle = '#7A4A2C'; ctx.fillRect(-200, TB.y1, 2320, 70); ctx.strokeStyle = SK.ink; ctx.lineWidth = 3; ctx.strokeRect(-200, TB.y1, 2320, 70);
    ctx.fillStyle = '#D2AC80'; ctx.fillRect(-400, TB.y1 + 70, 2800, 500); // zemin
    ctx.fillStyle = '#6A3E24'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 3; for (const lx of [-60, 1960]) { ctx.fillRect(lx, TB.y1 + 70, 60, 300); ctx.strokeRect(lx, TB.y1 + 70, 60, 300); }
    // rulolar: arkadan öne (y küçükten büyüğe) çizilir; gruba göre düşerek belirir
    const hold = ramp(t, st.at - .2, st.at + .55, E.io2), rel = ramp(t, st.at + .55, st.at + 1.0, E.io2); // elin ilk rulosu
    const hold2 = ramp(t, tAn + .05, tAn + .55, E.io2), rel2 = ramp(t, tAn + .6, tD - .05, E.io2);
    const appear = (i, g) => {
      if (g === 0) return 1;
      if (g === 1) return ramp(t, tY + (i % 9) * .1, tY + (i % 9) * .1 + .25, E.out3);
      if (g === 2) return ramp(t, tAn - .1 + (i % 16) * .055, tAn - .1 + (i % 16) * .055 + .22, E.out3);
      return 0;
    };
    const order = ROLLS.map((q, i) => [q, i]).sort((a, b) => a[0][1] - b[0][1]);
    const handRolls = [];
    for (const [[x, y, L, g], i] of order) {
      if (g === 3 || g === 4) { handRolls.push([x, y, L, g, i]); continue; }
      const a = appear(i, g); if (a <= 0) continue;
      ctx.save(); ctx.globalAlpha *= clamp(a * 3); roll(ctx, x, y - (1 - a) * 70, L, i); ctx.restore();
    }
    // elin koyduğu rulolar (el tutarken yukarıdan iner) + el (yen: Aristoteles'in himationu)
    for (const [x, y, L, g, i] of handRolls) {
      const h = g === 3 ? hold : hold2; if (h <= 0) continue;
      const ry = lerp(y - 260, y, h); roll(ctx, x, ry, L, i);
    }
    // etiketler (öndeki sıranın uçlarında)
    order.forEach(([[x, y, L, g], i]) => { if (TAGS[i] && appear(i, g) > .9) tag(ctx, x + L / 2 - 30, y + RR - 2, TAGS[i]); });
    // el: sağdan, rulonun ucunu yandan kavrar (kuryenin eliyle aynı tutuş: avuç silindirin arkasında, dört parmak önünde); yen Aristoteles'in himationu
    const handAt = (h, r, q) => { if (h <= 0 || r >= 1) return; const k = E.io2(r), [x, y, L] = q, ry = lerp(y - 260, y, h), ex = x + L / 2 - 14;
      S1.hand(ctx, ex + 40 * k, ry - 30 * .62 - 200 * k, PI, .62, { sl: '#5E2C18', sld: '#3E1C10', foldCol: 'rgba(219,134,85,.35)' }); };
    handAt(hold, rel, ROLLS.find(q => q[3] === 3));
    handAt(hold2, rel2, ROLLS.find(q => q[3] === 4));
  }, { mb: 4 });
})();
