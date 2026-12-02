// SARAY seti, SAHİP-1: P015, P016, P017, P018, P021, P023, P025. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Fresk yardımcıları: SEN.* (lib/sen.js).
// Yerel yardımcılar (önek yok, IIFE içinde): column (krem yivli sütun), throne (yüksek arkalıklı taht, yatay çubuksuz), lamp (söndürülebilir kandil ayağı),
//   seated (oturan figür yerleştirme), LK_NERY (genç imparator: düz öne taranmış saç, dolgun, sakalsız; karikatür birleşimi yok), LK_OLD1/2 (yaşlılar), LK_SEN8 (senatör togaları).
'use strict';
(() => {
  const FR = SEN.FR, STY_FR = SEN.STY_FR;
  const HAIR_NY = [[4.3, -9.9], [4.9, -11.2], [3.6, -13.1], [.8, -14.3], [-2.6, -14.1], [-5.4, -12.4], [-6.9, -9.6], [-7.1, -6.4], [-6.6, -3.6], [-5.4, -3.1], [-4.4, -4.8], [-3.4, -7.0], [-1.6, -8.6], [.6, -8.9], [1.8, -9.5], [3.2, -9.3]];
  const LK_NERY = { hairPts: HAIR_NY, bfHair: '#17100C', noBand: true, noCurls: true, eyeS: .8, jaw: true, thin: 1.12, garment: 'robe', himation: true, robeCol: '#3A2A26', himCol: '#4A3030', noHemBand: true };
  const LK_OLD1 = { old: true, hairPts: SEN.HAIR_SEN, bfHair: '#17100C', noBand: true, noCurls: true, eyeS: .82, garment: 'robe', himation: true, robeCol: '#3E3A30', himCol: '#54402E', noHemBand: true };
  const LK_OLD2 = { old: true, hairPts: HAIR_MOD, bfHair: '#17100C', noBand: true, noCurls: true, eyeS: .82, garment: 'robe', himation: true, robeCol: '#3A2C26', himCol: '#4A3C30', noHemBand: true };
  const TOGA = ['#4A3C30', '#3E3A30', '#54402E', '#463A2E', '#3A3428'];
  const lkSen = i => ({ ...(i % 2 ? LK_OLD1 : LK_OLD2), himCol: TOGA[i % TOGA.length], hairPts: [SEN.HAIR_SEN, HAIR_MOD][i % 2] });

  function wall(ctx, key, o = {}) { SEN.frescoWall(ctx, key, { dado: o.dado ?? 760, base: o.base ?? 860, top: o.top ?? 110, phase: o.phase || 0, mod: o.mod || [['red', 420], ['vista', 120], ['ochre', 320], ['vista', 120]] }); SEN.mosaicFloor(ctx, o.base ?? 860, 1300, o.seed || 7); }
  function column(ctx, x, y0, y1, w) {
    SEN.brushRect(ctx, x - w / 2, y0 + 30, w, y1 - y0 - 50, FR.cream, x | 0, { dens: .3, strokes: false });
    for (let i = 1; i < 4; i++) SEN.brushLine(ctx, [x - w / 2 + i * w / 4, y0 + 36], [x - w / 2 + i * w / 4, y1 - 24], 'rgba(150,120,80,.55)', 2, (x | 0) + i);
    SEN.brushRect(ctx, x - w * .7, y0, w * 1.4, 32, FR.creamD, (x | 0) + 9, { strokes: false }); SEN.brushRect(ctx, x - w * .65, y1 - 22, w * 1.3, 22, FR.creamD, (x | 0) + 11, { strokes: false });
    SEN.brushLine(ctx, [x - w / 2, y0 + 30], [x - w / 2, y1 - 22], FR.ochreD, 2, 3); SEN.brushLine(ctx, [x + w / 2, y0 + 30], [x + w / 2, y1 - 22], FR.ochreD, 2, 4);
  }
  // yüksek arkalıklı taht (yandan): arkalık oturanın arkasında; yatay çubuk yalnız oturak (haç okunmasın: arkalık dikmesinden kol çıkmaz)
  function throne(ctx, x, fl, seatH, dir, k = 1) {
    ctx.save(); ctx.fillStyle = '#3E2A1E'; ctx.strokeStyle = FR.ochreD; ctx.lineWidth = 2;
    const bx = x - dir * 70 * k, sy = fl - seatH;
    ctx.beginPath(); ctx.moveTo(bx - 12 * k, sy); ctx.quadraticCurveTo(bx - dir * 18 * k - 12 * k, sy - 150 * k, bx - dir * 30 * k, sy - 250 * k); ctx.lineTo(bx - dir * 10 * k, sy - 256 * k); ctx.quadraticCurveTo(bx + dir * 8 * k, sy - 140 * k, bx + 14 * k, sy); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.fillRect(Math.min(bx, x + dir * 70 * k) - 6, sy - 6, Math.abs(x + dir * 70 * k - bx) + 12, 20 * k); ctx.strokeRect(Math.min(bx, x + dir * 70 * k) - 6, sy - 6, Math.abs(x + dir * 70 * k - bx) + 12, 20 * k);
    for (const lx of [bx, x + dir * 62 * k]) { ctx.beginPath(); ctx.moveTo(lx - 8 * k, sy + 12); ctx.quadraticCurveTo(lx - 14 * k, sy + seatH * .5, lx - 6 * k, fl); ctx.lineTo(lx + 8 * k, fl); ctx.quadraticCurveTo(lx + 2 * k, sy + seatH * .5, lx + 8 * k, sy + 12); ctx.fill(); }
    ctx.fillRect(x + dir * 90 * k - 40 * k, fl - 16 * k, 80 * k, 16 * k);
    // kol dayanağı (arkalıktan öne, oturağın üstünde; arkalığın dikmesini kesmez) ve yeşil minder: taht okunsun, sandalye değil
    const ax0 = bx + dir * 8 * k, ax1 = x + dir * 66 * k, ay = sy - 70 * k;
    ctx.beginPath(); ctx.moveTo(ax0, ay); ctx.quadraticCurveTo((ax0 + ax1) / 2, ay - 10 * k, ax1, ay + 4 * k); ctx.lineTo(ax1, sy - 4); ctx.lineTo(ax1 - dir * 12 * k, sy - 4); ctx.lineTo(ax1 - dir * 12 * k, ay + 14 * k); ctx.lineTo(ax0, ay + 14 * k); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#6E7A55'; ctx.beginPath(); ctx.ellipse((bx + x + dir * 66 * k) / 2, sy - 10, Math.abs(x + dir * 66 * k - bx) / 2, 12 * k, 0, 0, TAU); ctx.fill();
    ctx.fillStyle = FR.ochre; for (const yy of [sy - 120 * k, sy - 200 * k]) { ctx.beginPath(); ctx.arc(bx - dir * (yy < sy - 150 * k ? 22 : 10) * k, yy, 5 * k, 0, TAU); ctx.fill(); }
    ctx.restore();
  }
  // dais: iki basamaklı kürsü (taht ya da konuşmacı için)
  function dais(ctx, x0, x1, fl, h) { SEN.brushRect(ctx, x0, fl - h, x1 - x0, h, '#CDBB96', (x0 | 0) + 5, { strokes: false }); SEN.brushRect(ctx, x0 + 24, fl - h - h * .6, x1 - x0 - 48, h * .6, '#D9C8A4', (x0 | 0) + 6, { strokes: false }); SEN.brushLine(ctx, [x0, fl - h], [x1, fl - h], FR.ochreD, 3, 7); SEN.brushLine(ctx, [x0 + 24, fl - h * 1.6], [x1 - 24, fl - h * 1.6], FR.ochreD, 3, 8); }
  // söndürülebilir kandil ayağı (k: alev 0..1); üç ayak, ince gövde; yatay çubuk yok
  function lamp(ctx, x, y, h, t, k = 1) {
    ctx.save(); ctx.translate(x, y); ctx.strokeStyle = FR.black; ctx.fillStyle = FR.black; ctx.lineWidth = 5; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(-26, 0); ctx.quadraticCurveTo(-10, -10, 0, -26); ctx.quadraticCurveTo(10, -10, 26, 0); ctx.stroke(); ctx.beginPath(); ctx.moveTo(0, -26); ctx.lineTo(0, -h); ctx.stroke();
    ctx.beginPath(); ctx.ellipse(0, -h, 22, 5, 0, 0, TAU); ctx.fill(); ctx.beginPath(); ctx.ellipse(4, -h - 7, 16, 6, 0, 0, TAU); ctx.fill(); ctx.fillRect(16, -h - 10, 10, 5);
    if (k > 0) { const fh = (16 + Math.sin(t * 11) * 2.5 + Math.sin(t * 6.7) * 2) * k;
      ctx.globalCompositeOperation = 'lighter'; glow(ctx, 22, -h - 22, 150 * k, `rgba(255,190,110,${(.22 * k).toFixed(3)})`); ctx.globalCompositeOperation = 'source-over';
      ctx.fillStyle = '#F6C66E'; ctx.beginPath(); ctx.moveTo(19, -h - 10); ctx.quadraticCurveTo(26, -h - 10 - fh * .6, 23, -h - 10 - fh); ctx.quadraticCurveTo(17, -h - 10 - fh * .5, 19, -h - 10); ctx.fill(); }
    ctx.restore();
  }
  const smoke = (ctx, t, x, y, a) => { if (a <= 0) return; ctx.strokeStyle = `rgba(210,204,192,${(.5 * a).toFixed(3)})`; ctx.lineWidth = 4; ctx.lineCap = 'round'; ctx.beginPath(); for (let k = 0; k < 18; k++) { const xx = x + Math.sin(t * 1.5 - k * .4) * (2 + k * .7), yy = y - k * 10; k ? ctx.lineTo(xx, yy) : ctx.moveTo(xx, yy); } ctx.stroke(); };
  // oturan figür: pelvis (x, oturak üstü - 1,9 birim), ayaklar yerde önde; eller dizde
  function seated(ctx, x, seatY, fl, s, dir, lk, seed, p = {}, o = {}) {
    const f = { x, y: seatY - 1.9 * s, s, dir, sty: o.sty || STY_FR, lk, seed, idle: o.idle ?? .5, extra: SEN.drape(lk.himCol || '#4E3426'),
      p: { torso: .06, neck: .06, head: .04, handN: 'flat', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true, ...p }, ik: { fN: [x + dir * 17 * s, fl - 3, 0], fF: [x + dir * 13 * s, fl - 3, 0] } };
    const { J, M } = joints(ctx, f), th = jointPt(ctx, M, lerp2(J.hip, J.LN.knee, .55));
    f.ik.hN = o.hN || [th[0] + dir * 8, th[1] - 14]; f.ik.hF = o.hF || [th[0] - dir * 18, th[1] - 8];
    if (o.prep) o.prep(f, J, M);
    return f;
  }
  const standing = (x, fl, s, dir, lk, seed, p = {}) => ({ x, y: fl - 48 * s + 4, s, dir, sty: STY_FR, lk, seed, idle: .5, p: { torso: .02, neck: .04, head: .02, shN: .05, elN: .25, shF: .03, elF: .2, handN: 'flat', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true, ...p }, ik: { fN: [x + dir * 6 * s * .4, fl - 3, 0], fF: [x - dir * 5 * s * .4, fl - 3, 0] } });
  // defne halkası elde (yandan bakış: yatık elips üstünde yapraklar); başa konunca SEN.laurel
  function wreathRing(ctx, x, y, r) {
    ctx.save(); ctx.translate(x, y);
    for (let i = 0; i < 16; i++) { const a = i / 16 * TAU, px = Math.cos(a) * r, py = Math.sin(a) * r * .32; ctx.fillStyle = Math.sin(a) < 0 ? FR.goldD : FR.gold; ctx.beginPath(); ctx.ellipse(px, py, r * .26, r * .1, a + PI / 2 + .6, 0, TAU); ctx.fill(); }
    ctx.restore();
  }

  // P015 · geniş · B06 · Saray: imparatorun yatağı boş, defne tacı yastıkta; taht
  //   B06@ölüyor: kandil söner (oda kararır) · 'öğrenci'de kamera tahta kayar, sabah ışığı · B06@tahta: genç imparator tacı yastıktan KENDİ alır, kendi başına koyar (kutsama değil)
  plan('P015', (ctx, st) => {
    const t = st.t, u = st.p, tO = PE('P015', 0), tT = PE('P015', 1), tS = Wd('B06', 'öğrenci');
    const out = ramp(t, tO - .05, tO + .5, E.io2), pan = ramp(t, Wd('B06', 'on') - .2, tS + .3, E.io2), dawn = ramp(t, tS - .4, tS + .8, E.io2);
    baseT(ctx); camAt(ctx, lerp(720, 760, E.sine(u)) + 380 * pan, lerp(560, 540, E.sine(u)), lerp(1.12, 1.16, E.sine(u)));
    wall(ctx, 'SA', { mod: [['red', 420], ['vista', 120], ['red', 420], ['ochre', 300], ['vista', 120]], phase: -80 });
    column(ctx, 160, 110, 860, 70); column(ctx, 1640, 110, 860, 70);
    // yatak: boş, yastıkta defne tacı (alınana kadar)
    SEN.couch(ctx, 320, 1010, 800, { dx: 60, dy: -40, leg: 70, pillow: 960 });
    const reach = ramp(t, tS - .3, tS + .45, E.io2), lift = ramp(t, tS + .45, tT + .5, E.io2), onHead = ramp(t, tT + .45, tT + .8, E.lin), back = ramp(t, tT + .8, tT + 1.4, E.io2);
    lamp(ctx, 230, 860, 300, t, 1 - out); smoke(ctx, t, 253, 548, out * (1 - ramp(t, tO + 1.2, tO + 3, E.lin)));
    // taht ve genç imparator (yatağa dönük oturur)
    const fl = 860, x = 1215, s = 6.3; throne(ctx, x, fl, 160, -1, 1);
    const f = seated(ctx, x, fl - 160, fl, s, -1, LK_NERY, 31, { neck: .04 - .1 * lift, head: -.06 * lift });
    const { J, M } = joints(ctx, f), sh = jointPt(ctx, M, J.shoulder), hd = headPt(ctx, J, M, [-3, -9]);
    const pillow = [984, 752], headTgt = [hd[0] + 10, hd[1] - 4];
    const ringPos = lift > 0 ? lerp2(pillow, headTgt, lift) : pillow;
    // uzak kol (başın ve gövdenin arkasından): yakın kol yüzün önünden geçmesin; yakın el dizde kalır
    f.ik.hF = lerp2(lerp2(f.ik.hF, [pillow[0] + 16, pillow[1] + 6], reach), [sh[0] - 30, sh[1] + 76], back);
    if (lift > 0 && back <= 0) f.ik.hF = [ringPos[0] + 18, ringPos[1] + 8];
    figure(ctx, f);
    if (onHead < 1) { ctx.save(); ctx.globalAlpha = 1 - onHead; wreathRing(ctx, ringPos[0], ringPos[1], 30); ctx.restore(); }
    if (onHead > 0) SEN.laurel(ctx, J, M, 1, { p: onHead, k: 1.1 });
    // karanlık (kandil sönünce) ve sabah ışığı (tahtın üstünde, yumuşak; hale değil: başın arkasında değil, sağ üstten dikdörtgen yıkama)
    ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = `rgba(70,60,80,${(.5 * out * (1 - .7 * dawn)).toFixed(3)})`; ctx.fillRect(-400, -400, 2800, 2000); ctx.restore();
    if (dawn > 0) { ctx.save(); ctx.globalCompositeOperation = 'soft-light'; const g = ctx.createLinearGradient(1700, 100, 1000, 900); g.addColorStop(0, `rgba(255,226,170,${(.7 * dawn).toFixed(3)})`); g.addColorStop(1, 'rgba(255,226,170,0)'); ctx.fillStyle = g; ctx.fillRect(900, -200, 1200, 1300); ctx.restore(); }
  });

  // P016 · orta · B07 · Cenazede kürsüde genç imparator konuşur; kalabalık sırasız; perdenin kenarında Seneca
  //   'övgü'de imparatorun eli göğüs önüne kalkar (bükük), ağzı konuşur · B07@hocası: kamera perdenin arkasına kayar: Seneca tableti tutar · 'yazmış'ta Seneca başını eğer
  plan('P016', (ctx, st) => {
    const t = st.t, u = st.p, tH = PE('P016', 0), tO = Wd('B07', 'övgü'), tY = Wd('B07', 'yazmış');
    const pan = ramp(t, tH - .4, tH + .9, E.io2);
    baseT(ctx); camAt(ctx, lerp(1000, 980, E.sine(u)) - 380 * pan, lerp(560, 550, E.sine(u)), lerp(1.12, 1.17, E.sine(u)) + .12 * pan);
    wall(ctx, 'SB', { mod: [['ochre', 340], ['vista', 120], ['red', 460], ['vista', 120]], phase: 30, seed: 8 });
    column(ctx, 1500, 110, 860, 72);
    // Seneca (perdenin arkasında, kenardan görünür), elinde kapalı tablet
    const nod = ramp(t, tY - .1, tY + .7, E.io2);
    const fS = standing(560, 860, 6.0, 1, SEN.LK_SEN, 7, { neck: .1 + .2 * nod, head: .06 + .12 * nod });
    { const { J, M } = joints(ctx, fS), sh = jointPt(ctx, M, J.shoulder); fS.ik.hN = [sh[0] + 46, sh[1] + 70]; fS.ik.hF = [sh[0] + 30, sh[1] + 76]; fS._tab = [sh[0] + 52, sh[1] + 64]; }
    figure(ctx, fS);
    ctx.fillStyle = '#9C7A52'; ctx.strokeStyle = FR.black; ctx.lineWidth = 2; ctx.beginPath(); ctx.rect(fS._tab[0] - 6, fS._tab[1] - 28, 14, 46); ctx.fill(); ctx.stroke();
    // perde: çubuktan sarkan ağır kumaş (yeşil toprak), dikey kıvrımlar; sağ kenarı Seneca'nın yarısını örter
    { const x0 = 80, x1 = 545 + 10 * Math.sin(t * .8); SEN.brushRect(ctx, x0, 150, x1 - x0, 710, '#6E7A55', 1601, { dens: .5, vert: true });
      for (let i = 0; i < 9; i++) { const x = x0 + 30 + i * (x1 - x0 - 40) / 8 + Math.sin(t * .8 + i) * 3; SEN.brushLine(ctx, [x, 160], [x + 6, 858], 'rgba(40,50,30,.55)', 4, 1610 + i); }
      SEN.brushLine(ctx, [x1, 152], [x1 - 14, 860], '#3E4A33', 5, 1620); ctx.fillStyle = FR.blackL; ctx.fillRect(60, 140, x1 - 40, 12); }
    // kürsü ve genç imparator (sağa, kalabalığa dönük)
    dais(ctx, 760, 1120, 860, 70);
    const sp = ramp(t, tO - .1, tO + .6, E.io2) * (1 - ramp(t, tH + .6, tH + 1.4, E.io2)), talk = t > tO - .6 && t < tH + .4 ? .5 + .5 * Math.sin(t * 17) : 0;
    const fN = standing(930, 860 - 112, 6.3, 1, LK_NERY, 31, { mouthOpen: .45 * talk });
    { const { J, M } = joints(ctx, fN), sh = jointPt(ctx, M, J.shoulder), hip = jointPt(ctx, M, J.hip); fN.ik.hN = lerp2([hip[0] + 14, hip[1] - 10], [sh[0] + 64, sh[1] + 52], sp); fN.p.mouthFlat = talk <= 0; }
    figure(ctx, fN);
    // kalabalık: ön planda başlar ve omuzlar, sırasız (farklı boy, aralık, eğim)
    const CR = [[1250, 1040, 6.6, 0], [1430, 1000, 5.9, 1], [1585, 1110, 8.2, 2], [1720, 1010, 6.2, 3], [1880, 1100, 7.8, 4], [1350, 1190, 9.0, 5]];
    for (const [x, fl, s, i] of CR) figure(ctx, standing(x, fl, s, -1, lkSen(i), 50 + i, { torso: .03 * Math.sin(i * 3), neck: .1 * Math.sin(i * 1.7) - .04, head: .08 * Math.cos(i * 2) }));
  });

  // P017 · yakın · B08 · Kalabalıktan iki yaşlı adam fısıldaşır (biri ötekinin kulağına; yüz yüze değil, ikisi aynı yöne)
  //   'fısıldaşıyor'da arkadaki öne eğilir · B08@başkasının: arkadaki gülümser, öndeki başını sallar · 'imparator'da ikisi geri doğrulur
  plan('P017', (ctx, st) => {
    const t = st.t, u = st.p, tF = Wd('B08', 'fısıldaşıyor'), tB = PE('P017', 0), tI = Wd('B08', 'imparator');
    baseT(ctx); camAt(ctx, lerp(950, 975, E.sine(u)), lerp(440, 430, E.sine(u)), lerp(1.85, 1.92, E.sine(u)));
    wall(ctx, 'SB', { mod: [['ochre', 340], ['vista', 120], ['red', 460], ['vista', 120]], phase: 30, seed: 8 });
    column(ctx, 640, 110, 860, 72);
    // arka kalabalık (soluk, küçük)
    for (let i = 0; i < 5; i++) figure(ctx, { ...standing(1150 + i * 150 + (i % 2) * 40, 900 + (i % 3) * 20, 5.2, -1, lkSen(i + 2), 90 + i), sty: { ...STY_FR, fill: '#6E5444', cut: '#C9A57A' } }); // uzak kalabalık açık tonda ve OPAK (yarı saydam figür hayalet okunur)
    const lean = ramp(t, tF - .2, tF + .6, E.io2) * (1 - ramp(t, tI - .2, tI + .6, E.io2)), sm = ramp(t, tB - .1, tB + .6, E.io2), nod = t > tB ? Math.sin((t - tB) * 6) * .08 * (1 - ramp(t, tB + 1.6, tB + 2.2, E.lin)) : 0;
    const wh = t > tF && t < tB ? .25 + .2 * Math.sin(t * 19) : 0;
    const A = standing(lerp(840, 870, lean), 1010, 8.6, 1, { ...LK_OLD1, hairPts: SEN.HAIR_SEN }, 11, { torso: .02 + .1 * lean, neck: .04 + .08 * lean, head: -.04 * lean, smile: .9 * sm, mouthOpen: wh, mouthFlat: sm < .1 && wh <= 0 });
    const B = standing(1085, 1010, 8.4, 1, LK_OLD2, 12, { neck: .06 + nod, head: .04 + nod * 1.4 });
    figure(ctx, B); figure(ctx, A);
  });

  // P018 · orta-geniş · B09 · Saray koridoru: muhafız elinde (aşağı dönük) hançerle ilerler; önünde Seneca ve muhafız komutanı
  //   B09@durduruyor: muhafız durur, hançeri indirir ve kınına sokar · 'Seneca'da Seneca başını muhafıza kaldırır · B09@komutanı: komutan başını eğer
  plan('P018', (ctx, st) => {
    const t = st.t, u = st.p, tD = PE('P018', 0), tK = PE('P018', 1), tS = Wd('B09', 'Seneca');
    baseT(ctx); camAt(ctx, lerp(940, 980, E.sine(u)), lerp(590, 600, E.sine(u)), lerp(1.12, 1.18, E.sine(u)) + .12 * ramp(t, tD - .3, tD + 1.2, E.io2));
    wall(ctx, 'SC', { mod: [['red', 300], ['vista', 110], ['ochre', 300], ['vista', 110]], phase: -40, seed: 9, dado: 740, base: 820 });
    for (let i = 0; i < 6; i++) column(ctx, 90 + i * 360, 100, 830, 60);
    const fl = 900; SEN.brushRect(ctx, -400, 820, 2800, 500, FR.floor, 18, { dens: .4 });
    // muhafız: sağdan yürür (walkScene, ayak kaymaz), 'durduruyor'da durur
    const go = ramp(t, st.at, tD + .1, E.lin), gx = lerp(1760, 1180, go), stand = ramp(t, tD - .5, tD + .1, E.io2), lower = ramp(t, tD, tD + .8, E.io2), sheath = ramp(t, tD + .8, tD + 1.6, E.io2);
    let gW = null, gHip = null;
    walkScene(ctx, null, gx, 6.2, t, -1, { ground: { y: () => fl, a: () => 0 }, noCam: true, sty: STY_FR, lk: SEN.LK_CEN, stand, lean: .06 * (1 - stand),
      p: { shN: lerp(.35, .05, lower), elN: lerp(.55, .1, lower) + .3 * sheath, handN: 'fist', mouthFlat: true }, onJoints: (J, M) => { gW = jointPt(ctx, M, J.AN.wr); gHip = jointPt(ctx, M, J.hip); } });
    // kın (kalçada, kabzası görünür) ve hançer: yürürken elde, bıçak AŞAĞI dönük ve iri (okunsun); 'durduruyor'dan sonra kına girer, kabza kında görünür kalır. Kan yok.
    if (gHip) { ctx.save(); ctx.lineCap = 'round'; ctx.strokeStyle = '#2C2520'; ctx.lineWidth = 12; ctx.beginPath(); ctx.moveTo(gHip[0] - 18, gHip[1] - 4); ctx.lineTo(gHip[0] - 2, gHip[1] + 76); ctx.stroke(); ctx.strokeStyle = FR.ochreD; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(gHip[0] - 15, gHip[1] + 12); ctx.lineTo(gHip[0] - 6, gHip[1] + 56); ctx.stroke(); ctx.restore(); }
    if (gW) { const inS = E.io2(sheath), hb = lerp2([gW[0] - 2, gW[1] + 14], [gHip[0] - 20, gHip[1] - 12], inS), dirv = lerp2([.06, 1], [.2, 1], inS), L = lerp(96, 16, inS);
      const tip = [hb[0] + dirv[0] * L, hb[1] + dirv[1] * L];
      ctx.save(); ctx.lineCap = 'butt'; ctx.strokeStyle = '#3A3430'; ctx.lineWidth = 12; ctx.beginPath(); ctx.moveTo(hb[0], hb[1]); ctx.lineTo(tip[0], tip[1]); ctx.stroke();
      ctx.strokeStyle = '#D8D2C4'; ctx.lineWidth = 8; ctx.beginPath(); ctx.moveTo(hb[0], hb[1]); ctx.lineTo(tip[0], tip[1]); ctx.stroke();
      ctx.fillStyle = '#3E2A1E'; ctx.fillRect(hb[0] - 13, hb[1] - 6, 26, 8); ctx.fillStyle = FR.ochreD; ctx.beginPath(); ctx.arc(hb[0], hb[1] - 16, 6, 0, TAU); ctx.fill(); ctx.fillStyle = '#3E2A1E'; ctx.fillRect(hb[0] - 4, hb[1] - 14, 8, 10); ctx.restore(); }
    // Seneca ve komutan (sağa, muhafıza bakar)
    const up = ramp(t, tS - .1, tS + .6, E.io2), bow = ramp(t, tK - .1, tK + .7, E.io2);
    const fC = standing(780, fl, 5.9, 1, SEN.LK_CEN, 21, { neck: .05 + .3 * bow, head: .04 + .2 * bow, handN: 'fist' });
    const fS = standing(600, fl, 5.8, 1, SEN.LK_SEN, 7, { neck: .1 - .12 * up, head: .08 - .08 * up });
    figure(ctx, fS); figure(ctx, fC);
  });

  // P021 · orta · C03 · Genç imparator bronz aynaya bakar; arkada hoca
  //   'söylüyor'da çene kalkar · 'ölümün'de Seneca gözünü indirir · C03@hakemi: imparatorun eli kılıcın kabzasına · C03@kınında: kılıç kında kalır, el çekilir
  plan('P021', (ctx, st) => {
    const t = st.t, u = st.p, tH = PE('P021', 0), tK = PE('P021', 1), tSo = Wd('C03', 'söylüyor'), tO = Wd('C03', 'ölümün');
    baseT(ctx); camAt(ctx, lerp(940, 980, E.sine(u)), lerp(540, 530, E.sine(u)), lerp(1.12, 1.2, E.sine(u)));
    wall(ctx, 'SD', { mod: [['red', 460], ['vista', 120], ['ochre', 300], ['vista', 120]], phase: 160, seed: 10 });
    const fl = 860, chin = ramp(t, tSo - .1, tSo + .7, E.io2), grip = ramp(t, tH - .2, tH + .5, E.io2) * (1 - ramp(t, tK + .1, tK + .8, E.io2)), down = ramp(t, tO - .1, tO + .7, E.io2);
    // hoca: arkada, biraz küçük
    figure(ctx, standing(560, fl - 30, 5.4, 1, SEN.LK_SEN, 7, { neck: .08 + .22 * down, head: .06 + .14 * down }));
    // imparator ve kılıç (yakın kalçada kın, kabza önde)
    const fN = standing(930, fl, 6.6, 1, LK_NERY, 31, { neck: .02 - .12 * chin, head: -.02 - .1 * chin });
    const { J, M } = joints(ctx, fN), hip = jointPt(ctx, M, J.hip), sh = jointPt(ctx, M, J.shoulder);
    const hilt = [hip[0] + 30, hip[1] - 8];
    fN.ik.hN = lerp2([hip[0] + 10, hip[1] + 20], [hilt[0] + 4, hilt[1] + 10], grip); fN.ik.hF = [hip[0] - 18, hip[1] + 22];
    figure(ctx, fN);
    ctx.save(); ctx.strokeStyle = '#2C2520'; ctx.lineWidth = 11; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(hilt[0] - 4, hilt[1] + 12); ctx.lineTo(hilt[0] - 60, hilt[1] + 150); ctx.stroke();
    ctx.fillStyle = FR.ochreD; ctx.beginPath(); ctx.ellipse(hilt[0], hilt[1] + 4, 9, 6, -.4, 0, TAU); ctx.fill(); ctx.strokeStyle = '#3E2A1E'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(hilt[0] + 4, hilt[1] - 4); ctx.lineTo(hilt[0] + 14, hilt[1] - 24); ctx.stroke(); ctx.restore();
    // bronz ayna (sehpada), imparatorun yüzünün önünde; içinde soluk yansıma (başın arkasında değil)
    const mx = 1240, my = sh[1] - 60, R = 92;
    ctx.save(); ctx.strokeStyle = '#3E2A1E'; ctx.lineWidth = 9; ctx.beginPath(); ctx.moveTo(mx, my + R); ctx.lineTo(mx, fl - 20); ctx.stroke(); ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(mx - 40, fl); ctx.lineTo(mx, fl - 30); ctx.lineTo(mx + 40, fl); ctx.stroke();
    ctx.beginPath(); ctx.ellipse(mx, my, R * .62, R, 0, 0, TAU); const g = ctx.createLinearGradient(mx - R, my - R, mx + R, my + R); g.addColorStop(0, '#C69A54'); g.addColorStop(1, '#8A6430'); ctx.fillStyle = g; ctx.fill(); ctx.lineWidth = 5; ctx.strokeStyle = '#5A3E1E'; ctx.stroke();
    ctx.clip(); ctx.globalAlpha = .4; ctx.globalCompositeOperation = 'multiply';
    figure(ctx, { ...standing(mx + 40, fl - 70, 5.4, -1, LK_NERY, 31, { neck: .02 - .12 * chin, head: -.02 - .1 * chin }), sty: { ...STY_FR, fill: '#4A2E12', cut: '#A07A40' }, still: true });
    ctx.restore();
  });

  // P023 · ayrıntı · C05 · Gece denizde uzak gemi yandan; kıç küpeştesinde sabit fener (annenin ölümü: yalnız fener; cinayet gösterilmez).
  //   Yönetmen bulgusu: kıvrık direk + iple asılı fener darağacı okunuyordu → ip, askı, çıkıntı kol yok
  //   'Neron'da fener daha çok sallanır · C05@annesini: fener söner, ince duman
  plan('P023', (ctx, st) => {
    const t = st.t, u = st.p, tA = PE('P023', 0), tN = Wd('C05', 'Neron');
    const out = ramp(t, tA, tA + .7, E.in2); void tN;
    baseT(ctx); camAt(ctx, lerp(1080, 1120, E.sine(u)), lerp(560, 580, E.sine(u)), lerp(1.25, 1.32, E.sine(u)));
    const g = ctx.createLinearGradient(0, 0, 0, 700); g.addColorStop(0, '#4E5A66'); g.addColorStop(1, '#6A7276'); ctx.fillStyle = g; ctx.fillRect(-400, -400, 2800, 1100);
    ctx.fillStyle = '#3E4A54'; ctx.fillRect(-400, 700, 2800, 800);
    { const r = rng(23); ctx.lineCap = 'round'; for (let i = 0; i < 40; i++) { const y = 710 + Math.pow(r(), 1.3) * 400, d = (y - 700) / 400, x = ((r() * 2600 + t * (8 + d * 20)) % 2600) - 400; ctx.strokeStyle = `rgba(160,170,176,${(.18 + .2 * d).toFixed(3)})`; ctx.lineWidth = 2 + 3 * d; ctx.beginPath(); ctx.moveTo(x, y); ctx.quadraticCurveTo(x + 40 + d * 60, y - 4, x + 80 + d * 120, y); ctx.stroke(); } }
    // uzak gemi, yandan; fener KIÇ küpeştesinin ÜSTÜNDE sabit duran alçak kutu (ip, askı, çıkıntı kol yok: darağacı okunmasın)
    const bob = Math.sin(t * 1.2) * 4, rl = Math.sin(t * .9) * .012, k = 1 - out;
    ctx.save(); ctx.translate(980, 700 + bob); ctx.rotate(rl);
    ctx.fillStyle = '#262022';
    ctx.beginPath(); ctx.moveTo(-330, -40); ctx.quadraticCurveTo(-350, -80, -320, -100); ctx.lineTo(-300, -88); ctx.quadraticCurveTo(-300, -60, -270, -52); ctx.lineTo(250, -52);
    ctx.quadraticCurveTo(300, -56, 330, -92); ctx.lineTo(348, -86); ctx.quadraticCurveTo(336, -20, 290, 10); ctx.lineTo(-290, 10); ctx.closePath(); ctx.fill();
    ctx.fillRect(-6, -330, 12, 280); ctx.fillRect(-150, -318, 300, 9);                              // direk ve seren
    ctx.fillStyle = '#3A3638'; ctx.fillRect(-140, -309, 280, 22);                                   // sarılı yelken (seren boyunca kalın demet)
    ctx.strokeStyle = '#262022'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(0, -330); ctx.lineTo(-318, -96); ctx.moveTo(0, -330); ctx.lineTo(330, -90); ctx.moveTo(-140, -300); ctx.lineTo(-100, -52); ctx.moveTo(140, -300); ctx.lineTo(100, -52); ctx.stroke();
    // fener: kıç güvertesinde (x 240), küpeştenin üstünde oturan kutu
    const lx = 236, ly = -52;
    if (k > 0) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, lx, ly - 24, 190 * (.4 + .6 * k), `rgba(255,190,110,${(.38 * k).toFixed(3)})`); ctx.restore(); }
    ctx.fillStyle = '#6A4A24'; ctx.fillRect(lx - 20, ly - 6, 40, 8); ctx.fillRect(lx - 18, ly - 50, 36, 7);
    ctx.fillStyle = `rgba(${Math.round(lerp(60, 255, k))},${Math.round(lerp(56, 214, k))},${Math.round(lerp(52, 150, k))},.9)`; ctx.fillRect(lx - 15, ly - 43, 30, 37);
    ctx.strokeStyle = '#6A4A24'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(lx - 16, ly - 44); ctx.lineTo(lx - 16, ly - 6); ctx.moveTo(lx + 16, ly - 44); ctx.lineTo(lx + 16, ly - 6); ctx.stroke();
    if (k > 0) { const fh = (20 + Math.sin(t * 11) * 3) * k; ctx.fillStyle = '#FFE2A0'; ctx.beginPath(); ctx.moveTo(lx - 5, ly - 10); ctx.quadraticCurveTo(lx - 7, ly - 10 - fh * .6, lx, ly - 10 - fh); ctx.quadraticCurveTo(lx + 7, ly - 10 - fh * .6, lx + 5, ly - 10); ctx.fill(); }
    smoke(ctx, t, lx, ly - 56, out * (1 - ramp(t, tA + 1.5, tA + 3.5, E.lin)));
    ctx.restore();
    // ışığın suda yansıması (gövdenin altında)
    if (k > 0) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = `rgba(255,200,120,${(.2 * k).toFixed(3)})`; for (let i = 0; i < 6; i++) { const yy = 740 + i * 28, ww = 24 + i * 10; ctx.beginPath(); ctx.ellipse(1216 + Math.sin(t * 2 + i) * 8, yy, ww, 4, 0, 0, TAU); ctx.fill(); } ctx.restore(); }
  });

  // P025 · orta · C07 · Senato: senatörler mektubu dinler (sırasız); C07@kınanan: Neron'un tahtı boş görünür (kamera tahta) · C07@yazan: başlar Seneca'ya döner, kamera Seneca'ya kayar
  plan('P025', (ctx, st) => {
    const t = st.t, u = st.p, tK = PE('P025', 0), tY = PE('P025', 1);
    const push = ramp(t, tK - .2, tK + .9, E.io2), pan = ramp(t, tY - .1, tY + 1.0, E.io2);
    baseT(ctx); camAt(ctx, lerp(940, 960, E.sine(u)) + 20 * push + 420 * pan, lerp(560, 550, E.sine(u)) - 30 * push, lerp(1.0, 1.04, E.sine(u)) + .18 * push - .08 * pan);
    wall(ctx, 'SE', { mod: [['red', 380], ['vista', 120], ['ochre', 380], ['vista', 120]], phase: 90, seed: 11 });
    for (const x of [140, 1780]) column(ctx, x, 110, 860, 72);
    const fl = 860;
    // boş taht (dais üstünde, ortada geride); 'kınanan'da üstüne yumuşak ışık
    dais(ctx, 800, 1120, fl, 44); throne(ctx, 960, fl - 70, 150, 1, .9);
    if (push > 0) { ctx.save(); ctx.globalCompositeOperation = 'soft-light'; ctx.fillStyle = `rgba(255,230,180,${(.5 * push * (1 - pan)).toFixed(3)})`; ctx.fillRect(820, 300, 280, 500); ctx.restore(); }
    // okuyucu (mektubu okur; tablet kapalı, okunmaz): tahtın solunda ayakta
    const rd = standing(720, fl, 5.6, 1, lkSen(7), 70, { mouthOpen: t < tY ? .3 + .2 * Math.sin(t * 15) : 0, mouthFlat: false });
    { const { J, M } = joints(ctx, rd), sh = jointPt(ctx, M, J.shoulder); rd.ik.hN = [sh[0] + 40, sh[1] + 62]; rd.ik.hF = [sh[0] + 26, sh[1] + 70]; rd._t = [sh[0] + 46, sh[1] + 52]; }
    figure(ctx, rd); ctx.fillStyle = '#9C7A52'; ctx.strokeStyle = FR.black; ctx.lineWidth = 2; ctx.beginPath(); ctx.rect(rd._t[0] - 6, rd._t[1] - 24, 12, 42); ctx.fill(); ctx.stroke();
    // senatörler: iki yanda, farklı derinlik ve boy, sırasız; ortaya dönük oturur. 'yazan'da sağdakiler (sırayla) Seneca'ya döner, soldakiler başını kaldırıp sağa bakar
    const SEN8 = [[300, 1.0, 1, 0], [470, .92, 1, 1], [150, 1.08, 1, 2], [1150, .95, -1, 3], [1320, 1.05, -1, 4], [1460, .9, -1, 5], [380, 1.12, 1, 6]];
    for (const [x, k, d, i] of SEN8) {
      const s = 5.6 * k, seatY = fl + (k - 1) * 260 - 120 * k, flr = fl + (k - 1) * 260;
      const turnU = ramp(t, tY + i * .07, tY + .3 + i * .07, E.io2), dd = d < 0 ? (turnU < .5 ? -1 : 1) * Math.max(.35, Math.abs(Math.cos(PI * turnU))) : 1;
      const lookR = d > 0 ? turnU : 0;
      SEN.brushRect(ctx, x - 80 * k, seatY, 170 * k, 18 * k, '#CDBB96', 2500 + i, { strokes: false });
      figure(ctx, seated(ctx, x, seatY, flr, s, dd, lkSen(i), 60 + i, { neck: .06 - .14 * lookR, head: .04 - .1 * lookR }));
    }
    // Seneca: sağda ayakta, sütunun yanında
    figure(ctx, standing(1700, fl + 20, 5.9, -1, SEN.LK_SEN, 7, { neck: .1, head: .08 }));
  });
})();
