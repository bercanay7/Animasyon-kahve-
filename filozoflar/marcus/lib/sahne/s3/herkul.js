// HERKUL seti, SAHİP-3: P063. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. SAHİP-3 ortakları: window.s3m (atina.js).
// Gladyatör filmi çağrışımı yok: ARENA YOK (saray salonu, fresk duvar), kılıç yok, lobut omuza yaslı (kalkık değil).
// Commodus: sakalsız genç, kısa düz saç; aslan postu omuzda, pençeler göğüste düğümlü, lobut sağ elde (Capitolium büstünün kompozisyonu; kendi çizimimiz).
// Altın yalnız bu sette (kaide, post) ve Dio'nun "altın → pas" anında. Takvim levhası okunaksız (harf benzeri fırça izleri; okunur kelime yok).
'use strict';
(() => {
  const O = new Proxy({}, { get: (_, k) => window.s3m[k] });
  const F = MAR.FR, FLH = 900, BASE = { x: 700, w: 420, top: 690 }, CAL = { x: 1260, y: 230, w: 470, h: 520 };
  const GOLD = '#E3AE3C', GOLD_D = '#B07E22', GOLD_L = '#F2CC6A', PELT = '#B98A44', PELT_D = '#8A6430';
  const hall = ctx => { O.room(ctx, 'S3HER', { dado: 790, base: FLH, top: 100, mod: [['red', 470], ['vista', 130], ['ochre', 300], ['vista', 130]], phase: -40, seed: 9 }); O.warm(ctx, 900, 520, 1100, .35); };
  // altın kaide: basamaklı, ön yüzde tek ince okra çerçeve (yazı yok)
  const plinth = (ctx, t, glint) => {
    const { x, w, top } = BASE;
    ctx.fillStyle = 'rgba(60,30,10,.25)'; ctx.beginPath(); ctx.ellipse(x, FLH + 6, w * .62, 18, 0, 0, TAU); ctx.fill();
    const g = ctx.createLinearGradient(x - w / 2, 0, x + w / 2, 0); g.addColorStop(0, GOLD_D); g.addColorStop(.45, GOLD); g.addColorStop(1, GOLD_D);
    ctx.fillStyle = g; ctx.fillRect(x - w / 2 - 30, FLH - 40, w + 60, 40); ctx.fillRect(x - w / 2, top, w, FLH - 40 - top); ctx.fillRect(x - w / 2 - 20, top - 24, w + 40, 26);
    ctx.strokeStyle = GOLD_D; ctx.lineWidth = 4; ctx.strokeRect(x - w / 2 + 26, top + 22, w - 52, FLH - 40 - top - 44);
    // parıltı: kaidenin kenarında yavaş kayan açık şerit (yuvarlak ışık/hale değil)
    const u = (t * .12 + glint) % 1; ctx.save(); ctx.beginPath(); ctx.rect(x - w / 2, top - 24, w, FLH - top); ctx.clip();
    ctx.fillStyle = 'rgba(255,238,180,.35)'; ctx.beginPath(); const sx = x - w / 2 - 80 + u * (w + 160); ctx.moveTo(sx, top - 30); ctx.lineTo(sx + 40, top - 30); ctx.lineTo(sx - 60, FLH); ctx.lineTo(sx - 100, FLH); ctx.closePath(); ctx.fill(); ctx.restore();
  };
  // takvim levhası: mermer, 12 satır; her satır kısa okunaksız ad. swap 0..1: satırlar sırayla silinip yeni adla yazılır
  const calendar = (ctx, t, swap) => {
    const { x, y, w, h } = CAL;
    MAR.brushRect(ctx, x, y, w, h, '#E9E0CC', 631, { dens: .3 });
    MAR.frameLines(ctx, x, y, w, h, 14, F.redD, 3, 632); MAR.frameLines(ctx, x, y, w, h, 24, F.ochreD, 2, 633);
    for (let i = 0; i < 12; i++) {
      const yy = y + 62 + i * 36, u = clamp(swap * 13 - i);
      if (u < .5) O.glyphRow(ctx, x + 60, yy, 13, 7 + (i * 5) % 4, 700 + i, `rgba(90,30,20,${(.75 * (1 - u * 2)).toFixed(3)})`, 1, .13);
      else O.glyphRow(ctx, x + 60, yy, 13, 10 + (i * 3) % 5, 760 + i, 'rgba(120,80,10,.85)', (u - .5) * 2, .13); // yeni adlar (unvanlar): daha uzun, altın-kahve
    }
  };
  // Commodus Herkül kılığında, kaidede: dir 1; pelt 0..1 post omza iner; lobut sağ elde, omza yaslı
  const commodus = (ctx, t, pelt, o = {}) => {
    const s = 4.8, x = BASE.x - 10, y = BASE.top - 26;
    const f = O.stand(x, y, s, 1, { ...O.LK_COM, garment: 'short', khiton: { col: '#4A2E22', edge: 1.1 }, himation: false, noBelt: true }, 641, { torso: -.02, neck: -.03, head: -.04 + (o.head || 0), handN: 'fist', handF: 'fist' }, { idle: .3 });
    O.hands(ctx, f, O.sh(6, 14), [2, 8]);
    const { J, M } = joints(ctx, f), P = q => jointPt(ctx, M, q), sh = P(J.shoulder), nk = P(J.neckB), hip = P(J.hip), hN = f.ik.hN;
    const dy = (1 - E.out3(clamp(pelt))) * -140, pa = clamp(pelt * 3);
    // post sırtta (figürün arkasında): boyundan uyluğa
    if (pelt > 0) { ctx.save(); ctx.translate(0, dy); ctx.globalAlpha *= pa; ctx.fillStyle = PELT; ctx.strokeStyle = '#2A1810'; ctx.lineWidth = 3;
      ctx.beginPath(); ctx.moveTo(nk[0] + 1 * s, nk[1] - 1 * s); ctx.quadraticCurveTo(nk[0] - 6 * s, nk[1] + 2 * s, hip[0] - 7 * s, hip[1] - 4 * s); ctx.quadraticCurveTo(hip[0] - 9 * s, hip[1] + 10 * s, hip[0] - 6 * s, hip[1] + 17 * s);
      for (let i = 0; i < 5; i++) ctx.lineTo(hip[0] - 6 * s + i * 1.6 * s, hip[1] + (i % 2 ? 15 : 17.5) * s); // saçaklı alt kenar (kürk)
      ctx.quadraticCurveTo(hip[0] + 1 * s, hip[1] + 4 * s, sh[0] - 1 * s, sh[1] + 4 * s); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.restore(); }
    figure(ctx, f);
    // lobut: sağ elde, üst ucu omza yaslı (dik ve geriye yatık; kalkık değil, vurma duruşu yok)
    const cA = [hN[0] + 2 * s, hN[1] + 8 * s], cB = [sh[0] - 8 * s, sh[1] - 11 * s];
    ctx.save(); ctx.lineCap = 'round'; ctx.strokeStyle = '#2A1810'; ctx.lineWidth = 3.4 * s; ctx.beginPath(); ctx.moveTo(...cA); ctx.lineTo(...cB); ctx.stroke();
    ctx.strokeStyle = '#6A4428'; ctx.lineWidth = 2.6 * s; ctx.beginPath(); ctx.moveTo(...cA); ctx.lineTo(...cB); ctx.stroke();
    ctx.fillStyle = '#4A2E1C'; for (let i = 1; i < 6; i++) { const q = lerp2(cA, cB, i / 6); ctx.beginPath(); ctx.ellipse(q[0] + (i % 2 ? 1.2 : -1.2) * s, q[1], .8 * s, .6 * s, 0, 0, TAU); ctx.fill(); }
    ctx.fillStyle = '#6A4428'; ctx.strokeStyle = '#2A1810'; ctx.lineWidth = 3; ctx.beginPath(); ctx.ellipse(cB[0], cB[1], 2.2 * s, 2.6 * s, .2, 0, TAU); ctx.fill(); ctx.stroke(); ctx.restore();
    if (pelt <= 0) return;
    // başlık: aslan başı derisi başın üstünde (Capitolium büstü): saçın biraz dışında yele kenarı, alında burun, küçük kulaklar; göz kısık
    ctx.save(); ctx.translate(0, dy); ctx.globalAlpha *= pa;
    const H = q => headPt(ctx, J, M, q, 1);
    const cap = [[6.6, -9.0], [7.4, -10.4], [6.2, -13.0], [3.0, -15.2], [-1.4, -15.8], [-5.6, -14.4], [-8.2, -11.2], [-9.0, -6.8], [-9.6, -2.0], [-8.6, 2.6], [-6.4, 5.4], [-4.4, 3.0], [-4.6, -2.8], [-3.0, -7.4], [.4, -9.0], [3.8, -8.8]].map(H);
    ctx.fillStyle = PELT; ctx.strokeStyle = '#2A1810'; ctx.lineWidth = 3; ctx.beginPath(); spline(ctx, cap, true, .8); ctx.fill(); ctx.stroke();
    ctx.fillStyle = PELT_D; ctx.beginPath(); spline(ctx, [[-4.6, -3.2], [-8.6, -5], [-9.4, 0], [-7.6, 4.6], [-5.6, 4.4], [-4.8, 1.2]].map(H), true, .8); ctx.fill(); // yele (ense)
    ctx.beginPath(); ctx.ellipse(...H([-2.2, -15.2]), 1.3 * s, 1.0 * s, 0, 0, TAU); ctx.fill(); ctx.stroke(); // kulak
    ctx.fillStyle = '#7A5428'; ctx.beginPath(); spline(ctx, [[5.4, -9.0], [7.8, -9.4], [8.6, -10.6], [7.4, -11.8], [5.0, -11.6]].map(H), true, .8); ctx.fill(); // burun
    ctx.strokeStyle = '#2A1810'; ctx.lineWidth = 2.4; ctx.beginPath(); const e0 = H([2.4, -12.4]), e1 = H([4.4, -12.2]); ctx.moveTo(...e0); ctx.lineTo(...e1); ctx.stroke(); // aslanın kısık gözü
    // pençeler: yakın omuzun önünde küçük düğüm, iki pençe aşağı sarkar (şerit/çapraz yok)
    const kn = [sh[0] + 3.2 * s, sh[1] + 2.4 * s];
    ctx.fillStyle = PELT_D; ctx.strokeStyle = '#2A1810'; ctx.lineWidth = 2.5;
    for (const [ox, a] of [[-.6, .15], [.8, -.1]]) { ctx.beginPath(); ctx.ellipse(kn[0] + ox * s, kn[1] + 2.6 * s, .9 * s, 2.2 * s, a, 0, TAU); ctx.fill(); ctx.stroke(); }
    ctx.fillStyle = PELT; ctx.beginPath(); ctx.ellipse(kn[0], kn[1], 1.6 * s, 1.2 * s, 0, 0, TAU); ctx.fill(); ctx.stroke();
    ctx.restore();
  };
  const herkulScene = (ctx, t, st, o) => {
    baseT(ctx); camAt(ctx, ...o.cam);
    hall(ctx); calendar(ctx, t, o.swap); plinth(ctx, t, 0); commodus(ctx, t, o.pelt, o);
  };

  // P063 · geniş · F10 · Herkül kılığında Commodus (aslan postu, lobut); altın heykel kaidesi; takvim levhası ay adlarıyla (okunaksız Latin)
  //   Açılış: defter (kapı Y): ΑΠΟΚΑΙΣΑΡΩΘΗΙΣ satırı. F10@Sezarlaşma: satır soluklaşır; 'yazmıştı'da sıva geçişi salona açılır (merkezden).
  //   (ara) 'hüküm'de kamera kaideye iter. F10@Herkül: aslan postu omza iner. (ara) 'Roma'yı'da kamera levhaya kayar.
  //   F10@ayların: levhadaki adlar satır satır silinip yeniden yazılır (unvanlar). Arena, kılıç yok.
  plan('P063', (ctx, st) => {
    const t = st.t, tS = PE('P063', 0), tHe = PE('P063', 1), tAy = PE('P063', 2), tYz = Wd('F10', 'yazmıştı'), tHu = Wd('F10', 'hüküm'), tR = Wd('F10', 'romayı');
    const wipe = ramp(t, tYz - .3, tYz + 1.3, E.lin);
    const push = ramp(t, tHu - .3, tHe + .6, E.io2), pan = ramp(t, tR - .2, tAy + .4, E.io2);
    const cam = [lerp(lerp(960, 760, push), 1380, pan), lerp(lerp(540, 420, push), 500, pan), lerp(lerp(1.0, 1.8, push), 1.35, pan) + .02 * E.sine(st.p)];
    const opts = { cam, pelt: ramp(t, tHe - .3, tHe + .9, E.io2), swap: ramp(t, tAy - .1, tAy + 2.6, E.lin), head: -.04 * pan };
    const book = c => {
      MAR.sceneY(c, Math.max(t, Wd('A02', 'boyanma', 0, true) + 1.5), 1, st.at); // satırlar yazılmış, kalem kalkık
      // F10@Sezarlaşma: ikinci satır (ΑΠΟΚΑΙΣΑΡΩΘΗΙΣ) papirüs rengi sırla soluklaşır (sceneY'nin kamera dönüşümü hâlâ etkin)
      const fd = ramp(t, tS - .1, tS + 1.2, E.io2); if (fd <= 0) return;
      c.save(); c.globalAlpha = .82 * fd; c.fillStyle = '#EFE0B4'; c.filter = `blur(${5 * RS}px)`;
      const q = [[630, 118], [1110, 118], [1110, 162], [630, 162]].map(([x, y]) => MAR.myPl(x, y));
      c.beginPath(); q.forEach((p, i) => i ? c.lineTo(...p) : c.moveTo(...p)); c.closePath(); c.fill(); c.restore();
    };
    if (wipe <= 0) { book(ctx); return; }
    if (wipe >= 1) { herkulScene(ctx, t, st, opts); return; }
    MAR.plasterWipe(ctx, book, c => herkulScene(c, t, st, opts), wipe, .45, .5);
  }, { over: (ctx, st) => kunye(ctx, 'Cassius Dio 73.15; HA, Commodus 8.6, 11.8', st.lt - Math.max(0, Wd('F10', 'herkül') - st.at), st.d) });
})();
