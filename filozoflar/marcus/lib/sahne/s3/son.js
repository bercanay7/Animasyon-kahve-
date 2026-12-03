// SON seti, SAHİP-3: P073, P074, P075, P076. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. SAHİP-3 ortakları: window.s3m (atina.js); III.14 papirüsü: window.s3m_papyrus314 (defter.js).
// P073 bugün: kart, ekran, telefon, logo, paylaşım imgesi YOK; kitap kapağı görünmez (telifli kapak yok). Mektuplar açılmaz.
// P076 bitiş ekranı: son 20 sn orta-sağ ve üst boş (düz duvar); içerik sol altta; alt bantta (y > 880) yazı yok.
'use strict';
(() => {
  const O = new Proxy({}, { get: (_, k) => window.s3m[k] });
  const F = MAR.FR, STY = MAR.STY_FR;
  // ── P073: açık kitap (yukarıdan), okurun eli sayfayı çevirir ──
  const BK = { x: 960, y: 560, w: 520, h: 700 }; // sırt ortası, sayfa boyu
  const tableLight = ctx => { MAR.brushRect(ctx, -400, -300, 2800, 1700, '#B8956A', 731, { dens: .5 }); const r = rng(73); ctx.strokeStyle = 'rgba(110,76,42,.22)'; ctx.lineWidth = 3; for (let i = 0; i < 30; i++) { const y = -250 + i * 46 + r() * 10; ctx.beginPath(); ctx.moveTo(-400, y); ctx.bezierCurveTo(300, y + 16, 1100, y - 14, 2400, y + 6); ctx.stroke(); } };
  // sayfa içeriği: basılı satırlar (ince koyu çubuklar) → 'bize'de papirüs harflerine döner (morph 0..1)
  const pageText = (ctx, x0, y0, w, h, side, morph, seed) => {
    const n = 22, lh = (h - 120) / n;
    if (morph < 1) { ctx.save(); ctx.globalAlpha *= 1 - morph; ctx.fillStyle = 'rgba(30,24,20,.72)'; for (let j = 0; j < n; j++) ctx.fillRect(x0 + 50, y0 + 60 + j * lh, (w - 100) * (j % 7 === 6 ? .55 : 1), 5); ctx.restore(); }
    if (morph > 0) { ctx.save(); ctx.globalAlpha *= morph;
      const g = ctx.createLinearGradient(x0, 0, x0 + w, 0); g.addColorStop(0, 'rgba(226,204,150,.0)'); g.addColorStop(.5, 'rgba(226,204,150,.55)'); g.addColorStop(1, 'rgba(226,204,150,.0)'); ctx.fillStyle = g; ctx.fillRect(x0, y0, w, h);
      const r = rng(seed); ctx.lineWidth = 1.5; for (let i = 0; i < 40; i++) { const y = y0 + r() * h; ctx.strokeStyle = `rgba(150,120,70,${(.12 + r() * .1).toFixed(3)})`; ctx.beginPath(); ctx.moveTo(x0, y); ctx.lineTo(x0 + w, y + (r() - .5) * 3); ctx.stroke(); }
      const src = side > 0 ? window.s3m_LINES314 || [] : MAR.MY_OLD[0].slice(0, 8);
      src.concat(MAR.MY_OLD[1].slice(0, 12 - src.length)).forEach((s, j) => dipinto(ctx, s, x0 + 46, y0 + 70 + j * lh * 1.8, 14, { col: 'rgba(42,26,16,.85)', align: 'left', w: .09, ls: .22, seed: seed + j }));
      ctx.restore(); }
  };
  const book = (ctx, t, turn, morph) => {
    const { x, y, w, h } = BK, y0 = y - h / 2;
    ctx.fillStyle = 'rgba(50,30,14,.3)'; ctx.fillRect(x - w - 6, y0 + 16, 2 * w + 30, h); // gölge
    ctx.fillStyle = '#D8CBB0'; ctx.fillRect(x - w - 8, y0 - 6, 2 * w + 16, h + 12); // sayfa kenarları (kapak görünmez)
    ctx.fillStyle = '#F2EADB'; ctx.fillRect(x - w, y0, w, h); ctx.fillRect(x, y0, w, h);
    const g = ctx.createLinearGradient(x - 60, 0, x + 60, 0); g.addColorStop(0, 'rgba(120,96,64,0)'); g.addColorStop(.5, 'rgba(120,96,64,.35)'); g.addColorStop(1, 'rgba(120,96,64,0)'); ctx.fillStyle = g; ctx.fillRect(x - 60, y0, 120, h);
    pageText(ctx, x - w, y0, w, h, -1, turn >= 1 ? morph : 0, 741);
    pageText(ctx, x, y0, w, h, 1, turn >= 1 ? morph : 0, 751);
    // çevrilen yaprak: sağdan sola (genişlik kosinüsle), arka yüzü hafif koyu
    if (turn > 0 && turn < 1) { const c = Math.cos(PI * turn), pw = w * c;
      ctx.fillStyle = c > 0 ? '#F2EADB' : '#E4D8C2'; ctx.fillRect(Math.min(x, x + pw), y0 - 4, Math.abs(pw), h + 8); ctx.strokeStyle = 'rgba(110,90,60,.5)'; ctx.lineWidth = 2; ctx.strokeRect(Math.min(x, x + pw), y0 - 4, Math.abs(pw), h + 8);
      if (c > 0) { ctx.save(); ctx.beginPath(); ctx.rect(x, y0, pw, h); ctx.clip(); ctx.translate(x, 0); ctx.scale(c, 1); ctx.translate(-x, 0); pageText(ctx, x, y0, w, h, 1, 0, 761); ctx.restore(); } }
  };
  // okurun eli (siluet, sağ alttan): sayfanın köşesini tutar ve sola götürür
  const readerHand = (ctx, p, turn) => { const K = 1.5;
    const { x, y, w, h } = BK, cx = x + w * Math.cos(PI * turn) - 10, cy = y + h / 2 - 40 - 30 * Math.sin(PI * turn);
    const to = lerp2([1800, 1300], [cx + 30, cy + 10], p), from = [lerp(1700, cx + 500, .5), 1400];
    ctx.save(); ctx.lineCap = 'round'; ctx.strokeStyle = '#120C09'; ctx.lineWidth = 92 * K; ctx.beginPath(); ctx.moveTo(...from); ctx.lineTo(to[0] + 50 * K, to[1] + 40 * K); ctx.stroke(); ctx.strokeStyle = '#3A3A44'; ctx.lineWidth = 86 * K; ctx.stroke(); ctx.restore(); // yen (bugünün kazağı, koyu)
    ctx.save(); ctx.translate(...to); ctx.rotate(-.7); ctx.scale(K, K); ctx.fillStyle = STY.fill; ctx.strokeStyle = '#120C09'; ctx.lineWidth = 2;
    ctx.beginPath(); spline(ctx, [[-50, -30], [-6, -36], [30, -30], [52, -16], [44, -4], [20, -8], [34, 8], [24, 30], [-10, 34], [-50, 28]], true, .8); ctx.fill(); ctx.stroke(); ctx.restore();
  };
  // P073 · orta · G09 · Bugün: açık kitap, okurun eli (siluet) sayfayı çevirir; sayfanın altında papirüs dokusu belirir
  //   İlk saniyeden pencere ışığı sayfada, el kadraja girer. G09@yazılmamış: sayfa çevrilir.
  //   G09@bize: basılı satırlar papirüs harflerine döner, okurun gölgesi (baş ve omuz) sayfaya düşer.
  plan('P073', (ctx, st) => {
    const t = st.t, tY = PE('P073', 0), tB = PE('P073', 1);
    const hand = ramp(t, st.at, tY - .1, E.io2) * (1 - ramp(t, tY + 1.2, tY + 2, E.io2)), turn = ramp(t, tY, tY + 1.1, E.io2);
    const morph = ramp(t, tB - .1, tB + 1.4, E.io2), shade = ramp(t, tB - .3, tB + 1, E.io2);
    baseT(ctx); camAt(ctx, lerp(980, 960, E.sine(st.p)), lerp(560, 540, E.sine(st.p)), lerp(1.12, 1.2, E.sine(st.p)));
    tableLight(ctx);
    O.warm(ctx, 700, 300, 1000, .5);
    book(ctx, t, turn, morph);
    // okurun gölgesi: üstten baş-omuz yumuşak siluet, sayfaya iner
    if (shade > 0) { ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.globalAlpha = .3 * shade; ctx.filter = `blur(${30 * RS}px)`; ctx.fillStyle = '#5A4A3C';
      const sy = lerp(-260, 120, E.out3(shade)); ctx.beginPath(); ctx.ellipse(1080, sy, 120, 140, 0, 0, TAU); ctx.fill(); ctx.beginPath(); ctx.ellipse(1080, sy + 300, 360, 180, 0, PI, TAU); ctx.fill(); ctx.restore(); }
    if (hand > 0) readerHand(ctx, hand, turn);
  });

  // ── P074: iç içe: mangalda mühürlü demet ve çadırda sarılı defter; aynı kandil ışığı ──
  const deskRoll = (ctx, t, o = {}) => {
    MAR.tentInterior(ctx, t, { FL: 900, eave: 120, gust: o.gust || 0 });
    MAR.deskSide(ctx, 560, 1420, 640, 260);
    MAR.rollSide(ctx, 900, 616, 300, 24, -.03, '#DCC28C');
    ctx.strokeStyle = '#6A2E1E'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(860, 590); ctx.quadraticCurveTo(866, 616, 858, 640); ctx.stroke();
    O.warm(ctx, 1220, 520, 900, .55);
    MAR.oilLamp(ctx, 1200, 610, 1.7, t, { br: 1, gust: o.gust || 0, R: 280 });
  };
  // P074 · yakın · G10 · İç içe geçiş: mangalda mühürlü demet ve çadırda sarılı defter, aynı kandil ışığı (ikisi de açılmaz)
  //   G10@yok: mangalda demet (alev yok, kor). (ara) 'etmek'te kamera demete iter. G10@defteri: sıva geçişiyle masadaki sarılı defter (iç içe).
  //   G10@korumak: kandil alevi bir elle örtülür gibi eğilip titrer, sonra durulur.
  plan('P074', (ctx, st) => {
    const t = st.t, tY = PE('P074', 0), tD = PE('P074', 1), tK = PE('P074', 2);
    const mix = ramp(t, tD - .5, tD + .9, E.lin), gust = ramp(t, tK - .1, tK + .3, E.io2) * (1 - ramp(t, tK + .6, tK + 1.6, E.io2));
    const A = c => { baseT(c); camAt(c, 1000, lerp(600, 590, ramp(t, st.at, tD, E.sine)), lerp(1.35, 1.6, ramp(t, tY - .3, tD, E.io2))); MAR.mangal(c, t, { heat: .55 + .1 * Math.sin(t * 1.3), smoke: .25, fire: 0, char: 0 });
      MAR.stool(c, 1470, 820, 120, 150); O.lamp(c, 1450, 652, 1.3, t, 1, { R: 220 }); };
    const B = c => { baseT(c); camAt(c, lerp(980, 1040, ramp(t, tD, st.end, E.sine)), lerp(600, 580, ramp(t, tD, st.end, E.sine)), lerp(1.5, 1.6, ramp(t, tD, st.end, E.sine))); deskRoll(c, t, { gust: gust * 1.6 * (1 + .3 * Math.sin(t * 17)) }); };
    if (mix <= 0) A(ctx); else if (mix >= 1) B(ctx); else MAR.plasterWipe(ctx, A, B, mix, .55, .55);
  });

  // P075 · ayrıntı · G11 · Defter yakın: papirüs açık, kalem bırakılmış (son soru)
  //   İlk saniyeden kandil ışığı papirüste kıpırdar; bırakılmış kalem yavaşça yuvarlanır. G11@herkes: ışık papirüsün dışına taşar (masa ve kadraj aydınlanır).
  //   G11@yazar: kalem durur (yuvarlanması biter); soru açık.
  plan('P075', (ctx, st) => {
    const t = st.t, tH = PE('P075', 0), tYz = PE('P075', 1);
    const spill = ramp(t, tH - .2, tH + 1.6, E.io2), stop = ramp(t, st.at, tYz + .2, E.out3);
    const cc = MAR.myPl(700, 190); baseT(ctx); camAt(ctx, cc[0] + lerp(-20, 20, E.sine(st.p)), cc[1] + 10, lerp(1.6, 1.7, E.sine(st.p)));
    window.s3m_papyrus314(ctx, [1, 1, 1, 1], 0);
    // bırakılmış kamış kalem (papirüsün üstünde, eğik); 'yazar'a kadar hafifçe yuvarlanır, sonra durur
    const pc = MAR.myPl(780, 330), ang = -.35 + .12 * stop, dx = 46 * stop;
    ctx.save(); ctx.translate(pc[0] + dx, pc[1] + dx * .2); ctx.rotate(ang); ctx.lineCap = 'round';
    ctx.fillStyle = 'rgba(70,46,24,.3)'; ctx.fillRect(-150, 8, 300, 6);
    ctx.strokeStyle = '#7A5A34'; ctx.lineWidth = 8; ctx.beginPath(); ctx.moveTo(-150, 0); ctx.lineTo(140, 0); ctx.stroke();
    ctx.strokeStyle = '#4A3420'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(140, 0); ctx.lineTo(162, 0); ctx.stroke();
    ctx.strokeStyle = 'rgba(60,40,20,.8)'; ctx.lineWidth = 2; for (const u of [-60, 50]) { ctx.beginPath(); ctx.moveTo(u, -4); ctx.lineTo(u + 1, 4); ctx.stroke(); }
    ctx.restore();
    const lp = MAR.myPl(1180, -60);
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, lp[0] - 60, lp[1] + 120, lerp(700, 1900, spill), `rgba(255,214,150,${(.7 + .25 * spill).toFixed(3)})`); ctx.restore();
    if (spill > 0) { ctx.save(); ctx.globalCompositeOperation = 'screen'; glow(ctx, lp[0] - 200, lp[1] + 260, lerp(300, 1500, spill), `rgba(255,226,170,${(.22 * spill).toFixed(3)})`); ctx.restore(); }
    MAR.oilLamp(ctx, lp[0] - 40, lp[1] - 10, 1.4, t, { br: 1, R: lerp(300, 520, spill) });
  });

  // ── P076: bitiş ──
  const ATH_S = { x0: 260, y0: 300, x1: 1020, y1: 760 };
  // P076 · geniş · G12 · Bitiş: Atina panosu silik, ortada sönen kandil; son 20 sn bitiş ekranı
  //   İlk saniyeden kandil alevi ve panodaki bulutlar kıpırdar. (ara) 'kürsü'de kamera panoya yaklaşır.
  //   G12@Aristoteles: panoda yürüyen hoca ve öğrenciler geçer (döngü). G12@ekranda: kamera geri çekilip sağa kayar; içerik sol alta,
  //   orta-sağ ve üst düz duvar (bitiş ekranı öğeleri için boş). Kandil son saniyelere doğru söner, ince duman.
  plan('P076', (ctx, st) => {
    const t = st.t, tA = PE('P076', 0), tE = PE('P076', 1), tK = Wd('G12', 'kürsü');
    const near = ramp(t, tK - .3, tA + .2, E.io2) * (1 - ramp(t, tE - .4, tE + 1.6, E.io2)), endK = ramp(t, tE - .4, tE + 1.6, E.io2);
    baseT(ctx);
    camAt(ctx, lerp(lerp(700, 640, near), 1190, endK), lerp(lerp(560, 540, near), 470, endK), lerp(lerp(1.0, 1.35, near), 1.05, endK));
    // düz sıva duvar (bitiş ekranı alanları sakin: pano, çizgi, vista yok), siyah dado, zemin
    MAR.brushRect(ctx, -600, -600, 3400, 1500, '#E2CFA8', 761, { dens: .3 });
    MAR.brushRect(ctx, -600, 900, 3400, 120, F.black, 762, { dens: .5 }); MAR.brushLine(ctx, [-600, 906], [2800, 906], F.ochre, 4, 763);
    MAR.brushRect(ctx, -600, 1020, 3400, 600, F.floor, 764, { dens: .4 });
    // silik Atina panosu: yürüyen hoca 'Aristoteles'te girer ve döngüyle geçer
    const walkT = t - (tA - 1.2), wx = walkT > 0 ? ATH_S.x0 - 140 + ((walkT * 26) % (ATH_S.x1 - ATH_S.x0 + 300)) : -9999;
    ctx.save(); ctx.translate(ATH_S.x0, ATH_S.y0); ctx.scale((ATH_S.x1 - ATH_S.x0) / 1780, (ATH_S.y1 - ATH_S.y0) / 950); ctx.translate(-70, -50);
    O.athens(ctx, t, { fade: .45, surround: 'rgba(0,0,0,0)', walkers: (c, sy) => { if (walkT > 0) O.peripatos(c, (wx - ATH_S.x0) * 1780 / (ATH_S.x1 - ATH_S.x0) + 70, sy, 2.0, t); } });
    ctx.restore();
    // raf (kandil sekisi) ve sönen kandil: panonun altında ortada
    MAR.brushRect(ctx, 480, 820, 320, 22, '#6A5440', 765, { strokes: false });
    const k = 1 - ramp(t, tE + 2, st.end - 1.5, E.lin) * .9 - ramp(t, st.end - 3, st.end - .4, E.lin) * .1;
    O.warm(ctx, 700, 760, 700, .25 + .25 * k);
    O.lamp(ctx, 600, 818, 1.5, t, k, { R: 200, small: true });
  }, { tr: { type: 'fade', dur: .8, end: true } });
})();
