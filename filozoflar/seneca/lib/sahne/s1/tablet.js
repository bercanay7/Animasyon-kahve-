// TABLET seti, SAHİP-1: P005, P008, P011, P019, P020, P024. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Fresk yardımcıları: SEN.* (lib/sen.js).
// Yerel yardımcılar: fistArm (yakın planda tutan el: tek parça ön kol + yumruk, dirsek kadraj dışında; işaret parmağı yok),
//   P024'ün kendi diptiği (SEN.waxTablet'in düzlemiyle aynı; satırlar okunmaz karalama: mektubun metni korunmadı, uydurulmaz).
'use strict';
(() => {
  const FR = SEN.FR, STY_FR = SEN.STY_FR;
  // yumruk + ön kol: wr bilek (dünya), a ön kolun bilekten dirseğe yönü (radyan), s ölçek; sleeve kolluk rengi
  function fistArm(ctx, wr, a, s, sleeve = '#4E3426') {
    ctx.save(); ctx.translate(wr[0], wr[1]); ctx.rotate(a - PI / 2); ctx.scale(s, s);
    const L = 60;
    ctx.beginPath(); spline(ctx, [[-2.0, 0], [-3.4, 8], [-4.6, L], [4.8, L], [3.8, 9], [2.2, 0]], true, .7); ctx.fillStyle = STY_FR.fill; ctx.fill(); ctx.lineWidth = .3; ctx.strokeStyle = '#120C09'; ctx.stroke();
    ctx.beginPath(); spline(ctx, [[-5.0, 16], [0, 14.6], [5.2, 15.4], [6.6, L], [-6.4, L]], true, .7); ctx.fillStyle = sleeve; ctx.fill(); ctx.stroke();
    ctx.strokeStyle = STY_FR.cut; ctx.lineWidth = .2; ctx.lineCap = 'round';
    for (const x0 of [-1.6, 1.4]) { ctx.beginPath(); ctx.moveTo(x0, 17); ctx.quadraticCurveTo(x0 + .8, 30, x0 - .4, L - 2); ctx.stroke(); }
    ctx.beginPath(); ctx.moveTo(-1.3, 2.2); ctx.quadraticCurveTo(0, 2.9, 1.3, 2.2); ctx.stroke();
    ctx.rotate(PI); // yumruk bilekten öteye (dirseğin tersine)
    ctx.scale(1.35, 1.35); ctx.beginPath(); spline(ctx, HAND.fist); ctx.fillStyle = STY_FR.fill; ctx.fill(); ctx.lineWidth = .3; ctx.strokeStyle = '#120C09'; ctx.stroke();
    ctx.strokeStyle = STY_FR.cut; ctx.lineWidth = .2; ctx.beginPath(); ctx.moveTo(1.6, 2.4); ctx.lineTo(-.4, 2.6); ctx.moveTo(1.8, 3.6); ctx.lineTo(-.2, 3.8); ctx.stroke();
    ctx.restore();
  }
  const HAND_A = Math.atan2(-.5, -.86); // yazan elin kalem açısı (SEN.tablet ile aynı)

  // P005 · ayrıntı · A04 · Seneca'nın eli boş tablete uzanır; bir başka el tabletleri geri çeker
  //   A04@istiyor: el uzanır · 'Vermiyorlar'dan önce üstten başka bir el (asker kolluğu) tabletin üst kenarını kavrar · A04@Vermiyorlar: tablet kadrajdan çekilir
  //   tur 1 düzeltmesi: tablet gidince Seneca'nın eli kadraj dışına çekilir (boşlukta işaret parmağıyla kalan el 'gösteren el' okunuyordu)
  plan('P005', (ctx, st) => {
    const t = st.t, tI = PE('P005', 0), tV = PE('P005', 1);
    const slide = ramp(t, tV - .05, tV + .9, E.lin), k = E.in2(clamp(slide));
    SEN.tablet(ctx, t, st.p, { reach: 0, hand: false, slide, left: [], cam: 'kanat', z: [1.75, 1.85] });
    // başka el: üst soldan iner, sol kanadın üst kenarını kavrar, tabletle birlikte çekilir
    const grab = ramp(t, tV - .9, tV - .1, E.io2), g0 = SEN.yPl(400, 12), gp = [g0[0] - 1300 * k, g0[1] - 180 * k - 12];
    if (grab > 0) fistArm(ctx, lerp2([gp[0] - 260, gp[1] - 420], gp, grab), Math.atan2(-1.25, -.55), 7, '#3E3A30');
    // Seneca'nın eli: uzanır, tablet gidince geri çekilir (kadraj dışına)
    const reach = ramp(t, Wd('A04', 'vasiyet') - .1, tI + .6, E.io2) * (1 - ramp(t, tV + .25, tV + .95, E.io2));
    if (reach > 0) { const tipP = lerp2([1150, 640], SEN.yTipOn(1, .15), reach), tw = SEN.yPl(tipP[0], tipP[1]); SEN.writingHand(ctx, [tw[0], tw[1] - 16], HAND_A + .05 * Math.sin(t * 1.3), 1.7); }
  }, { over: (ctx, st) => kunye(ctx, 'Tacitus, Annales XV.62', st.lt, st.d) });

  // P008 · ayrıntı · A07 · 'kalemine'de kalem mumu keser (SCRIBERE DE); 'zorbanın'da satırın üstüne sağdan bir gölge düşer
  plan('P008', (ctx, st) => {
    const tK = PE('P008', 0), tZ = PE('P008', 1);
    SEN.tablet(ctx, st.t, st.p, { times: [[tK, tZ - .15]], t0: st.at, cam: 'ilk', z: [2.15, 2.25], shade: ramp(st.t, tZ - .1, tZ + 1.0, E.io2) });
  });

  // P011 · yakın · B02 · Ada, kulübe: masada açık rulo; Seneca yazar (satırlar okunmaz mürekkep izi)
  //   'saraya'da son satıra geçer · B02@kitap: rulo sarılır, ip ve koyu kahve mühür · B02@utanıp: rulo kandil alevine tutulur, ucu kararıp kıvrılır (alev küçük, kandilde)
  plan('P011', (ctx, st) => {
    const t = st.t, u = st.p, tK = PE('P011', 0), tU = PE('P011', 1), t0 = st.at;
    baseT(ctx); camAt(ctx, lerp(980, 1040, E.sine(u)) + 260 * ramp(t, tU - .5, tU + .8, E.io2), lerp(560, 540, E.sine(u)), lerp(1.5, 1.58, E.sine(u)));
    // kulübenin taş duvarı (üst bant) ve kaba tahta masa
    SEN.brushRect(ctx, -300, -300, 2600, 520, '#8C7F6C', 1101, { dens: .8 });
    { const r = rng(1102); ctx.strokeStyle = 'rgba(50,40,30,.45)'; ctx.lineWidth = 3; for (let i = 0; i < 26; i++) { const x = -300 + r() * 2600, y = -260 + r() * 460; ctx.beginPath(); ctx.ellipse(x, y, 60 + r() * 50, 30 + r() * 16, 0, 0, TAU); ctx.stroke(); } }
    SEN.brushRect(ctx, -300, 210, 2600, 1200, '#6B4A30', 1103, { dens: 1.2 });
    ctx.strokeStyle = 'rgba(40,24,14,.6)'; ctx.lineWidth = 4; for (const y of [330, 520, 760, 980]) SEN.brushLine(ctx, [-300, y], [2300, y + 8], 'rgba(40,24,14,.6)', 4, y);
    // kandil (sağda): pişmiş toprak; alev 'utanıp'ta ruloya doğru eğilir
    const lx = 1520, ly = 640, burn = ramp(t, tU, tU + 1.6, E.io2);
    ctx.fillStyle = '#8A5A3A'; ctx.beginPath(); ctx.ellipse(lx, ly, 56, 20, 0, 0, TAU); ctx.fill(); ctx.fillRect(lx + 30, ly - 12, 46, 14); ctx.fillStyle = '#6E4428'; ctx.beginPath(); ctx.ellipse(lx - 6, ly - 6, 14, 5, 0, 0, TAU); ctx.fill();
    const fx = lx + 70, fy = ly - 14, fh = 40 + Math.sin(t * 11) * 5 + Math.sin(t * 6.7) * 4, lean = -10 * burn;
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, fx, fy - 24, 260, 'rgba(255,190,110,.26)'); ctx.restore();
    ctx.fillStyle = '#F6C66E'; ctx.beginPath(); ctx.moveTo(fx - 7, fy); ctx.quadraticCurveTo(fx - 9, fy - fh * .6, fx + lean, fy - fh); ctx.quadraticCurveTo(fx + 9, fy - fh * .5, fx + 7, fy); ctx.fill();
    // rulo: açık alan x0..XR, sağda sarılı silindir; 'kitap'ta sarılır
    const XR = 1240, Y0 = 380, Y1 = 700, roll = ramp(t, tK - .1, tK + .9, E.io2), x0 = lerp(360, XR, roll);
    const seal = ramp(t, tK + .9, tK + 1.3, E.out2);
    // 'utanıp': silindir kalkar, ucu alevin yanına gider
    const lift = ramp(t, tU - .4, tU + .7, E.io2);
    if (x0 < XR - 2) {
      SEN.brushRect(ctx, x0, Y0, XR - x0, Y1 - Y0, '#E8DAB6', 1104, { dens: .4, strokes: false });
      ctx.save(); ctx.beginPath(); ctx.rect(x0, Y0, XR - x0, Y1 - Y0); ctx.clip();
      // okunmaz mürekkep satırları (Seneca'nın kendi metni; harf yok)
      const N = 6, tA = t0 + .3, per = (Wd('B02', 'saraya') + .6 - tA) / N;
      let tip = null;
      for (let i = 0; i < N; i++) { const p = clamp((t - tA - i * per) / (per * .85)); if (p <= 0) break; const y = 430 + i * 46, xe = lerp(410, 1190, p);
        ctx.strokeStyle = 'rgba(52,34,22,.85)'; ctx.lineWidth = 3; ctx.lineCap = 'round'; ctx.beginPath();
        for (let x = 410; x <= xe; x += 6) { const yy = y + Math.sin(x * .21 + i) * 4 + noise1(x * .05, i) * 3; x === 410 ? ctx.moveTo(x, yy) : ctx.lineTo(x, yy); if ((x / 6 | 0) % 9 === 0) { ctx.stroke(); ctx.beginPath(); ctx.moveTo(x + 8, yy); } }
        ctx.stroke(); if (p < 1 || i === N - 1) tip = [xe, y]; }
      ctx.restore();
      if (tip && roll < .05) SEN.writingHand(ctx, [tip[0], tip[1] - 4], HAND_A + .06 * Math.sin(t * 9), 1.25);
      // sol sarılı uç
      ctx.fillStyle = '#CDBB92'; ctx.beginPath(); ctx.ellipse(x0, (Y0 + Y1) / 2, 18, (Y1 - Y0) / 2 + 6, 0, 0, TAU); ctx.fill(); ctx.strokeStyle = '#8E7A54'; ctx.lineWidth = 2; ctx.stroke();
    }
    // sağ silindir (sarılı rulo) + ip + mühür; 'utanıp'ta kalkar ve döner
    ctx.save();
    const cx = XR, cy = (Y0 + Y1) / 2;
    const th = lerp(0, 1.9, lift), ccx = cx + lerp(0, 180, lift), ccy = cy + lerp(0, -20, lift);
    ctx.translate(ccx, ccy); ctx.rotate(th);
    const R = lerp(22, 34, roll), HH = (Y1 - Y0) / 2 + 6, char = clamp(burn * 1.2), cut = 30 * burn;
    const g = ctx.createLinearGradient(-R, 0, R, 0); g.addColorStop(0, '#B9A47A'); g.addColorStop(.5, '#EADCB6'); g.addColorStop(1, '#A89268');
    ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(-R, -HH + cut); ctx.lineTo(R, -HH + cut + 6 * burn); ctx.lineTo(R, HH); ctx.lineTo(-R, HH); ctx.closePath(); ctx.fill();
    if (char > 0) { // yanan uç: koyulaşan, kıvrılan kenar (kırmızı yok)
      const cg = ctx.createLinearGradient(0, -HH + cut, 0, -HH + cut + 110); cg.addColorStop(0, `rgba(30,18,10,${(.95 * char).toFixed(3)})`); cg.addColorStop(1, 'rgba(30,18,10,0)');
      ctx.fillStyle = cg; ctx.fillRect(-R, -HH + cut, 2 * R, 110);
      ctx.strokeStyle = `rgba(20,12,8,${char.toFixed(3)})`; ctx.lineWidth = 3; ctx.beginPath(); for (let k = 0; k <= 8; k++) { const x = -R + k * R / 4, y = -HH + cut + (k % 2 ? 6 : -2) * burn; k ? ctx.lineTo(x, y) : ctx.moveTo(x, y); } ctx.stroke();
    }
    ctx.strokeStyle = '#7E6A48'; ctx.lineWidth = 2; ctx.strokeRect(-R, -HH + cut, 2 * R, 2 * HH - cut);
    if (seal > 0) { ctx.strokeStyle = '#5A4330'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-R - 2, 6); ctx.lineTo(R + 2, 10); ctx.stroke();
      ctx.fillStyle = '#4A2E1C'; ctx.beginPath(); ctx.ellipse(R + 4, 10, 16 * seal, 13 * seal, 0, 0, TAU); ctx.fill(); ctx.strokeStyle = '#2E1C10'; ctx.lineWidth = 2; ctx.beginPath(); ctx.ellipse(R + 4, 10, 9 * seal, 7 * seal, 0, 0, TAU); ctx.stroke(); }
    ctx.restore();
    // tutan el (yalnız rulo kalkınca): alttan girer
    const appr = ramp(t, tU - 1.3, tU - .45, E.io2);
    if (appr > 0) { const th2 = lerp(0, 1.9, lift), hp = [cx + lerp(0, 180, lift) - 83 * Math.sin(th2), cy + lerp(0, -20, lift) + 83 * Math.cos(th2) + 10]; fistArm(ctx, lerp2([hp[0] - 200, hp[1] + 500], hp, appr), Math.atan2(1, -.45), 7); }
    // duman: ince, yükselen
    if (burn > .1) { ctx.strokeStyle = `rgba(200,192,180,${(.45 * burn).toFixed(3)})`; ctx.lineWidth = 5; ctx.lineCap = 'round'; ctx.beginPath(); const sx = fx - 20, sy = fy - 50; for (let k = 0; k < 20; k++) { const xx = sx + Math.sin(t * 1.5 - k * .4) * (3 + k * .8), yy = sy - k * 12; k ? ctx.lineTo(xx, yy) : ctx.moveTo(xx, yy); } ctx.stroke(); }
  });

  // P019 · ayrıntı · C01 · kalem gelir, 'yazıyor'dan SCRIBERE DE, 'Merhamet'te CLEMENTIA kazınır (De clementia I.1.1, kamu malı Latince)
  plan('P019', (ctx, st) => SEN.tablet(ctx, st.t, st.p, { t0: st.at }));

  // P020 · yakın · C02 · 'İlk cümlesi'nde kamera ilk satıra kayar; NERO CAESAR … SPECVLI VICE
  //   C02@ayna: mumun yüzeyi parlar ve içinde genç imparatorun profili belirir (yansıma; soluk, mumun içinde kırpılı)
  const HAIR_NY = [[4.3, -9.9], [4.9, -11.2], [3.6, -13.1], [.8, -14.3], [-2.6, -14.1], [-5.4, -12.4], [-6.9, -9.6], [-7.1, -6.4], [-6.6, -3.6], [-5.4, -3.1], [-4.4, -4.8], [-3.4, -7.0], [-1.6, -8.6], [.6, -8.9], [1.8, -9.5], [3.2, -9.3]];
  const LK_NY = { hairPts: HAIR_NY, bfHair: '#17100C', noBand: true, noCurls: true, eyeS: .8, jaw: true, thin: 1.12, garment: 'robe', himation: true, robeCol: '#3A2A26', himCol: '#4A3030', noHemBand: true };
  plan('P020', (ctx, st) => {
    const t = st.t, tA = PE('P020', 0), face = ramp(t, tA - .1, tA + 1.0, E.io2);
    SEN.tablet(ctx, t, st.p, { z: [1.45, 1.52], shine: ramp(t, tA - .1, Se('C02') + .5, E.io2) });
    if (face > 0) {
      const q = [[560, 40], [980, 40], [980, 410], [560, 410]].map(p => SEN.yPl(p[0], p[1]));
      ctx.save(); ctx.beginPath(); poly(ctx, q); ctx.clip(); ctx.globalAlpha = .3 * face; ctx.globalCompositeOperation = 'multiply';
      const c = SEN.yPl(800, 330);
      figure(ctx, { x: c[0], y: c[1] + 120, s: 6.2, dir: -1, sty: { ...STY_FR, fill: '#5A3814', cut: '#B0864E' }, lk: LK_NY, still: true, p: { torso: 0, neck: 0, head: 0, mouthFlat: true, handN: 'flat', handF: 'flat' } });
      ctx.restore();
      // el yansımanın önünde kalsın: kalemli eli yeniden çiz (SEN.tablet'in aynı formülü)
      const T = SEN.yTimesC(), w = SEN.yWrite(t, T, T[0][0] - 1), tw = SEN.yPl(w.tip[0], w.tip[1]);
      SEN.writingHand(ctx, [tw[0], tw[1] - 16 * w.lift], HAND_A + .05 * Math.sin(t * 1.3), 1.7);
    }
  }, { over: (ctx, st) => kunye(ctx, 'Seneca, De clementia I.1.1', st.lt, st.d) });

  // P024 · yakın · C06 · Senatoya giden mektup (imparator adına, Seneca'nın elinden): kalem hızlı yazar (okunmaz karalama; metin korunmadı)
  //   C06@mektup: üstten yumruk mühür yüzüğünü kenardaki ipin ucuna basar, koyu kahve mühür kalır · 'komplo'da kamera mühre yaklaşır
  //   C06@talihiymiş: sol kanat menteşeden kapanır (mektup katlanır)
  const PM = new DOMMatrix().translate(470, 520).scale(1, .58).rotate(-9);
  const pl = (x, y) => { const q = PM.transformPoint(new DOMPoint(x, y)); return [q.x, q.y]; };
  function leaf(ctx, x0, front = true) {
    ctx.fillStyle = '#5A3E26'; ctx.fillRect(x0, 450, 500, 34);
    ctx.fillStyle = '#B08656'; ctx.fillRect(x0, 0, 500, 450); ctx.strokeStyle = '#5A3E26'; ctx.lineWidth = 3; ctx.strokeRect(x0, 0, 500, 450);
    if (!front) { ctx.strokeStyle = 'rgba(70,44,20,.5)'; ctx.lineWidth = 2; for (let i = 0; i < 9; i++) { ctx.beginPath(); ctx.moveTo(x0 + 10, 30 + i * 46); ctx.bezierCurveTo(x0 + 160, 20 + i * 46, x0 + 320, 44 + i * 46, x0 + 490, 34 + i * 46); ctx.stroke(); } return; }
    ctx.fillStyle = '#8E5E1E'; ctx.fillRect(x0 + 26, 26, 448, 398); ctx.strokeStyle = 'rgba(60,30,0,.5)'; ctx.strokeRect(x0 + 26, 26, 448, 398);
  }
  plan('P024', (ctx, st) => {
    const t = st.t, u = st.p, tM = PE('P024', 0), tT = PE('P024', 1), tK = Wd('C06', 'komplo');
    const fold = ramp(t, tT - .1, tT + .9, E.io2), push = ramp(t, tK - .2, tK + 1.2, E.io2);
    baseT(ctx);
    const mid = pl(760, 220), sp = pl(1040, 250);
    camAt(ctx, lerp(mid[0] - 40, mid[0], E.sine(u)) + (sp[0] - mid[0]) * .55 * push, mid[1] + 40 + (sp[1] - mid[1]) * .5 * push, lerp(1.4, 1.48, E.sine(u)) + .25 * push);
    SEN.brushRect(ctx, -400, -400, 2800, 2000, '#7A5A3A', 2401, { dens: .8 }); // masa (koyu ceviz)
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 900, 400, 900, 'rgba(255,220,160,.5)'); ctx.restore();
    // satırlar: okunmaz karalama, hızlı (C06 başından 'mektup'a)
    const N = 6, tA = st.at + .1, per = (tM - .2 - tA) / N;
    const M0 = ctx.getTransform(); ctx.setTransform(M0.multiply(PM));
    ctx.fillStyle = 'rgba(40,24,14,.35)'; ctx.fillRect(14, 24, 1040, 460);
    leaf(ctx, 520);
    let tip = null;
    for (let i = 0; i < N; i++) { const p = clamp((t - tA - i * per) / per); if (p <= 0) break; const y = 70 + i * 60, xe = lerp(556, 960, p);
      ctx.lineCap = 'round';
      for (const [col, w, dy] of [['#4A2C08', 5, 2], ['#EDCB82', 2.6, 0]]) { ctx.strokeStyle = col; ctx.lineWidth = w; ctx.beginPath(); for (let x = 556; x <= xe; x += 5) { const yy = y + dy + Math.sin(x * .33 + i * 2) * 9 * (.5 + .5 * Math.sin(x * .07)); x === 556 ? ctx.moveTo(x, yy) : ctx.lineTo(x, yy); if ((x / 5 | 0) % 11 === 0) { ctx.stroke(); ctx.beginPath(); ctx.moveTo(x + 8, yy); } } ctx.stroke(); }
      if (p < 1) tip = [xe, y]; }
    // ip ve mühür (kenarın dışında, katlanınca da görünür); mühür koyu kahve (kan okunmasın)
    const sealA = ramp(t, tM + .15, tM + .5, E.out2);
    ctx.strokeStyle = '#5A4330'; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(1020, 240); ctx.quadraticCurveTo(1060, 260, 1080, 300); ctx.stroke();
    if (sealA > 0) { ctx.fillStyle = '#4A2E1C'; ctx.beginPath(); ctx.ellipse(1085, 312, 34 * sealA, 30 * sealA, 0, 0, TAU); ctx.fill(); ctx.strokeStyle = '#2E1C10'; ctx.lineWidth = 4; ctx.beginPath(); ctx.ellipse(1085, 312, 20 * sealA, 17 * sealA, 0, 0, TAU); ctx.stroke(); }
    // sol kanat: menteşe (x 510) etrafında kapanır; yarıdan sonra arka yüzü (tahta) görünür
    { const sx = Math.cos(PI * fold); ctx.save(); ctx.translate(510, 0); ctx.scale(sx, 1); ctx.translate(-510, 0); leaf(ctx, 0, sx > 0); ctx.restore(); }
    ctx.fillStyle = '#5A3E26'; for (const y of [110, 340]) { ctx.beginPath(); ctx.ellipse(510, y, 16, 10, 0, 0, TAU); ctx.fill(); }
    ctx.setTransform(M0);
    // yazan el (hızlı), mühür basan yumruk
    if (tip) { const w = pl(tip[0], tip[1]); SEN.writingHand(ctx, [w[0], w[1] - 10], HAND_A + .08 * Math.sin(t * 14), 1.7); }
    const press = ramp(t, tM - .4, tM + .1, E.io2) * (1 - ramp(t, tM + .5, tM + 1.1, E.io2));
    if (press > 0) { const sP = pl(1085, 312); fistArm(ctx, lerp2([sP[0] + 300, sP[1] - 500], [sP[0] + 10, sP[1] - 20], press), Math.atan2(-1.2, .5), 7.5); }
  });
})();
