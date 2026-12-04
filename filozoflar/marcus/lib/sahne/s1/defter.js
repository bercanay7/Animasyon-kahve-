// DEFTER seti, SAHİP-1: P002, P006, P012, P023, P025, P030. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Kapı Y (MAR.sceneY) düzeni: papirüs düzlemi, kamış kalemli kapalı avuç (MAR.fistPen), kandil tek sıcak odak.
// Yunanca satırlar: kaynak/metin/kendime_dusunceler_yunanca_leopold.txt (Leopold 1908, kamu malı), büyük harfe çevrildi, aksan atıldı, ῳ → ΩΙ, ῇ → ΗΙ.
'use strict';
(() => {
  const O = window.s1ortak;
  const M = new DOMMatrix().translate(360, 430).scale(1, .6).rotate(-5); // MAR.MY_M ile aynı düzlem
  const W_ = q => O.toW(M, q);
  const PEN_A = Math.atan2(.5, .86);
  const lamp = (ctx, t, br = 1, q = [1180, -60]) => { const lp = W_(q); ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, lp[0] - 60, lp[1] + 120, 700, `rgba(255,214,150,${(.7 * br).toFixed(3)})`); ctx.restore(); MAR.oilLamp(ctx, lp[0] - 40, lp[1] - 10, 1.4, t, { br, R: 300 }); };
  // eski sütunlar (kapı Y'deki MY_OLD, aynı yerde)
  const OLD = []; MAR.MY_OLD.forEach((col, ci) => col.forEach((s, i) => OLD.push([s, 50 + ci * 285, 44 + i * 19.5, 11])));
  const KAPI_LINES = MAR.MY_LINES.map((s, i) => ({ s, x: 640, y: 70 + i * 54 + 15, h: 30 }));
  // yazma: satır dizisi L, zaman aralıkları T ([başla, bit]); dönüş: uç (papirüs düzleminde) ve kalkış
  function writeLines(L, T, t) {
    let li = 0; for (let i = 0; i < T.length; i++) if (t >= T[i][0]) li = i;
    const pr = T.map(([a, b]) => clamp((t - a) / (b - a)));
    let tip = O.tipOn(L[li], pr[li]), lift = 0;
    if (pr[li] >= 1 && li < T.length - 1) { const u = ramp(t, T[li][1], T[li + 1][0], E.io2); tip = lerp2(tip, O.tipOn(L[li + 1], 0), u); lift = Math.sin(u * PI) * .8; }
    if (t < T[0][0]) lift = .6 * (1 - ramp(t, T[0][0] - .5, T[0][0], E.io2));
    if (li === T.length - 1 && pr[li] >= 1) lift = .6 * ramp(t, T[li][1], T[li][1] + .7, E.io2);
    return { pr, tip, lift };
  }
  const hand = (ctx, tip, lift, t, k = .95) => { const w = W_(tip); MAR.fistPen(ctx, [w[0], w[1] - 16 * lift], PEN_A + .04 * Math.sin(t * 1.3), k); };

  // P002 · yakın · A02 · Defter (kapı Y): ΟΡΑ ΜΗ / ΑΠΟΚΑΙΣΑΡΩΘΗΙΣ / ΜΗ ΒΑΦΗΙΣ satır satır. A02@Sakın ikinci satır · A02@Sezarlaşma kalem durur · A02@İmparator üçüncü satır
  plan('P002', (ctx, st) => { MAR.sceneY(ctx, st.t, st.p, st.at); });

  // P006 · ayrıntı · A05 · Defterin kenarı, kandil; papirüs yavaşça sarılır.
  //   A05@defterine: kalem bırakılır (el kadrajdan çekilir, kalem masada kalır) · A05@okuyan: papirüs sağdan sarılır, kandil kısılır
  plan('P006', (ctx, st) => {
    const t = st.t, u = st.p, tD = PE('P006', 0), tO = PE('P006', 1);
    const c0 = W_([900, 150]);
    baseT(ctx); camAt(ctx, c0[0] + lerp(-30, 30, E.sine(u)), c0[1] - 40, lerp(1.85, 1.95, E.sine(u)));
    const roll = ramp(t, tO - .2, st.end + 1.5, E.io2), rx = lerp(1100, 560, roll);
    const pen0 = O.tipOn(KAPI_LINES[2], 1), away = ramp(t, tD - .1, tD + 1.1, E.io2);
    O.papyrusN(ctx, M, { old: OLD, lines: KAPI_LINES.map(L => ({ ...L, p: 1 })), rollX: rx,
      after: c => { // bırakılan kalem: papirüsün altında masada yatar (sarılan rulonun önünde kalır)
        if (away >= .4) { c.strokeStyle = '#7A5A34'; c.lineWidth = 7; c.lineCap = 'round'; c.beginPath(); c.moveTo(1010, 470); c.lineTo(1260, 430); c.stroke(); c.strokeStyle = '#4A3420'; c.lineWidth = 3; c.beginPath(); c.moveTo(1000, 472); c.lineTo(1014, 469); c.stroke(); } } });
    lamp(ctx, t, 1 - .45 * ramp(t, tO, tO + 2.5, E.io2));
    // el: satır sonundan masaya iner; kalemi bırakıp sağ alta çekilir (kalem masada kalır: el çekilirken kalem çizimi elden ayrılır)
    const w0 = W_(pen0), w1 = W_([1020, 468]);
    if (away < .4) MAR.fistPen(ctx, (q => [q[0], q[1] - 10 * Math.sin(away / .4 * PI)])(lerp2(w0, w1, E.io2(away / .4))), PEN_A, .95);
    else if (away < 1) { const k = E.in2((away - .4) / .6); ctx.save(); ctx.globalAlpha = 1 - k * .2; ctx.beginPath(); ctx.rect(w1[0] + 40 + k * 500, -2000, 6000, 6000); ctx.clip(); MAR.fistPen(ctx, [w1[0] + k * 700, w1[1] + k * 520], PEN_A, .95); ctx.restore(); }
  });

  // P012 · ayrıntı · B04 · Defterin ilk sayfası (I. kitap, I.1–I.8 başları): kısa satırlar alt alta, teşekkür listesi; kandil.
  //   B04@unutmuyor: kalem ilk satırı bitirir · B04@listesi: kamera satırlar boyunca aşağı kayar, alttaki satırlar sırayla belirir (liste büyür)
  const LIST = ['ΠΑΡΑ ΤΟΥ ΠΑΠΠΟΥ ΟΥΗΡΟΥ', 'ΤΟ ΚΑΛΟΗΘΕΣ ΚΑΙ ΑΟΡΓΗΤΟΝ', 'ΠΑΡΑ ΤΗΣ ΔΟΞΗΣ ΚΑΙ ΜΝΗΜΗΣ', 'ΤΗΣ ΠΕΡΙ ΤΟΥ ΓΕΝΝΗΣΑΝΤΟΣ', 'ΠΑΡΑ ΤΗΣ ΜΗΤΡΟΣ', 'ΤΟ ΘΕΟΣΕΒΕΣ ΚΑΙ ΜΕΤΑΔΟΤΙΚΟΝ', 'ΠΑΡΑ ΤΟΥ ΠΡΟΠΑΠΠΟΥ', 'ΠΑΡΑ ΤΟΥ ΤΡΟΦΕΩΣ']
    .map((s, i) => ({ s, x: 110 + (i % 2) * 40, y: 30 + i * 44, h: 24 }));
  plan('P012', (ctx, st) => {
    const t = st.t, u = st.p, tU = PE('P012', 0), tL = PE('P012', 1);
    const w = writeLines([LIST[0]], [[st.at - .3, tU + .1]], t);
    const slide = ramp(t, tL - .3, st.end + .3, E.io2);
    const c = W_([lerp(330, 380, slide), lerp(60, 330, slide)]);
    baseT(ctx); camAt(ctx, c[0] + 40, c[1] + 20, lerp(2.05, 1.9, E.sine(u)));
    // alttaki satırlar: kamera yaklaşırken birer birer yazılmış belirir (zaman atlaması)
    const lines = LIST.map((L, i) => ({ ...L, p: i === 0 ? w.pr[0] : clamp((slide * 8.6 - i + 1.4) * 1.3) }));
    O.papyrusN(ctx, M, { rollL: true, lines });
    lamp(ctx, t, 1, [700, -70]);
    if (slide < .5) { const k = ramp(slide, .15, .5, E.in2); const tip = w.tip, ww = W_(tip); ctx.save(); ctx.translate(k * 700, k * 500); MAR.fistPen(ctx, [ww[0], ww[1] - 16 * w.lift], PEN_A + .04 * Math.sin(t * 1.3), .95); ctx.restore(); }
  });

  // P023 · ayrıntı · C08 · I. kitabın sonu: üstte son satırlar (I.17 sonu), altta kısa yer notu ΤΑ ΕΝ ΚΟΥΑΔΟΙΣ ΠΡΟΣ ΤΩΙ ΓΡΑΝΟΥΑΙ yazılır.
  //   C08@sonunda: kalem son satıra iner · C08@Granua: satır biter
  const END = ['ΜΗΔΕ ΑΠΟΚΑΘΙΣΑΙ ΕΠΙ ΤΟ', 'ΣΥΓΓΡΑΦΕΙΝ Η ΣΥΛΛΟΓΙΣΜΟΥΣ', 'ΑΝΑΛΥΕΙΝ Η ΠΕΡΙ ΤΑ', 'ΜΕΤΕΩΡΟΛΟΓΙΚΑ ΚΑΤΑΓΙΝΕΣΘΑΙ', 'ΠΑΝΤΑ ΓΑΡ ΤΑΥΤΑ ΘΕΩΝ', 'ΒΟΗΘΩΝ ΚΑΙ ΤΥΧΗΣ ΔΕΙΤΑΙ']
    .map((s, i) => ({ s, x: 380, y: 26 + i * 36, h: 20, p: 1 }));
  const NOTE = { s: 'ΤΑ ΕΝ ΚΟΥΑΔΟΙΣ ΠΡΟΣ ΤΩΙ ΓΡΑΝΟΥΑΙ', x: 330, y: 270, h: 24 };
  plan('P023', (ctx, st) => {
    const t = st.t, u = st.p, tS = PE('P023', 0), tG = PE('P023', 1), tGe = Wd('C08', 'Granua', 0, true);
    const w = writeLines([NOTE], [[tS + .5, Math.max(tGe, tS + 2)]], t);
    // kalem: plan başında son eski satırın sonunda, 'sonunda'da nota iner
    const down = ramp(t, tS - .2, tS + .5, E.io2), last = O.tipOn(END[5], 1), tip = t < tS + .5 ? lerp2(last, O.tipOn(NOTE, 0), down) : w.tip;
    const lift = t < tS + .5 ? Math.sin(down * PI) * .8 : w.lift;
    const c = W_([lerp(560, 640, E.sine(u)) + 120 * ramp(t, tS, tGe, E.io2), lerp(170, 250, ramp(t, tS - .2, tG + 1, E.io2))]);
    baseT(ctx); camAt(ctx, c[0], c[1] + 30, lerp(1.95, 2.1, E.sine(u)));
    O.papyrusN(ctx, M, { lines: [...END, { ...NOTE, p: w.pr[0] }], old: [['ΤΟ ΔΙ ΟΝΕΙΡΑΤΩΝ ΒΟΗΘΗΜΑΤΑ', 380, -8, 14]] });
    // bölüm sonu işareti: satırın altında kısa, düz fırça çizgisi (yatay; haç değil)
    lamp(ctx, t, 1);
    hand(ctx, tip, lift, t);
  });

  // P025 · yakın · C10 · Masanın köşesi: tabla ile ayak arasında gerçek küçük örümcek ağı (asimetrik), kandil ışığında. C10@örümcek: örümcek ağda iner.
  plan('P025', (ctx, st) => {
    const t = st.t, u = st.p, tO = PE('P025', 0);
    baseT(ctx); camAt(ctx, lerp(1235, 1225, E.sine(u)), lerp(520, 535, E.sine(u)), lerp(2.0, 2.12, E.sine(u)));
    MAR.tentInterior(ctx, t, { FL: 980, eave: -80 });
    // tabla (yandan, kalın) ve sağ ayak; tablanın üstünde rulo ucu, kalem ve kandil
    const TY = 360, LX = 1400;
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 1250, 300, 900, 'rgba(255,214,150,.65)'); ctx.restore();
    ctx.fillStyle = '#8A6A4A'; ctx.beginPath(); ctx.moveTo(-200, TY); ctx.lineTo(LX + 110, TY); ctx.lineTo(LX + 60, TY - 60); ctx.lineTo(-200, TY - 60); ctx.closePath(); ctx.fill();
    ctx.fillStyle = '#5A4030'; ctx.fillRect(-200, TY, LX + 310, 46);
    ctx.fillStyle = '#4A3426'; ctx.beginPath(); ctx.moveTo(LX, TY + 44); ctx.lineTo(LX + 70, TY + 44); ctx.lineTo(LX + 58, 990); ctx.lineTo(LX + 14, 990); ctx.closePath(); ctx.fill();
    MAR.scrollOnDesk(ctx, 520, 1060, TY - 18, 1);
    ctx.strokeStyle = '#7A5A34'; ctx.lineWidth = 7; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(1090, TY - 22); ctx.lineTo(1300, TY - 42); ctx.stroke();
    MAR.oilLamp(ctx, 1210, TY - 52, 1.5, t, { br: 1, R: 260 });
    // ağ: köşe (tablanın altı ↔ ayak). Çerçeve iplikleri düzensiz, merkez köşeye kaçık, sarmal kırık ve eksik (hedef/mandala değil)
    const sway = Math.sin(t * .9) * 3, hub = [1275 + sway, 520];
    const anchors = [[1010, TY + 46], [1130, TY + 46], [1235, TY + 46], [1340, TY + 46], [LX + 4, 470], [LX + 8, 590], [LX + 12, 700], [1180, 760]];
    ctx.strokeStyle = 'rgba(96,66,40,.62)'; ctx.lineWidth = 1.4; ctx.lineCap = 'round';
    const pts = anchors.map((a, i) => lerp2(hub, a, .93 + .05 * Math.sin(i * 2.7)));
    ctx.beginPath(); pts.forEach(q => { ctx.moveTo(hub[0], hub[1]); ctx.lineTo(q[0], q[1] + Math.sin(t + q[0]) * 1.5); }); ctx.stroke();
    ctx.lineWidth = 1.0; ctx.strokeStyle = 'rgba(96,66,40,.5)';
    const r = rng(25);
    for (let ring = 0; ring < 9; ring++) { // sarmal: her turda bazı aralıklar eksik, yarıçap köşeye göre düzensiz
      const k = .16 + ring * .085 + r() * .03; ctx.beginPath();
      for (let i = 0; i < pts.length - 1; i++) { if (r() < .22) continue; const a = lerp2(hub, pts[i], k + r() * .03), b = lerp2(hub, pts[i + 1], k + r() * .03); const m = lerp2(lerp2(a, b, .5), hub, .06); ctx.moveTo(a[0], a[1]); ctx.quadraticCurveTo(m[0], m[1], b[0], b[1]); }
      ctx.stroke(); }
    // kopuk sarkan iki iplik (eski ağ parçası)
    ctx.beginPath(); ctx.moveTo(1060, TY + 46); ctx.quadraticCurveTo(1050 + sway, TY + 140, 1066 + sway, TY + 210); ctx.moveTo(1180, 760); ctx.quadraticCurveTo(1120, 800, 1090, 860); ctx.stroke();
    // örümcek: tablanın altından ipliğiyle iner ('örümcek'), sonra ağın kenarında kıpırdar
    const d = ramp(t, tO - .3, tO + 1.6, E.io2), sx = 1170 + sway * .5, sy = lerp(TY + 70, 560, d) + Math.sin(t * 3) * 2 * d;
    ctx.strokeStyle = 'rgba(96,66,40,.7)'; ctx.lineWidth = 1.1; ctx.beginPath(); ctx.moveTo(sx, TY + 46); ctx.lineTo(sx, sy); ctx.stroke();
    ctx.fillStyle = '#2B1E18'; ctx.strokeStyle = '#2B1E18'; ctx.lineWidth = 2.4;
    for (let i = 0; i < 4; i++) for (const sg of [-1, 1]) { const a = (-.9 + i * .55), wig = Math.sin(t * 6 + i) * .08 * (d < 1 ? 1 : .3); ctx.beginPath(); ctx.moveTo(sx, sy); const k1 = [sx + sg * Math.cos(a + wig) * 13, sy + Math.sin(a + wig) * 11 - 4]; ctx.lineTo(k1[0], k1[1]); ctx.lineTo(k1[0] + sg * 7, k1[1] + 10); ctx.stroke(); }
    ctx.beginPath(); ctx.ellipse(sx, sy - 6, 6, 7, 0, 0, TAU); ctx.fill(); ctx.beginPath(); ctx.ellipse(sx, sy + 8, 8.5, 10, 0, 0, TAU); ctx.fill();
  });

  // P030 · yakın · C15 · İki rulo yan yana: üstte eski rulo (Epiktetos'un notları), altta defter; XI.34 kopyalanır.
  //   C15@Epiktetos: eski rulo açılır · C15@öperken: kalem yazar · C15@öleceksin: kalem durur
  const COPY = [{ s: 'ΚΑΤΑΦΙΛΟΥΝΤΑ ΤΟ ΠΑΙΔΙΟΝ', x: 520, y: 150, h: 28 }, { s: 'ΑΥΡΙΟΝ ΙΣΩΣ ΑΠΟΘΑΝΗΙ', x: 520, y: 206, h: 28 }];
  const EPI_OLD = ['ΚΑΤΑΦΙΛΟΥΝΤΑ ΤΟ ΠΑΙΔΙΟΝ ΔΕΙ ΕΛΕΓΕΝ', 'Ο ΕΠΙΚΤΗΤΟΣ ΕΝΔΟΝ ΕΠΙΦΘΕΓΓΕΣΘΑΙ', 'ΑΥΡΙΟΝ ΙΣΩΣ ΑΠΟΘΑΝΗΙ', 'ΔΥΣΦΗΜΑ ΤΑΥΤΑ ΟΥΔΕΝ ΔΥΣΦΗΜΟΝ ΕΦΗ'];
  const M2 = new DOMMatrix().translate(470, 150).scale(1, .6).rotate(-5);
  plan('P030', (ctx, st) => {
    const t = st.t, u = st.p, tE = PE('P030', 0), tOp = PE('P030', 1), tOl = PE('P030', 2), tOle = Wd('C15', 'öleceksin', 0, true);
    const tYa = Wd('C15', 'yarın');
    const w = writeLines(COPY, [[tOp, Math.max(tYa - .35, tOp + 1.2)], [tYa, Math.max(tOle, tYa + 1)]], t);
    const open = ramp(t, tE - .2, tE + 1.4, E.io2);
    const c = W_([lerp(640, 760, E.sine(u)), lerp(40, 150, E.sine(u))]);
    baseT(ctx); camAt(ctx, c[0], c[1] - 30, lerp(1.4, 1.5, E.sine(u)));
    O.papyrusN(ctx, M, { lines: COPY.map((L, i) => ({ ...L, p: w.pr[i] })), old: OLD.slice(0, 14) });
    // eski rulo (sararmış, daha koyu): sağa doğru açılır; satırları soluk, okunmaz küçük
    O.papyrusN(ctx, M2, { noTable: true, col: '#E2CC98', w: lerp(90, 820, open), h: 230, rollX: lerp(90, 820, open),
      old: EPI_OLD.map((s, i) => [s, 60, 40 + i * 42, 16]) });
    lamp(ctx, t, 1);
    // 'öleceksin'den sonra kalem satırın sonunda durur (kalkmaz, kıpırdamaz)
    const stopK = ramp(t, tOle, tOle + .3, E.io2);
    hand(ctx, w.tip, w.lift * (1 - stopK), lerp(t, tOle, stopK));
  });
})();
