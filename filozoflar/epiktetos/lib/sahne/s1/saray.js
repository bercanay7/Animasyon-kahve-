// SARAY seti, SAHİP-1: P007, P008, P011, P012, P013, P014, P016, P018. Bu dosyayı yalnız bu sahip değiştirir.
// Nero'nun sarayı Seneca freskiyle (fresk.js): Pompei kırmızısı, okra paneller, açık zemin, koyu siluet figürler. Vazodan freske geçiş P007'de 'sarayı'nda (plasterWipe).
// Hassasiyet: eğilen figür secde okunmasın (baş eğer, diz değil); diz çöken adam gövdesi dik; halka elde/kolda (pranga değil).
'use strict';
(() => {
  const S1 = window.S1EPK;
  const FL = 900;
  const epa = (x, fl, s, dir, p, o = {}) => S1.standF(x, fl, s, dir, LK_EPA, { shN: .55, elN: 1.75, handN: 'fist', mouthFlat: true, ...p }, { sty: STY_FR, seed: 31, extra: o.noScroll ? null : S1.scrolls(), idle: .5, ...o });
  const epaDraw = (ctx, f, g = 0) => { S1.fig(ctx, f); S1.ring(ctx, f, g); };
  const frF = (x, fl, s, dir, v, p, o = {}) => S1.standF(x, fl, s, dir, S1.frLK(v, o.lk), { mouthFlat: true, ...p }, { sty: STY_FR, seed: 40 + v, idle: .5, ...o });
  const frWalk = (ctx, t, x, s, dir, lk, o = {}) => walkScene(ctx, null, x, s, t, dir, { noCam: true, ground: groundOf(() => o.fl ?? FL), sty: STY_FR, lk, margin: 40, ...o, p: { mouthFlat: true, ...(o.p || {}) } });
  // ayakkabıcı köle: kısa khiton, sakalsız, kısa saç (siluet)
  const LK_AYK = S1.frLK(1, { garment: 'short', himation: false, beard: undefined, hairPts: HAIR_MOD });
  // Fable D1: ayakkabıcının üç planda (P011–P013) değişmeyen işareti: belde açık renkli deri önlük (bel → diz üstü)
  const apron = (G, J) => { const R = q => rot(q, J.T), kn = lerp2(J.hip, J.LN.knee, .72);
    G.part(c => spline(c, [R([-1.2, -9.2]), R([5.6, -9.4]), [kn[0] + 4.2, kn[1] + .5], [kn[0] - 1.5, kn[1] + 1.4], [J.hip[0] - 1, J.hip[1] + 2]], true, .6), { fill: '#E3CFA0', outline: FR.black, olW: .22 });
    G.paint(c => { c.moveTo(...R([-1.2, -9.2])); c.lineTo(...R([5.6, -9.4])); }, '#8A5A34', .5, false); };
  const aykX = o => ({ ...o, extra: apron });
  // büyük sandalet: üstten görünen ayak izi biçimli açık deri taban (topuk dar, parmak ucu geniş) + çapraz koyu kayışlar; göğüs hizasında tutulur
  // (ilk deneme: yandan uzun yuvarlak taban kalça hizasında → fallik okunuyordu; düzeltildi)
  const SOLE = [[-2.2, 2.5], [-2.4, 5], [-1.6, 8], [-2.9, 12], [-3, 15], [-1.8, 17.6], [.8, 18.4], [3.1, 17.2], [3.8, 13.5], [2.7, 9], [2.5, 5], [1.9, 2.5], [0, 1.6]];
  const sandal = (G) => { G.part(g => spline(g, SOLE, true, .7), { fill: '#D9B57A', outline: FR.black, olW: .25 });
    G.paint(g => { g.moveTo(-2.3, 6); g.lineTo(2.5, 6.4); g.moveTo(-2.8, 11.2); g.lineTo(3.2, 11.6); g.moveTo(-2.4, 6.4); g.lineTo(3.4, 12.8); g.moveTo(2.4, 6.4); g.lineTo(-2.8, 12.6); g.moveTo(-.2, 14.8); g.lineTo(.3, 17.6); }, '#5A3A22', .45, false); };

  // P007 · geniş · B01 · Vazo zemininden saraya: kapıdan dışa açılan sıva maskesi (kapı A); koridorda tomarlı Epaphroditos
  //   B01@sarayı: plan içinde fresk geçişi (sıva maskesi saray kapısından dışa, saydam karışım yok)
  //   B01@adam: Epaphroditos sütunun arkasından çıkar · B01@tomarlarıyla: koridorda yürür (adım çözücü) · B01@Epaphroditos: durur, başını çevirir
  plan('P007', (ctx, st) => {
    const t = st.t, tS = PE('P007', 0), u = E.sine(st.p), m = ramp(t, tS, tS + .6, E.lin);
    if (m <= 0) aVase(ctx, t, u);
    else if (m >= 1) aFresco(ctx, t, u);
    else plasterWipe(ctx, c => aVase(c, t, u), c => aFresco(c, t, u), m, .52, .5);
    S1.post(ctx, m);
  }, S1.O());

  // P008 · yakın · B02 · Epaphroditos'un siluet profili; ön kolunda altın halka (azatlı)
  //   B02@köleydi: aynı profil bir an kil renginde (köle) sonra siluete döner (soldan sağa silinen renk, saydam karışım yok)
  //   (ara) B02@şimdi: başını kaldırır · B02@azatlı: halka parlar · (ara) B02@yazmanlarından: tomarı göğsüne çeker
  plan('P008', (ctx, st) => {
    const t = st.t, tK = PE('P008', 0), tA = PE('P008', 1), tSi = Wd('B02', 'şimdi'), tY = Wd('B02', 'yazmanlarından');
    S1.cam(ctx, lerp(900, 930, E.sine(st.p)), lerp(640, 620, E.sine(st.p)), lerp(1.0, 1.05, E.sine(st.p)));
    S1.fresco(ctx, 'S1P8', { top: 120, dado: 1300, base: 1400, phase: -120, mod: [['red', 900], ['vista', 220], ['ochre', 600]] });
    const up = ramp(t, tSi - .1, tSi + .6, E.io2), pull = ramp(t, tY - .1, tY + .6, E.io2);
    const s = 12, x = 900, fl = 1720;
    const p = { head: -.06 * up, neck: -.03 * up, shN: .55 + .1 * pull, elN: 1.75 + .15 * pull };
    const f = epa(x, fl, s, 1, p);
    S1.fig(ctx, f);
    S1.ring(ctx, f, ramp(t, tA - .1, tA + .4, E.out2) * (1 - ramp(t, tA + 1.2, tA + 2.4, E.io2) * .6));
    // köle anı: kil rengi figür soldan sağa siler, sonra geri çekilir
    const k = ramp(t, tK - .1, tK + .3, E.io2) * (1 - ramp(t, tK + .95, tK + 1.3, E.io2));
    if (k > 0) {
      const fc = { ...f, sty: STY_EPK, lk: { ...LK_EPA, rf: true, smooth: true, bfHair: undefined, robeCol: '#7A3A22', himCol: '#5E2C18' }, extra: S1.scrolls() };
      shadedFigure(ctx, fc, { noDraw: true });
      const T = ctx.getTransform(), a = T.transformPoint(new DOMPoint(x - 12 * s, 0)), b = T.transformPoint(new DOMPoint(x + 30 * s, 0));
      ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.beginPath(); ctx.rect(0, 0, lerp(a.x, b.x, k), CH); ctx.clip(); ctx.drawImage(LY.fig, 0, 0); ctx.restore();
    }
    S1.post(ctx, 1);
  }, S1.O());

  // P011 · orta · B05 · Saray avlusu: Epaphroditos ayakkabıcı köleyi bir alıcıya verir
  //   (ara) B05@yaramaz: Epaphroditos eliyle köleyi gösterir · (ara) B05@bulduğu: köle başını eğer
  //   B05@satıyor: alıcı döner, köleyi götürür (ikisi sağa yürür; adım çözücü)
  plan('P011', (ctx, st) => {
    const t = st.t, tS = PE('P011', 0), tY = Wd('B05', 'yaramaz'), tB = Wd('B05', 'bulduğu');
    S1.cam(ctx, lerp(940, 980, E.sine(st.p)), 560, lerp(1.12, 1.16, E.sine(st.p)));
    S1.fresco(ctx, 'S1AVLU', { top: 330, dado: 780, base: 880, phase: 40, mod: [['ochre', 420], ['vista', 140], ['red', 380], ['vista', 140]] });
    // avlu: gök (krem) ve saksıda küçük defne
    ctx.fillStyle = FR.creamD; ctx.fillRect(140, 820, 90, 60); ctx.strokeStyle = FR.black; ctx.lineWidth = 2; ctx.strokeRect(140, 820, 90, 60);
    ctx.fillStyle = FR.green; for (let k = 0; k < 9; k++) { ctx.beginPath(); ctx.ellipse(185 + Math.sin(k * 2.1) * 38, 760 - k * 12 + Math.sin(t * 1.2 + k) * 2, 12, 26, k - 4, 0, TAU); ctx.fill(); }
    const s = 4.8, fl = 880;
    // Epaphroditos solda; 'yaramaz'da kolu köleyi gösterir (avuç açık, dirsek bükük)
    const g = ramp(t, tY - .2, tY + .4, E.io2) * (1 - ramp(t, tS + .6, tS + 1.4, E.io2) * .7);
    const fE = epa(640, fl, s, 1, { shF: .2 + .5 * g, elF: .5 - .2 * g, handF: 'open', mouthOpen: S1.talk(t, tY - .6, tS) * .7 });
    epaDraw(ctx, fE);
    // alıcı ve köle: 'satıyor'da ikisi döner (profil dönüşü) ve sağa yürür
    const go = ramp(t, tS + .25, st.end + .5, E.lin), turn = S1.turnK(t, tS - .05, .3);
    const xb = lerp(1340, 1700, go), xs = lerp(1020, 1380, go), bow = ramp(t, tB - .1, tB + .5, E.io2);
    ctx.save(); S1.flipAt(ctx, xs, turn);
    frWalk(ctx, t, xs, s, -1, LK_AYK, aykX({ fl, stand: go > 0 ? 0 : 1, dist: -xs * Math.sign(turn), lean: .03, neck: .18 * bow, head: .15 * bow, hold: { N: sandal }, p: { handN: 'fist', handF: 'flat', shN: .55, elN: 1.75 } }));
    ctx.restore();
    ctx.save(); S1.flipAt(ctx, xb, turn);
    frWalk(ctx, t, xb, s * 1.14, -1, S1.frLK(2, { himCol: '#5A2848', robeCol: '#2A2228', beard: 'short' }), { fl, stand: go > 0 ? 0 : 1, dist: -xb * Math.sign(turn), lean: .04, p: { handN: 'fist', shN: go > 0 ? .4 : .2, elN: 1.2 } });
    ctx.restore();
    S1.post(ctx, 1);
  }, S1.O());

  // kapı (çift kanat) duvarda: open 0..1; içerisi sıcak okra
  function bigDoor(ctx, cx, y0, w, h, open) {
    brushRect(ctx, cx - w / 2 - 26, y0 - 26, w + 52, h + 26, FR.ochreD, 91, { strokes: false });
    const g = ctx.createLinearGradient(0, y0, 0, y0 + h); g.addColorStop(0, '#E9B866'); g.addColorStop(1, '#C98E3E');
    ctx.fillStyle = g; ctx.fillRect(cx - w / 2, y0, w, h);
    S1.doorLeaf(ctx, cx - w / 2, y0, w / 2, h, open, 1); S1.doorLeaf(ctx, cx + w / 2, y0, w / 2, h, open, -1);
  }
  // P012 · geniş · B06 · Sarayın imparatorluk kanadı: ayakkabıcı şimdi imparatorun adamlarının arasında, elinde sandalet
  //   (ara) B06@adamları: adamlar başını kapıya çevirir · B06@alıyor: kapı açılır · (ara) B06@adam: ayakkabıcı kapıdan çıkar
  //   B06@ayakkabıcısı: başı dik, elinde sandalet, adamların arasından yürür
  plan('P012', (ctx, st) => {
    const t = st.t, tA = PE('P012', 0), tY = PE('P012', 1), tM = Wd('B06', 'adamları'), tAd = Wd('B06', 'adam');
    S1.cam(ctx, lerp(960, 930, E.sine(st.p)), 540, lerp(.95, 1.0, E.sine(st.p)));
    S1.fresco(ctx, 'S1IMP', { top: 160, dado: 800, base: 900, phase: -160, mod: [['red', 620], ['vista', 150], ['red', 620], ['vista', 150]] });
    const op = ramp(t, tA - .1, tA + .9, E.io2);
    bigDoor(ctx, 960, 420, 240, 480, op);
    for (const x of [640, 1280]) lampStand(ctx, x, FL + 10, 300, t + x * .01, 1);
    const s = 4.2, lk = ramp(t, tM - .1, tM + .5, E.io2);
    // imparatorun adamları: kapının iki yanında ayakta, farklı duruş (sıra değil)
    S1.fig(ctx, frF(470, FL, s, 1, 0, { head: .05 * lk, neck: .03 * lk, shN: .1, elN: .4 }));
    S1.fig(ctx, frF(1460, FL, s * 1.02, -1, 3, { head: .06 * lk, shN: .05, elN: .5, shF: .15, elF: .3 }));
    S1.fig(ctx, frF(1700, FL, s * .98, -1, 2, { head: -.02 + .04 * lk, shN: .2, elN: .9, handN: 'flat' }));
    // ayakkabıcı: 'adam'da kapıdan çıkar, sola yürür; başı dik; elinde sandalet
    if (t > tAd - .4) {
      const go = ramp(t, tAd - .4, st.end + .4, E.lin), x = lerp(1000, 640, go), up = ramp(t, tY - .2, tY + .4, E.io2);
      frWalk(ctx, t, x, s, -1, LK_AYK, aykX({ stand: 0, lean: .02 - .04 * up, neck: -.05 * up, head: -.1 * up, hold: { N: sandal }, p: { shN: .55, elN: 1.75, handN: 'fist' } }));
    }
    S1.post(ctx, 1);
  }, S1.O());

  // P013 · yakın · B07 · Epaphroditos ayakkabıcıya saygıyla baş eğer (dizden değil), elinde tomar
  //   (ara) B07@efendiyi: baş eğilir · B07@sorsa: arkada bir köle kapıdan bakar · B07@danışıyor: Epaphroditos ayakkabıcının yanına oturur
  plan('P013', (ctx, st) => {
    const t = st.t, tSo = PE('P013', 0), tD = PE('P013', 1), tE = Wd('B07', 'efendiyi');
    S1.cam(ctx, lerp(980, 1000, E.sine(st.p)), lerp(520, 560, ramp(t, tD - .2, tD + 1)), lerp(1.55, 1.6, E.sine(st.p)));
    S1.fresco(ctx, 'S1P13', { top: 100, dado: 860, base: 960, phase: -300, mod: [['ochre', 520], ['vista', 160], ['red', 520], ['vista', 160]] });
    const fl = 960, s = 5.4;
    // arkada kapı aralığı: 'sorsa'da bir köle başını uzatır
    brushRect(ctx, 600, 300, 150, 560, '#3A2A20', 7, { strokes: false });
    const pk = ramp(t, tSo - .2, tSo + .5, E.out2) * (1 - ramp(t, tD - .6, tD, E.io2));
    ctx.save(); ctx.beginPath(); ctx.rect(600, 300, 150, 560); ctx.clip();
    S1.fig(ctx, frF(lerp(560, 640, pk), fl - 30, s * .8, 1, 1, { neck: .1, head: .05, shN: .1, elN: .3 }, { lk: { garment: 'short', himation: false } }), { tint: 'rgba(40,28,20,.35)' });
    ctx.restore();
    brushLine(ctx, [600, 300], [600, 860], FR.ochreD, 8, 3); brushLine(ctx, [750, 300], [750, 860], FR.ochreD, 8, 4);
    // sıra (bank) ve oturan ayakkabıcı (sağda, sola bakar), elinde sandalet
    ctx.fillStyle = '#5A3A26'; ctx.fillRect(860, fl - 150, 760, 22); ctx.fillRect(880, fl - 128, 20, 128); ctx.fillRect(1580, fl - 128, 20, 128);
    const fA = S1.sitF(1420, fl, s, -1, LK_AYK, { mouthFlat: true, head: -.04, shN: .6, elN: 1.7, handN: 'fist' }, { sty: STY_FR, seed: 44, hh: 27, fx: 24, extra: apron });
    fA.hold = { N: sandal }; S1.fig(ctx, fA);
    // Epaphroditos: 'efendiyi'de baş eğer (gövde dik); 'danışıyor'da sıranın sol ucuna oturur
    const bw = ramp(t, tE - .15, tE + .5, E.io2) * (1 - .6 * ramp(t, tD, tD + .8, E.io2)), sit = ramp(t, tD - .1, tD + .9, E.io2);
    const fSt = epa(800, fl, s, 1, {}), fSi = S1.sitF(960, fl, s, 1, LK_EPA, {}, { sty: STY_FR, fx: 20 });
    const hip = lerp(0, 1.5, sit), kn = lerp(0, 1.5, sit);
    const low = ramp(t, tD - .3, tD + .6, E.io2), lis = ramp(t, tD + .4, tD + 1, E.io2);
    const f = { ...fSt, x: lerp(800, 960, sit), y: lerp(fSt.y, fSi.y, sit), p: { ...fSt.p, shN: .55 - .45 * low, elN: 1.75 - 1.2 * low, torso: .03 + .1 * Math.sin(sit * PI) + .1 * lis, neck: .22 * bw + .12 * lis, head: .2 * bw + .06 * lis, hipN: hip, knN: kn, hipF: hip, knF: kn, ankN: 0, ankF: 0, mouthOpen: S1.talk(t, tD + .1, st.end) * .6 } };
    f.ik = sit < .02 ? fSt.ik : { fN: [lerp(fSt.ik.fN[0], fSi.ik.fN[0], sit), fl - 3 - 3 * s * (1 - sit), 0], fF: [lerp(fSt.ik.fF[0], fSi.ik.fF[0], sit), fl - 3 - 3 * s * (1 - sit), 0] };
    epaDraw(ctx, f);
    S1.post(ctx, 1);
  }, S1.O());

  // diz çöken adam: gövde dik, uyluk dik, incik geriye yerde (secde/rükû değil). k 0..1 ayakta → diz çökmüş
  function kneelF(x, fl, s, dir, k, p, o = {}) {
    const fS = frF(x, fl, s, dir, 2, {}, o), yK = fl - 26 * s;
    const f = { ...fS, y: lerp(fS.y, yK, k), p: { ...fS.p, hipN: 0, knN: lerp(0, PI / 2 - .05, k), hipF: 0, knF: lerp(0, PI / 2 - .08, k), ankN: lerp(0, -PI * .93, k), ankF: lerp(0, -PI * .93, k), torso: .04, ...p } };
    f.ik = k < .01 ? fS.ik : undefined;
    return f;
  }
  // kese (Fable D1: espri görünsün): büyük, ağzı 'milyon'da açılır ve taşar; sikkeler ağızdan yere dökülüp yığın olur.
  // Sikkeler rastgele değil düzgün yığın (üst üste sıra): iki nokta + yay (gülen surat) dizilişi oluşmaz.
  function purse(ctx, x, y, op, t) {
    ctx.save(); ctx.translate(x, y); const k = 2.1; ctx.scale(k, k);
    ctx.fillStyle = '#6A4A2E'; ctx.strokeStyle = FR.black; ctx.lineWidth = 2.4 / k;
    // çuval kese: şişkin gövde, büzülmüş boyun (ip bağı), üstte kumaş fırfırı (çömlek okunmasın; gülen ağız çizgisi yok)
    const nk = 9 + 9 * op;
    ctx.beginPath(); ctx.moveTo(-30, 0); ctx.bezierCurveTo(-54, -8, -50, -40, -nk, -48); ctx.lineTo(-nk - 8, -60); ctx.lineTo(-nk + 2, -56); ctx.lineTo(-4, -63); ctx.lineTo(4, -57); ctx.lineTo(nk - 2, -62); ctx.lineTo(nk + 8, -58); ctx.lineTo(nk, -48);
    ctx.bezierCurveTo(50, -40, 54, -8, 30, 0); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.strokeStyle = 'rgba(30,18,10,.55)'; ctx.lineWidth = 1.4 / k; for (const dx of [-22, -6, 12]) { ctx.beginPath(); ctx.moveTo(dx * .4, -46); ctx.quadraticCurveTo(dx, -26, dx * .9, -4); ctx.stroke(); }
    ctx.strokeStyle = FR.ochreD; ctx.lineWidth = 3.4 / k; ctx.beginPath(); ctx.moveTo(-nk - 1, -49); ctx.lineTo(nk + 1, -49); ctx.moveTo(nk, -49); ctx.quadraticCurveTo(nk + 10, -44, nk + 8, -34); ctx.stroke();
    const coin = (cx, cy) => { ctx.beginPath(); ctx.ellipse(cx, cy, 7, 2.6, 0, 0, TAU); ctx.fill(); ctx.stroke(); };
    ctx.fillStyle = FR.gold; ctx.strokeStyle = FR.goldD; ctx.lineWidth = 1.2 / k;
    if (op > 0) {
      // ağızda taşan tepe: üst üste yatay sikke sıraları (tümsek biçimi)
      const rows = [[-20, -64, 6], [-14, -69, 5], [-8, -74, 4], [-2, -79, 3]];
      rows.forEach(([x0, yy, n], r) => { const a = clamp((op - r * .12) / .35); if (a <= 0) return; for (let i = 0; i < n; i++) coin(x0 + i * 10 + (r % 2) * 2, yy - (1 - a) * 12); });
      // yere dökülen yığınlar (sağda ve solda, alçak sıralar)
      const sp = clamp((op - .35) / .65);
      for (const [px, n0] of [[52, 5], [-58, 4]]) for (let r = 0; r < 3; r++) { const n = n0 - r; for (let i = 0; i < n; i++) { const a = clamp(sp * 3 - r - i * .15); if (a <= 0) continue; coin(px + (i - n / 2) * 10 + r * 4, -2 - r * 5 - (1 - a) * 30); } }
    }
    ctx.restore();
  }
  // P014 · orta · B08 · Bir adam Epaphroditos'un dizlerine kapanır, ağlar
  //   Fable [1] (engelleyici, düzeltildi): adam efendiden ~190 px solda diz çöker; aralarında açık zemin. Başı öne eğik, elleri KENDİ yüzünde (ağlar), uzanmaz.
  //   (ara) B08@biri: adam soldan gelir · B08@kapanıp: diz çöker; Epaphroditos tomarı indirip yarım adım geri çekilir · (ara) B08@ağlıyor: omuzlar sarsılır, eller yüze
  //   B08@milyon: büyük kese ağzından taşar, sikkeler yere dökülür (zengin adam: okra himation)
  plan('P014', (ctx, st) => {
    const t = st.t, tK = PE('P014', 0), tM = PE('P014', 1), tB = Wd('B08', 'biri'), tAg = Wd('B08', 'ağlıyor');
    S1.cam(ctx, lerp(980, 1010, E.sine(st.p)), 600, lerp(1.25, 1.3, E.sine(st.p)));
    S1.fresco(ctx, 'S1P14', { top: 160, dado: 800, base: 900, phase: -40, mod: [['red', 480], ['vista', 140], ['ochre', 360], ['vista', 140]] });
    lampStand(ctx, 1560, FL + 10, 300, t, 1);
    const s = 4.8, back = ramp(t, tK - .1, tK + .7, E.io2);
    // Epaphroditos sağda, sola bakar; 'kapanıp'ta tomarı indirir ve yarım adım geri çekilir (şaşkınlık P016'ya bağ)
    const fE = epa(lerp(1250, 1300, back), FL, s, -1, { head: .08 - .06 * back, neck: .05, shN: .55 - .45 * back, elN: 1.75 - 1.25 * back, torso: -.04 * back });
    epaDraw(ctx, fE);
    // kese: adamın arkasında (solda), büyük
    purse(ctx, 690, FL - 2, ramp(t, tM - .15, tM + .9, E.out2), t);
    // adam: 'biri'de soldan yürür, 'kapanıp'ta diz çöker (kalça x 960; efendinin önü x ≈ 1200 → arada açık zemin)
    const RICH = { himCol: '#B8862E', robeCol: '#3A2E26' };
    const go = ramp(t, tB - .3, tK - .1, E.lin), x = lerp(700, 960, go), k = ramp(t, tK - .1, tK + .6, E.io2);
    const cr = ramp(t, tAg - .15, tAg + .35, E.io2), cry = cr * Math.sin(t * 19) * .03;
    if (k <= 0) frWalk(ctx, t, x, s, 1, S1.frLK(2, RICH), { stand: ramp(t, tK - .5, tK - .1, E.io2), lean: .08, p: { head: .12, neck: .1 } });
    else { const f = kneelF(960, FL, s, 1, k, { torso: .12 + .1 * cr + cry, neck: .3 + .1 * cr + cry, head: .3 + .1 * cr, handN: 'flat', handF: 'flat', mouthFlat: true }, { lk: RICH });
      const { J, M } = joints(ctx, f), face = headPt(ctx, J, M, [3.5, -4]), kn = jointPt(ctx, M, J.LN.knee), hip = jointPt(ctx, M, J.hip);
      const rest = [lerp(hip[0], kn[0], .75), kn[1] - 3 * s];
      f.ik = { hN: lerp2(rest, [face[0] + 1.5 * s, face[1] + 2.5 * s], cr), hF: lerp2([rest[0] - 4, rest[1] + 4], [face[0] + .5 * s, face[1] + 3.5 * s], cr) };
      S1.fig(ctx, f); }
    S1.post(ctx, 1);
  }, S1.O());

  // P016 · yakın · B10 · Epaphroditos'un şaşkın profili, adama eğilir
  //   (ara) B10@şaşkınlıkla: göz açılır, kaş kalkar · B10@zavallı: eli adamın omzuna değmeden durur · (ara) B10@dayandın: ağız konuşur, el geri çekilir
  plan('P016', (ctx, st) => {
    const t = st.t, tZ = PE('P016', 0), tS = Wd('B10', 'şaşkınlıkla'), tD = Wd('B10', 'dayandın');
    S1.cam(ctx, lerp(900, 930, E.sine(st.p)), 470, lerp(1.7, 1.78, E.sine(st.p)));
    S1.fresco(ctx, 'S1P14', { top: 160, dado: 800, base: 900, phase: -40, mod: [['red', 480], ['vista', 140], ['ochre', 360], ['vista', 140]] });
    const s = 4.8, sur = ramp(t, tS - .1, tS + .4, E.out3), lean = ramp(t, tS, tZ, E.io2);
    // adam (diz çökmüş, sağ altta; başı eğik)
    const fK = kneelF(1010, FL, s, 1, 1, { neck: .25, head: .2 + .02 * Math.sin(t * 4), handN: 'open', mouthFlat: true }, { lk: { himCol: '#B8862E', robeCol: '#3A2E26' } }); // P014'teki zengin adamla aynı giysi
    S1.fig(ctx, fK);
    const shK = S1.jp(ctx, fK); const sh = shK.p(shK.J.shoulder);
    // Epaphroditos: eğilir; eli omza uzanır ve bir karış kala durur
    const reach = ramp(t, tZ - .4, tZ + .25, E.out3) * (1 - .5 * ramp(t, tD, tD + .8, E.io2));
    const f = epa(1220, FL, s, -1, { torso: .18 * lean, neck: .12 + .1 * lean, head: .06 - .1 * sur, eyeWide: .5 * sur, browUp: .8 * sur, mouthOpen: S1.talk(t, Wd('B10', 'sormuş'), st.end) * .5, handF: 'open', shN: .12, elN: .5, handN: 'flat' }, { noScroll: true });
    f.ik = { ...f.ik, hF: lerp2([1200, FL - 22 * s], [sh[0] + 24 * s, sh[1] - 5 * s], reach) };
    epaDraw(ctx, f);
    S1.post(ctx, 1);
  }, S1.O());

  // P018 · geniş · C01 · Saray koridoru gece (açık tonda); fısıldaşan iki siluet uzakta
  //   (ara) C01@yanlış: biri ötekinin kulağına eğilir · C01@söz: siluetler ayrılır, iki yöne yürür
  plan('P018', (ctx, st) => {
    const t = st.t, tS = PE('P018', 0), tY = Wd('C01', 'yanlış');
    S1.cam(ctx, lerp(960, 990, E.sine(st.p)), 540, lerp(1.0, 1.06, E.sine(st.p)));
    S1.fresco(ctx, 'S1GECE', { top: 150, dado: 800, base: 900, phase: 200, mod: [['red', 500], ['vista', 140], ['ochre', 330], ['vista', 140]] });
    const s = 3.4, lean = ramp(t, tY - .2, tY + .5, E.io2) * (1 - ramp(t, tS - .1, tS + .2));
    const go = ramp(t, tS, st.end + .6, E.lin);
    if (go <= 0) {
      S1.fig(ctx, frF(930, FL, s, 1, 0, { torso: .14 * lean, neck: .2 * lean, head: .1 * lean, shN: -.05, elN: .25, mouthOpen: .1 * lean * Math.abs(Math.sin(t * 9)) }));
      S1.fig(ctx, frF(1060, FL, s * 1.02, -1, 3, { neck: .05, head: .04, shN: -.05, elN: .2 }));
    } else {
      frWalk(ctx, t, lerp(930, 560, go), s, -1, S1.frLK(0), { lean: .06, dist: lerp(930, 560, go) });
      frWalk(ctx, t, lerp(1030, 1420, go), s * 1.02, 1, S1.frLK(3), { lean: .06 });
    }
    for (const cx of [300, 1620]) frColumn(ctx, cx, 120, FL + 30, 70);
    lampStand(ctx, 620, FL + 10, 300, t, 1); lampStand(ctx, 1360, FL + 10, 300, t + 1.1, 1);
    S1.night(ctx, .45);
    // kandil ışığı gece tonunun üstünde sıcak kalır
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, 642, FL - 312, 260, 'rgba(255,170,90,.16)'); glow(ctx, 1382, FL - 312, 260, 'rgba(255,170,90,.16)'); ctx.restore();
    S1.post(ctx, 1);
  }, S1.O());
})();
