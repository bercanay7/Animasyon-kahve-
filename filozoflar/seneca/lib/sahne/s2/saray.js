// SARAY seti, SAHİP-2: P034, P035, P036, P037, P038, P039. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Fresk yardımcıları: SEN.* (lib/sen.js). Her şey IIFE içinde.
// Yetişkin Neron: profil, sakalsız, dolgun çene (jaw), düz ağız (mouthFlat), küçük sıcak göz; bukle halkaları yok (karikatür birleşimi olmasın).
'use strict';
(() => {
  const F = SEN.FR;
  const FL = 980, DADO = 760, BASE = 860;
  const MODS = [['red', 560], ['vista', 160], ['red', 560], ['ochre', 220]];
  const LK_NERO = { ...SEN.LK_NER_A, efeb: false, bfHair: '#17100C', noBand: true, noCurls: true, eyeS: .8, jaw: true, garment: 'robe', himation: true, robeCol: '#3A2232', himCol: '#5E3046', noHemBand: true, thin: 1.08 };
  const LK_S = SEN.LK_SEN;
  const wall = (ctx, key = 'S2S', o = {}) => { SEN.frescoWall(ctx, key, { dado: o.dado ?? DADO, base: o.base ?? BASE, top: o.top ?? 110, phase: o.phase ?? -80, mod: o.mod || MODS }); SEN.mosaicFloor(ctx, o.base ?? BASE, 1100, 35); };
  const standing = (x, s, dir, lk, seed, p = {}, fl = FL) => ({ x, y: fl - 48 * s + 4, s, dir, sty: SEN.STY_FR, lk, seed, idle: .5,
    p: { torso: 0, neck: .02, head: 0, handN: 'flat', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true, ...p }, ik: { fN: [x + dir * 16 * s / 6, fl - 3, 0], fF: [x - dir * 12 * s / 6, fl - 3, 0] } });
  // kapalı diptik (servet listesi): köşeli tahta, menteşe tarafı; açıkken iç yüzünde okunmaz çentik sıraları
  function diptych(ctx, x, y, w, h, ang, open = 0) {
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang);
    ctx.fillStyle = '#5A3E26'; ctx.fillRect(-w / 2, -h / 2 + 5, w, h);
    ctx.fillStyle = '#9C7A52'; ctx.fillRect(-w / 2, -h / 2, w, h);
    ctx.strokeStyle = '#3A2614'; ctx.lineWidth = 2; ctx.strokeRect(-w / 2, -h / 2, w, h);
    if (open > 0) { ctx.fillStyle = '#8E5E1E'; ctx.fillRect(-w / 2 + 6, -h / 2 + 6, w - 12, h - 12); ctx.strokeStyle = 'rgba(237,203,130,.8)'; ctx.lineWidth = Math.max(1, h * .03);
      const n = 6; for (let i = 0; i < n; i++) { const yy = -h / 2 + 12 + i * (h - 24) / (n - 1), L = (w - 30) * (.5 + .4 * hash(i * 3.1)); ctx.beginPath(); for (let k = 0; k < 6; k++) { const xx = -w / 2 + 14 + k * L / 6; ctx.moveTo(xx, yy); ctx.lineTo(xx + L / 9, yy); } ctx.stroke(); } } // çentikler: harf değil, sayım işaretleri
    else { ctx.beginPath(); ctx.moveTo(-w / 2, 0); ctx.lineTo(w / 2, 0); ctx.strokeStyle = 'rgba(58,38,20,.6)'; ctx.stroke(); }
    ctx.restore();
  }
  // saray kapısı: yüksek çift kanat (bronz kaplı ahşap), okra söve; açıkken içerisi sıcak ışık (kapı aralığından zemine şerit düşer)
  function palaceDoor(ctx, x, y0, y1, w, open, t, light = 1) {
    const g = ctx.createLinearGradient(x, y0, x, y1); g.addColorStop(0, '#6A4A2A'); g.addColorStop(1, '#D8A860');
    ctx.fillStyle = '#2A1E16'; ctx.fillRect(x, y0, w, y1 - y0);
    if (open > 0) { const gw = w * .5 * open; ctx.save(); ctx.globalAlpha = light; ctx.fillStyle = g; ctx.fillRect(x + w / 2 - gw, y0, gw * 2, y1 - y0);
      ctx.globalCompositeOperation = 'soft-light'; glow(ctx, x + w / 2, y1, 260 + 300 * open, `rgba(255,214,150,${(.7 * open).toFixed(3)})`); ctx.restore(); }
    const lw = w / 2 * (1 - open * .92);
    for (const [lx, sg] of [[x, 1], [x + w - lw, -1]]) { ctx.fillStyle = '#5A3A22'; ctx.fillRect(lx, y0, lw, y1 - y0);
      if (lw > 24) { ctx.strokeStyle = 'rgba(201,121,44,.55)'; ctx.lineWidth = 3; ctx.strokeRect(lx + 12, y0 + 24, lw - 24, (y1 - y0) * .38); ctx.strokeRect(lx + 12, y0 + (y1 - y0) * .48, lw - 24, (y1 - y0) * .44);
        ctx.fillStyle = '#8A6A3A'; for (let k = 0; k < 4; k++) { ctx.beginPath(); ctx.arc(lx + (sg > 0 ? lw - 16 : 16), y0 + 60 + k * (y1 - y0 - 120) / 3, 4, 0, TAU); ctx.fill(); } } }
    SEN.brushRect(ctx, x - 34, y0 - 40, w + 68, 40, F.ochre, 801, { strokes: false });
    ctx.fillStyle = F.ochreD; ctx.fillRect(x - 28, y0, 22, y1 - y0); ctx.fillRect(x + w + 6, y0, 22, y1 - y0);
  }

  // ───────────── P034 · orta · E01 · saray kapısının önünde Seneca bekler ─────────────
  //   E01@zorbadan: Seneca tableti göğsüne yaklaştırır (ara) · E01@izin: kapı aralanır, içeriden ışık şeridi zemine düşer
  plan('P034', (ctx, st) => {
    const t = st.t, tI = PE('P034', 0), tZ = Wd('E01', 'zorbadan');
    baseT(ctx); camAt(ctx, lerp(980, 1010, E.sine(st.p)), lerp(560, 570, E.sine(st.p)), lerp(1.06, 1.1, E.sine(st.p)));
    wall(ctx);
    const op = ramp(t, tI - .1, tI + 1.0, E.out2) * .3;
    palaceDoor(ctx, 1180, 230, BASE, 340, op, t);
    if (op > 0) { ctx.save(); ctx.globalCompositeOperation = 'soft-light'; ctx.fillStyle = `rgba(255,220,160,${(1.6 * op).toFixed(3)})`; ctx.beginPath(); ctx.moveTo(1350 - 60 * op, BASE); ctx.lineTo(1350 + 60 * op, BASE); ctx.lineTo(1100, 1100); ctx.lineTo(820, 1100); ctx.closePath(); ctx.fill(); ctx.restore(); }
    const s = 6.6, x = 760, hold = ramp(t, tZ - .1, tZ + .7, E.io2);
    const f = standing(x, s, 1, LK_S, 7, { torso: .02, neck: .06 - .06 * ramp(t, tI, tI + .6, E.io2), head: .04 });
    const { J, M } = joints(ctx, f), hip = jointPt(ctx, M, J.hip);
    const tp = [hip[0] + 40, hip[1] - 50 - 30 * hold];
    f.ik.hN = [tp[0] + 4, tp[1] + 16]; f.ik.hF = [tp[0] - 10, tp[1] + 10];
    figure(ctx, f);
    diptych(ctx, tp[0] + 10, tp[1], 50, 70, .2);
  });

  // ───────────── P035 · geniş · E02 · komutanın cenazesi; kapılar kapanır ─────────────
  // Saray avlusu: arka duvarda dört kapı (açık, içeride ışık). Uzakta (küçük) iki taşıyıcı sedyeyi sağa taşır: kıvrımlı koyu yeşil örtü,
  // üstünde tepelikli miğfer (komutan; beden okunmaz). Seneca önde, küçük ve yalnız.
  //   plan başından sedye sağa yürür (yürüyüş sürekli) · E02@ölüyor: sedye çerçeveden çıkar · E02@kapanmaya: kapılar sağdan sola birer birer kapanır
  //   E02@başlıyor: Seneca başını eğer (ara)
  function bier(ctx, a, b, s) {
    // a, b: iki taşıyıcının el noktası (sırık uçları). Sırık, sedye gövdesi, kıvrımlı örtü (yanlardan sarkan, kenarı okra şeritli), miğfer
    const mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2, L = Math.abs(b[0] - a[0]);
    ctx.strokeStyle = '#3B2A1E'; ctx.lineWidth = 3.2 * s; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke();
    const w = L * .62, top = my - 12 * s;
    ctx.fillStyle = '#4A3426'; ctx.fillRect(mx - w / 2, my - 2 * s, w, 4 * s);
    for (const lx of [mx - w / 2 + 3 * s, mx + w / 2 - 6 * s]) ctx.fillRect(lx, my, 3 * s, 7 * s);
    // örtü: üstte yumuşak, yanlarda dalgalı etek (uzanmış insan konturu yok: düz ve kıvrımlı kumaş)
    ctx.fillStyle = '#4F5A3C'; ctx.beginPath(); ctx.moveTo(mx - w / 2 - 4 * s, my + 6 * s);
    for (let i = 0; i <= 8; i++) { const u = i / 8; ctx.lineTo(mx - w / 2 - 4 * s + u * (w + 8 * s), my + 6 * s + (i % 2 ? 3 : 0) * s); }
    ctx.lineTo(mx + w / 2 + 2 * s, top + 2 * s); ctx.quadraticCurveTo(mx, top - 3 * s, mx - w / 2 - 2 * s, top + 2 * s); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = F.ochre; ctx.lineWidth = 1.4 * s; ctx.beginPath(); ctx.moveTo(mx - w / 2 - 3 * s, my + 3 * s); ctx.lineTo(mx + w / 2 + 3 * s, my + 3 * s); ctx.stroke();
    ctx.strokeStyle = 'rgba(30,36,22,.6)'; ctx.lineWidth = .8 * s; for (let i = 1; i < 6; i++) { const x = mx - w / 2 + i * w / 6; ctx.beginPath(); ctx.moveTo(x, top + 1 * s); ctx.quadraticCurveTo(x + 2 * s, my - 2 * s, x - 1 * s, my + 6 * s); ctx.stroke(); }
    // miğfer + tepelik (okra; kırmızı değil)
    const hx = mx + w * .25, hy = top - 1 * s;
    ctx.fillStyle = '#6A6458'; ctx.beginPath(); ctx.ellipse(hx, hy - 3 * s, 5 * s, 4.2 * s, 0, PI, 0); ctx.lineTo(hx + 6 * s, hy); ctx.lineTo(hx - 6 * s, hy); ctx.closePath(); ctx.fill();
    ctx.fillStyle = F.ochreD; ctx.beginPath(); ctx.moveTo(hx - 5 * s, hy - 6 * s); ctx.quadraticCurveTo(hx, hy - 12 * s, hx + 6 * s, hy - 6.5 * s); ctx.quadraticCurveTo(hx, hy - 8.5 * s, hx - 5 * s, hy - 6 * s); ctx.fill();
  }
  plan('P035', (ctx, st) => {
    const t = st.t, tO = PE('P035', 0), tK = PE('P035', 1), tB = Wd('E02', 'başlıyor');
    baseT(ctx); camAt(ctx, lerp(960, 930, E.sine(st.p)), 540, lerp(1.0, 1.04, E.sine(st.p)));
    wall(ctx, 'S2S2', { dado: 700, base: 780, top: 90, mod: [['red', 300], ['vista', 120], ['red', 300], ['ochre', 160]], phase: 0 });
    // dört kapı: 'kapanmaya'da sağdan sola birer birer kapanır; ışık söner
    const doors = [260, 690, 1120, 1550];
    doors.forEach((dx, i) => { const k = 3 - i, cl = ramp(t, tK + k * .42, tK + k * .42 + .55, E.in2); palaceDoor(ctx, dx, 330, 780, 150, 1 - cl, t, 1); });
    // cenaze alayı (uzak, küçük): iki taşıyıcı sağa yürür; x sürekli artar (ayak kaymaz), 'ölüyor'da kadrajdan çıkar
    const s = 2.0, gY = 800, ground = groundOf(() => gY);
    const sp = 190, xf = 2000 - (tO - t) * sp; // sabit yürüme hızı: öndeki taşıyıcı 'ölüyor'da kadraj kenarında, arkadaki bir saniye sonra çıkar
    const H = [];
    for (const [dx, sd] of [[0, 91], [-150, 92]]) {
      const x = xf + dx; if (x > 2200 || x < -100) continue;
      walkScene(ctx, null, x, s, t, 1, { ground, noCam: true, sty: SEN.STY_FR, lk: { ...SEN.LK_DO2, garment: 'short', khiton: { col: '#3A2A22', edge: 1.1 }, himation: false }, lean: .1,
        p: { shN: .25, elN: .5, shF: .2, elF: .5, handN: 'fist', handF: 'fist', mouthFlat: true }, onJoints: (J, M) => H.push(jointPt(ctx, M, J.AN.wr)) });
    }
    if (H.length === 2) bier(ctx, H[1], H[0], s); // H[0] öndeki, H[1] arkadaki taşıyıcı
    // Seneca: önde, küçük; kapılara (sağa) bakar; 'başlıyor'da başını eğer
    const f = standing(560, 3.9, 1, LK_S, 7, { neck: .04 + .16 * ramp(t, tB - .1, tB + .8, E.io2), head: .04 + .06 * ramp(t, tB - .1, tB + .8, E.io2) }, 1000);
    { const { J, M } = joints(ctx, f), hip = jointPt(ctx, M, J.hip); f.ik.hN = [hip[0] + 14, hip[1] + 26]; f.ik.hF = [hip[0] - 8, hip[1] + 30]; }
    ctx.save(); ctx.fillStyle = 'rgba(60,40,26,.28)'; ctx.beginPath(); ctx.ellipse(560, 1000, 70, 9, 0, 0, TAU); ctx.fill(); ctx.restore();
    figure(ctx, f);
  });

  // ───────────── P036 · yakın · E03 · Seneca imparatorun karşısında, listeyi uzatır ─────────────
  // Seneca sağda, sola dönük (göğüsten yukarı); Neron kadraj dışında (solda), ışık oradan gelir.
  //   E03@karşısına: Seneca tableti açar (ara) · E03@yılım: tableti uzatır (dirsek bükük, omuz altında) · E03@servetimi: tablet biraz daha ileri (ara)
  //   E03@bırak: başını eğer
  plan('P036', (ctx, st) => {
    const t = st.t, tK = Wd('E03', 'karşısına'), tY = PE('P036', 0), tSv = Wd('E03', 'servetimi'), tB = PE('P036', 1);
    baseT(ctx); camAt(ctx, lerp(1040, 1060, E.sine(st.p)), lerp(470, 480, E.sine(st.p)), lerp(1.95, 2.02, E.sine(st.p)));
    wall(ctx);
    // sol kenarda tahtın okra kenarlı kolçağı (Neron kadraj dışında: karşılaşan profil ya da başsız beden yok); ışık soldan, tahttan gelir
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 520, 520, 700, 'rgba(255,214,150,.6)'); ctx.restore();
    const s = 6.6, x = 1220, ext = ramp(t, tY - .1, tY + .8, E.io2), ext2 = ramp(t, tSv - .1, tSv + .6, E.io2), bow = ramp(t, tB - .1, tB + .7, E.io2), opn = ramp(t, tK - .1, tK + .5, E.io2);
    const f = standing(x, s, -1, LK_S, 7, { torso: .02 + .05 * ext + .04 * bow, neck: .04 + .14 * bow, head: .02 + .12 * bow, handN: 'flat', handF: 'flat' });
    const { J, M } = joints(ctx, f), sh = jointPt(ctx, M, J.shoulder), hip = jointPt(ctx, M, J.hip);
    const rest = [hip[0] - 40, hip[1] - 70], out = [sh[0] - 120 - 20 * ext2, sh[1] + 70]; // omuz hizasının altında, dirsek bükük
    const tp = lerp2(rest, out, ext);
    f.ik.hN = [tp[0] + 18, tp[1] + 20]; f.ik.hF = [tp[0] + 30, tp[1] + 6];
    figure(ctx, f);
    diptych(ctx, tp[0], tp[1], lerp(56, 80, opn), 72, -.12 + .1 * ext, opn);
    // önde tutan el tabletin üstünde (başparmak), arka el altında
    ctx.save(); ctx.fillStyle = SEN.STY_FR.fill; ctx.beginPath(); ctx.ellipse(tp[0] + 22, tp[1] - 6, 8, 12, .3, 0, TAU); ctx.fill(); ctx.restore();
  });

  // ───────────── P037 · ters açı · E04 · Neron'un profili ─────────────
  // Neron tahtta, sağa dönük (göğüsten yukarı), gülümsemesiz. Sağ kenardan Seneca'nın eli tableti uzatır.
  //   E04@sana: Neron başını kaldırır (ara) · E04@sen: tableti eliyle geri iter (avuç tablette, göğüs hizasında) · E04@gidersen: öne eğilir (ara)
  //   E04@zalimliğimi: gözlerini kısar
  plan('P037', (ctx, st) => {
    const t = st.t, tSa = Wd('E04', 'sana'), tSe = PE('P037', 0), tG = Wd('E04', 'gidersen'), tZ = PE('P037', 1);
    baseT(ctx); camAt(ctx, lerp(930, 905, E.sine(st.p)), lerp(600, 610, E.sine(st.p)), lerp(1.85, 1.95, E.sine(st.p)));
    wall(ctx, 'S2S', {});
    // taht çizilmez (dik koyu arkalık dikili taş, mor minder yumurta okunuyordu); Neron oturur, kadraj göğüsten yukarı
    const push = ramp(t, tSe - .1, tSe + .6, E.out2), lean = ramp(t, tG - .1, tG + .8, E.io2), up = ramp(t, tSa - .1, tSa + .6, E.io2), sq = ramp(t, tZ - .1, tZ + .4, E.io2);
    const s = 6.8, x = 780, seatY = 900;
    const f = { x, y: seatY - 4 * s, s, dir: 1, sty: SEN.STY_FR, lk: LK_NERO, seed: 52, idle: .4, extra: SEN.drape(LK_NERO.himCol),
      p: { torso: .02 + .08 * lean, neck: .1 - .1 * up + .04 * lean, head: .06 - .08 * up, handN: 'flat', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true,
        blink: .32 * sq, scowl: .55 * sq, brow: .3 * sq }, ik: { fN: [x + 120, 1300, 0], fF: [x + 100, 1300, 0] } };
    const { J, M } = joints(ctx, f), sh = jointPt(ctx, M, J.shoulder), hip = jointPt(ctx, M, J.hip);
    // uzatılan tablet (sağdan); 'sen'de itilir, kadrajdan çıkar
    const tb0 = [sh[0] + 112, sh[1] + 52], tb = [tb0[0] + 280 * push, tb0[1] + 26 * push];
    const handRest = [hip[0] + 40, hip[1] - 20], handPush = [tb[0] - 40, tb[1] + 14]; // dirsek bükük: tablete avuçla, göğüs hizasında (düz uzanan kol yok)
    const reach = ramp(t, tSe - .5, tSe - .05, E.io2) * (1 - ramp(t, tSe + .7, tSe + 1.3, E.io2));
    f.ik.hN = lerp2(handRest, [Math.min(handPush[0], tb0[0] - 40 + 70 * push), handPush[1]], reach); f.ik.hF = [hip[0] + 20, hip[1] - 4]; f.p.handN = reach > .3 ? 'press' : 'flat'; f.p.wrN = -.9 * reach;
    figure(ctx, f);
    diptych(ctx, tb[0], tb[1], 80, 70, .08, 1);
    // Seneca'nın tutan eli (sağ kenardan gelen ön kol, dirsek kadraj dışında)
    { const wr = [tb[0] + 40, tb[1] + 18], a = Math.atan2(.35, 1); SEN.frForearm(ctx, wr, a, 5.4); ctx.save(); ctx.translate(wr[0], wr[1]); ctx.rotate(a + PI - PI / 2); ctx.scale(5.4, 5.4); ctx.beginPath(); spline(ctx, HAND.fist); ctx.fillStyle = SEN.STY_FR.fill; ctx.fill(); ctx.lineWidth = .3; ctx.strokeStyle = '#120C09'; ctx.stroke(); ctx.restore(); }
  });

  // ───────────── P038 · orta · E05 · Neron Seneca'ya sarılır (tek kol, omuzdan) ─────────────
  // P039 · yakın · E06 · sarılmanın içinde Seneca'nın yüzü (aynı çizim, kamera yakın; 'Tacitus'ta geri çekilir).
  // Sahneleme: "gidersen…"den sonra Seneca sağa (çıkışa) dönmüştür; Neron soldan, arkasından gelir (walkScene, ayak kaymaz), TEK yakın kolu
  // Seneca'nın sırtının üstünden omzuna (köprücük) iner. 'öpüyor'da Neron'un başı Seneca'nın başının yanına, ARKASINA gelir: ikisi de sağa bakar,
  // Neron'un yüzü ve dudağı Seneca'nın başının arkasında kalır (yüz yüze iki profil yok: Yahuda öpücüğü dizilimi yok). Seneca'nın kolları yanında, gözleri açık.
  function hug(ctx, t, o) {
    const s = 6.8, xS = 1080, step = o.arm, lean = o.lean, go = o.go ?? 1;
    const fS = standing(xS, s, 1, LK_S, 7, { torso: .02, neck: .03 + .12 * (o.bow || 0), head: .02 + .08 * (o.bow || 0), blink: 0, shN: .04, elN: .12, shF: .04, elF: .1 });
    const jS = joints(ctx, fS), hS = headPt(ctx, jS.J, jS.M, [0, -6]), shS = jointPt(ctx, jS.M, add(jS.J.shoulder, [-.6, 2.2])); // omuz başı / üst kol (boyun ve çene değil)
    const pN = { torso: .05 + .05 * lean, neck: .05 + .08 * lean, head: .03 + .04 * lean, handF: 'flat', shF: .05, elF: .25, mouthFlat: true };
    // Neron'un başının hedefi: Seneca'nın başının 5 birim arkası (sol), aynı yükseklik
    const probe = standing(0, s, 1, LK_NERO, 52, pN), jp = joints(ctx, probe), h0 = headPt(ctx, jp.J, jp.M, [0, -6]);
    const xEnd = lerp(hS[0] - 9 * s - h0[0], hS[0] - (o.dx ?? 5.2) * s - h0[0], lean), xStart = xEnd - 230;
    const xN = lerp(xStart, xEnd, go);
    const ground = groundOf(() => FL);
    let hand = null, wrN = 0;
    const nearHand = J => J;
    // önce Neron (geride), sonra Seneca, sonra Neron'un kolu Seneca'nın üstünde (aynı çağrı, kol şeridine kırpılmış)
    const drawN = (c, clip) => walkScene(c, null, xN, s, t, 1, { ground, noCam: true, sty: SEN.STY_FR, lk: LK_NERO, stand: ramp(go, .8, 1, E.io2), lean: pN.torso, neck: pN.neck, head: pN.head,
      p: { ...pN, shN: undefined, elN: undefined, handN: 'flat', wrN: wrN * step, ...(step > .02 ? {} : { shN: .05, elN: .25 }) },
      ik: step > .02 ? { hN: hand } : {}, onJoints: clip });
    { const jN = joints(ctx, { x: xN, y: FL - 48 * s, s, dir: 1, lk: LK_NERO, p: pN }), hipN = jointPt(ctx, jN.M, jN.J.hip);
      hand = lerp2([hipN[0] + 40, hipN[1] + 10], [shS[0] + 2, shS[1] + 8], step); }
    // el yönü: parmaklar omzun üstünden öne-aşağı sarkar (yukarı dikilen avuç 'kutsama/selam' okunmasın)
    { let foA = 0; const lx0 = layer('s2arm'); lx0.setTransform(ctx.getTransform()); drawN(lx0, J => { foA = J.AN.foA; }); wrN = .3 - foA; }
    drawN(ctx);
    figure(ctx, fS);
    if (step > .05) {
      let wr = null, hc = null;
      const lx = layer('s2arm'); lx.setTransform(ctx.getTransform());
      drawN(lx, (J, M) => { wr = jointPt(lx, M, J.AN.wr); hc = jointPt(lx, M, add(J.AN.wr, [Math.sin(J.AN.foA + wrN) * 4.6, Math.cos(J.AN.foA + wrN) * 4.6])); });
      // yalnız el (ön kol Seneca'nın sırtının arkasında kalır): elin çevresinde daire
      ctx.save(); ctx.beginPath(); ctx.arc(hc[0], hc[1], 4.3 * s, 0, TAU); ctx.clip(); ctx.globalAlpha = clamp((step - .05) * 4);
      ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(LY.s2arm, 0, 0); ctx.restore(); void wr;
    }
    void nearHand;
  }
  plan('P038', (ctx, st) => {
    const t = st.t, tSa = Wd('E05', 'sarılıyor'), tO = PE('P038', 0);
    baseT(ctx); camAt(ctx, lerp(940, 970, E.sine(st.p)), lerp(560, 545, E.sine(st.p)), lerp(1.12, 1.18, E.sine(st.p)));
    wall(ctx);
    hug(ctx, t, { go: ramp(t, st.at, tSa + .4, E.lin), arm: ramp(t, tSa - .1, tSa + .7, E.io2), lean: ramp(t, tO - .15, tO + .5, E.io2) });
  });
  plan('P039', (ctx, st) => {
    const t = st.t, tSa = Wd('E06', 'sahte'), tT = PE('P039', 0), tTa = PE('P039', 1);
    // 'Tacitus'ta kamera yakından ortaya çekilir; 'sahte'de Neron'un eli omuzda hafifçe sıkar (ara)
    const back = ramp(t, tTa - .2, tTa + 1.2, E.io2);
    baseT(ctx); camAt(ctx, lerp(lerp(1080, 1070, E.sine(st.p)), 960, back), lerp(lerp(380, 386, E.sine(st.p)), 545, back), lerp(lerp(2.9, 3.0, E.sine(st.p)), 1.2, back));
    wall(ctx);
    hug(ctx, t, { arm: 1 + .04 * Math.sin(PI * ramp(t, tSa - .1, tSa + .8, E.lin)), lean: 1, bow: ramp(t, tT - .1, tT + .8, E.io2) });
  });
})();
