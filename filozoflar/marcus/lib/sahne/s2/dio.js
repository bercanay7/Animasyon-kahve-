// DIO seti, SAHİP-2: P046, P052 (+ P036'nın ikinci yarısı Dio'nun rulosu: window.s2dio_rulo). Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Ortak takım: window.s2cadir_K (lib/sahne/s2/cadir.js).
// Dio'nun masası: fresk duvarlı oda (çadır değil), yaşlı sakallı Dio (LK_DIO), kandil masanın sol ucunda (Marcus'unki sağda), papirüs daha geniş ve satırlar daha sık (Marcus'un defterinden ayrışsın).
// Yazı künye düzeyinde: Dio'nun kendi Yunancası (kaynak/metin/dio_72_73_yunanca_loeb1927.txt; büyük harfe çevrildi, aksan ve OCR gürültüsü atıldı):
//   72.24 (00650–00665): konuşma; 72.27.1 (00679–00682): ἀχάριστον; 72.29.2 (00759–00764): μηδὲν ἀναγνούς … μισῆσαι.
'use strict';
(() => {
  const K = () => window.s2cadir_K;
  const LINES = {
    konusma: ['ΕΓΩ ΓΟΥΝ ΕΝ ΜΟΝΟΝ Ω ΣΥΣΤΡΑΤΙΩΤΑΙ', 'ΔΕΔΟΙΚΑ ΜΗ ΗΤΟΙ ΑΥΤΟΣ ΕΑΥΤΟΝ ΑΠΟΚΤΕΙΝΗΙ', 'ΜΕΓΑ ΓΑΡ ΜΟΥ ΑΘΛΟΝ ΚΑΙ ΤΟΥ ΠΟΛΕΜΟΥ', 'ΚΑΙ ΤΗΣ ΝΙΚΗΣ ΑΦΑΙΡΗΣΕΤΑΙ ΤΙ ΔΕ ΤΟΥΤΟ ΕΣΤΙΝ', 'ΑΔΙΚΗΣΑΝΤΑ ΑΝΘΡΩΠΟΝ ΑΦΕΙΝΑΙ'],
    nankor: ['ΤΑΥΤΑ ΜΕΝ Ο ΜΑΡΚΟΣ ΚΑΙ ΠΡΟΣ ΤΟΥΣ ΣΤΡΑΤΙΩΤΑΣ', 'ΕΙΠΕ ΚΑΙ ΠΡΟΣ ΤΗΝ ΓΕΡΟΥΣΙΑΝ ΕΓΡΑΨΕΝ ΟΥΔΕΝ', 'ΟΥΔΑΜΟΥ ΤΟΝ ΚΑΣΣΙΟΝ ΚΑΚΗΓΟΡΗΣΑΣ ΠΛΗΝ ΟΤΙ', 'ΑΧΑΡΙΣΤΟΝ ΑΥΤΟΝ ΣΥΝΕΧΩΣ ΑΠΕΚΑΛΕΙ'],
    nefret: ['ΚΑΙΤΟΙ Ο ΜΑΡΚΟΣ ΠΑΝΤΑ ΤΑ ΓΡΑΜΜΑΤΑ', 'ΤΑ ΕΝ ΤΟΙΣ ΚΙΒΩΤΙΟΙΣ ΕΥΡΕΘΕΝΤΑ ΔΙΕΦΘΕΙΡΕ', 'ΜΗΔΕΝ ΑΝΑΓΝΟΥΣ ΙΝΑ ΜΗΔ ΟΝΟΜΑ ΤΙΝΩΝ', 'ΤΩΝ ΕΠΙΒΟΥΛΩΝ ΜΑΘΗΙ ΚΑΚ ΤΟΥΤΟΥ ΚΑΙ', 'ΑΚΩΝ ΑΥΤΟΥΣ ΑΝΑΓΚΑΣΘΗΙ ΜΙΣΗΣΑΙ'],
  };
  // eski satırlar (rulonun üst kısmında, soluk; okunmaz boyda)
  const OLD = 9, LH = 24, LS = .26, DY = 44, X0 = 90, Y0 = 40 + OLD * 30;
  const DM = new DOMMatrix().translate(330, 330).scale(1, .6).rotate(3.5);
  const dp = (x, y) => { const q = DM.transformPoint(new DOMPoint(x, y)); return [q.x, q.y]; };
  const lineX = (s, p) => X0 + MAR.dipX(s, LH, p, LS);
  // rulo: key metin; prog: son satırın yazılma oranı (öncekiler tam); under: altı çizilen kelimenin çizgi oranı {li, from, to, p}; pen: {lift, dip}
  function rulo(ctx, t, key, prog, o = {}) {
    const L = LINES[key], n = L.length, M0 = ctx.getTransform();
    ctx.save(); ctx.setTransform(M0.multiply(DM));
    ctx.fillStyle = '#8E5E3E'; ctx.fillRect(-2400, -2400, 6400, 6000); // koyu ceviz masa (Marcus'unki açık)
    { const r = rng(14); ctx.strokeStyle = 'rgba(70,40,20,.25)'; ctx.lineWidth = 3; for (let i = 0; i < 30; i++) { const y = -480 + i * 46 + r() * 10; ctx.beginPath(); ctx.moveTo(-600, y); ctx.bezierCurveTo(200, y + 16, 900, y - 12, 2200, y + 4); ctx.stroke(); } }
    ctx.fillStyle = 'rgba(60,35,15,.3)'; ctx.fillRect(-50, 26, 1380, 740);
    ctx.fillStyle = '#EADBB0'; ctx.fillRect(0, 0, 1300, 720);
    { const r = rng(15); ctx.lineWidth = 2; for (let i = 0; i < 80; i++) { const y = r() * 720; ctx.strokeStyle = `rgba(150,120,70,${.08 + r() * .08})`; ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(1300, y + (r() - .5) * 4); ctx.stroke(); } }
    for (const [x, sg] of [[0, -1], [1300, 1]]) { const g = ctx.createLinearGradient(x, 0, x + sg * 64, 0); g.addColorStop(0, '#C9AF78'); g.addColorStop(.5, '#EAD8A8'); g.addColorStop(1, '#A88C5A'); ctx.fillStyle = g; ctx.fillRect(Math.min(x, x + sg * 64), -14, 64, 748); }
    MAR.oldColumn(ctx, X0, 40, OLD, 12, 70);
    MAR.oldColumn(ctx, 700, 40, OLD, 12, 90);
    L.forEach((s, i) => { const p = i < n - 1 ? 1 : clamp(prog); if (p > 0) dipinto(ctx, s, X0, Y0 + i * DY + LH / 2, LH, { col: '#2A1A10', align: 'left', p, w: .08, ls: LS, seed: 40 + i }); });
    if (o.under) { const u = o.under, s = L[u.li], a = X0 + MAR.dipX(s, LH, u.from / [...s].length, LS), b = X0 + MAR.dipX(s, LH, u.to / [...s].length, LS), yy = Y0 + u.li * DY + LH + 8;
      if (u.p > 0) { ctx.strokeStyle = '#2A1A10'; ctx.lineWidth = 3.2; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(a, yy); for (let k = 1; k <= 12; k++) { const q = k / 12 * u.p; ctx.lineTo(lerp(a, b, q), yy + Math.sin(q * 9) * 1.2); } ctx.stroke(); }
      o._uTip = [lerp(a, b, clamp(u.p)), yy]; }
    // hokka (sağ üst köşede, kâğıdın dışında)
    ctx.fillStyle = '#3A2A20'; ctx.beginPath(); ctx.ellipse(1420, 40, 40, 26, 0, 0, TAU); ctx.fill(); ctx.fillStyle = '#1E140E'; ctx.beginPath(); ctx.ellipse(1420, 34, 22, 13, 0, 0, TAU); ctx.fill();
    ctx.restore();
    // kalem ucu (sahne koordinatında)
    const li = n - 1, s = L[li], pp = clamp(prog);
    let tip = o._uTip ? dp(...o._uTip) : dp(lineX(s, pp), Y0 + li * DY + LH * .5 + Math.sin(pp * [...s].length * TAU) * LH * .2);
    if (o.dip > 0) tip = lerp2(tip, dp(1420, 30), Math.sin(clamp(o.dip) * PI));
    return { tip, lift: o.lift || 0, dp };
  }
  window.s2dio_rulo = rulo;
  // rulo planı: kamera kalemi izler, kandil sol üstte, el (MAR.fistPen; Dio'nun yeni açık kahve)
  function ruloSahne(ctx, t, u, key, prog, o = {}) {
    baseT(ctx);
    const pre = { under: o.under }, n = LINES[key].length, s = LINES[key][n - 1];
    const tip0 = dp(lineX(s, clamp(prog)), Y0 + (n - 1) * DY);
    const z = o.z || 1.5;
    const mid = dp(650, Y0 + (n - 1) * DY); camAt(ctx, lerp(mid[0], tip0[0], .3) + lerp(-20, 20, E.sine(u)) + (o.cx || 0), tip0[1] + 40 + (o.cy || 0), z + .06 * E.sine(u));
    const R = rulo(ctx, t, key, prog, { ...pre, dip: o.dip });
    const lp = dp(-30, -120);
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, lp[0] + 120, lp[1] + 140, 800, 'rgba(255,214,150,.6)'); ctx.restore();
    MAR.oilLamp(ctx, lp[0], lp[1], 1.3, t, { br: 1, R: 280 });
    const tw = [R.tip[0], R.tip[1] - 16 * (o.lift || 0)];
    MAR.fistPen(ctx, tw, Math.atan2(.5, .86) + .04 * Math.sin(t * 1.3), .95);
    return R;
  }
  window.s2dio_ruloSahne = ruloSahne;
  const room = ctx => { MAR.frescoWall(ctx, 's2dio', { dado: 790, base: 900, top: 120, phase: -40, mod: [['red', 380], ['ochre', 380], ['vista', 140]] }); MAR.mosaicFloor(ctx, 900, 1100, 5); };

  // P046 · yakın · E07 · Dio masasında yazar ('nefret' satırı; künye)
  //   'Dio'da Dio başını kaldırır; E07@nedenini: kalemi hokkaya batırır; 'adlarını'da yazar; E07@nefret: kalem durur
  plan('P046', (ctx, st) => {
    const t = st.t, u = st.p, tN = PE('P046', 0), tF = PE('P046', 1), tA = Wd('E07', 'adlarını');
    baseT(ctx); camAt(ctx, lerp(930, 960, E.sine(u)), lerp(560, 575, E.sine(u)), lerp(1.7, 1.78, E.sine(u)));
    room(ctx);
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 1150, 600, 760, 'rgba(255,214,150,.45)'); ctx.restore();
    const dip = ramp(t, tN - .2, tN + 1.1, E.lin), wr = ramp(t, tA - .3, tA + .2, E.io2) * (1 - ramp(t, tF + .1, tF + .4, E.io2));
    const R = K().seatedAt(ctx, t, { lk: K().LK_DIO, x: 700, write: wr, up: .3 * (1 - ramp(t, tN - .6, tN, E.io2)), lines: .3 + .5 * ramp(t, tA, tF, E.lin), penTo: [[700 + 470, 900 - 236 - 46], Math.sin(dip * PI)] });
    MAR.oilLamp(ctx, 1150, 900 - 236 - 30, 1.25, t, { br: 1, R: 200 });
    void R;
  }, { over: (ctx, st) => kunye(ctx, 'Cassius Dio 72.29.2', st.lt, st.d) });

  // P052 · ayrıntı · E12 · Dio'nun rulosunda tek kelime: ἀχάριστον (72.27.1; künye düzeyinde)
  //   'Dio'ya'da kalem satırın başında; 'ad'da kelimeye gider; E12@nankör: kalem kelimenin altını çizer
  plan('P052', (ctx, st) => {
    const t = st.t, u = st.p, tN = PE('P052', 0), tA = Wd('E12', 'takıyordu'), tI = Wd('E12', 'isyancıdan');
    const p = ramp(t, tN - .1, tN + .9, E.io2);
    // kalem satır sonundan (yazı bitti) kelimenin başına iner: dip ile değil, prog=1 + under
    ruloSahne(ctx, t, u, 'nankor', 1, { z: 1.75, cx: -300 + 160 * ramp(t, tI - .3, tN, E.io2), cy: -10, under: { li: 3, from: 0, to: 9, p }, lift: 1 - ramp(t, tA - .4, tN - .05, E.io2) });
  });
})();
