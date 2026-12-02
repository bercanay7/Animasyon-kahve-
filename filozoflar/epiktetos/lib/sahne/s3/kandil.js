// KANDIL seti, SAHİP-3: P068, P069, P070, P071, P073, P075, P076. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Ortak yardımcılar window.S3 (kaynak.js, ders.js) ve epk.js / fresk.js'ten.
// Alıcı ve hiciv yazarı adsız. Kandil başın arkasında değil (hale okunmasın). Bitiş ekranı (P076): orta-sağ ve üst boş.
'use strict';
(() => {
  const INK = SK.ink;
  const lampShelf = (ctx, x0, x1, y) => { ctx.fillStyle = '#5A2C16'; ctx.fillRect(x0, y, x1 - x0, 40); ctx.strokeStyle = INK; ctx.lineWidth = 2.4; ctx.strokeRect(x0, y, x1 - x0, 40); };
  // ayakta figür (ayaklar zeminde): o = {x, fl, s, dir, lk, seed, p, hN, hF, alpha}
  const stand = (ctx, o) => figure(ctx, { x: o.x, y: o.fl - 46.2 * o.s, s: o.s, dir: o.dir, sty: o.sty || STY_EPK, lk: o.lk, seed: o.seed, idle: .5, alpha: o.alpha, hold: o.hold,
    p: { torso: .03, neck: .04, head: 0, hipN: .02, knN: .04, hipF: -.03, knF: .04, ankN: 0, ankF: 0, handN: 'flat', handF: 'flat', mouthFlat: true, ...(o.p || {}) },
    ik: { fN: [o.x + 4 * o.s * o.dir, o.fl - 3, 0], fF: [o.x - 4 * o.s * o.dir, o.fl - 3, 0], ...(o.hN ? { hN: o.hN } : {}), ...(o.hF ? { hF: o.hF } : {}) } });
  // kese (deri, bağlı ağız)
  const purse = (ctx, x, y, k = 1) => { ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.fillStyle = '#7A4A26'; ctx.beginPath(); ctx.moveTo(-6, -14); ctx.quadraticCurveTo(-22, 2, -14, 16); ctx.quadraticCurveTo(0, 24, 14, 16); ctx.quadraticCurveTo(22, 2, 6, -14); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = INK; ctx.lineWidth = 2; ctx.stroke(); ctx.fillStyle = '#5A3218'; ctx.fillRect(-8, -18, 16, 6); ctx.strokeRect(-8, -18, 16, 6); ctx.beginPath(); ctx.moveTo(-6, -20); ctx.quadraticCurveTo(-10, -30, -2, -26); ctx.stroke(); ctx.restore(); };
  // alıcı (adsız, varlıklı: kısa sakal, iki renkli himation) ve hiciv yazarı (adsız, ince, sakalsız, tabletli)
  const LK_ALICI = { rf: true, smooth: true, noBand: true, beard: 'short', hair: 'nape', hairPts: HAIR_RF_N, noCurls: true, garment: 'robe', himation: true, robeCol: '#B0643A', himCol: '#4E2414', noHemBand: true };
  const LK_SATICI = { ...LK_KOLE, beard: 'short', hairPts: HAIR_RF_N, khiton: { col: '#5E2C18', edge: 1.1 } }; // satıcı: kısa khitonlu zanaatkâr, kısa sakallı (genç köleden ve alıcıdan ayrı)
  const LK_HICIV = { rf: true, smooth: true, noBand: true, beard: 'pointed', hair: 'nape', hairPts: HAIR_RF_N, noCurls: true, garment: 'robe', himation: true, robeCol: '#9A5230', himCol: '#6A3018', noHemBand: true, jaw: true };
  const S = () => window.S3;

  // P068 · geniş · G15 · Üç anlatı soluklaşır; ortada yalnız Epiktetos ve kandil (bacak görünmez: panolar simgesiyle: kol ve halka / değnek / örtülü yatak)
  //   G15@efendi: sol pano söner · G15@hastalık: sağ söner · ara: G15@bacak orta (değnek) söner, G15@kimin Epiktetos başını kaldırır · G15@sorusu#1: kamera kandile yaklaşır
  plan('P068', (ctx, st) => {
    const S3 = S(), t = st.t, tE = PE('P068', 0), tH = PE('P068', 1), tSo = PE('P068', 2), tBa = Wd('G15', 'bacak'), tKi = Wd('G15', 'kimin'), u = E.sine(st.p);
    const push = ramp(t, tSo - .3, st.end, E.io2);
    baseView(ctx); camAt(ctx, lerp(960, 1060, push), lerp(540, 760, push), lerp(1.0, 1.75, push));
    epkGlaze(ctx, { x: 960, y: 520, r: 1400, warm: 'rgba(150,88,50,.35)' }); wallBand(ctx, 70);
    const y0 = 120, h = 330, w = 440, xs = [150, 740, 1330];
    const p0 = 1 - ramp(t, tE - .1, tE + .9, E.lin), p1 = 1 - ramp(t, tBa - .1, tBa + .9, E.lin), p2 = 1 - ramp(t, tH - .1, tH + .9, E.lin);
    // sol: karanlıktan gelen kol ve altın halka (el pano dışında kalır)
    S3.reveal(ctx, p0, c => S3.panel(c, xs[0], y0, w, h, 430, 520, 2.1, g => {
      epkGlaze(g, { x: 1400, y: 500, r: 1300 }); const gr = g.createLinearGradient(200, 0, 1100, 0); gr.addColorStop(0, 'rgba(92,55,36,.97)'); gr.addColorStop(1, 'rgba(120,76,50,0)'); g.fillStyle = gr; g.fillRect(-400, -400, 1500, 2000);
      const a = grabArm(g, [-150, 120], [900, 1500], 36, { bend: 1, tint: 'rgba(70,40,26,.30)' }); bracelet(g, a.el, a.wr, 36);
    }), { seed: 71 });
    // orta: boş tabureye dayalı değnek
    S3.reveal(ctx, p1, c => S3.panel(c, xs[1], y0, w, h, 960, 640, 1.4, g => { epkGlaze(g, { x: 960, y: 460, r: 1300 }); epkFloor(g, 900); stool(g, 900, 900, 150, 180); S3.cane(g, [1060, 896], [960, 330], 11); }), { seed: 73 });
    // sağ: örtülü yatak (bacak örtünün altında)
    S3.reveal(ctx, p2, c => S3.panel(c, xs[2], y0, w, h, 1140, 640, 1.5, g => S3.bedWorld(g, t, { s: 7.2 })), { seed: 75 });
    // ortada Epiktetos (bel üstü; kadraj ayakları keser) ve önünde rafta kandil; 'kimin'de başını kaldırır
    const up = ramp(t, tKi - .2, tKi + .8, E.io2);
    S3.epk(ctx, t, { x: 700, fl: 1130, s: 6.4, head: .14 - .2 * up, neck: .06 - .06 * up, stool: false, hand: (kn, sh) => [kn[0] - 20, kn[1] - 16] });
    lampShelf(ctx, 940, 1300, 930);
    clayLamp(ctx, 1080, 914, 2.4, t, { flick: .3 * ramp(t, tSo - .2, tSo + .3, E.out3) * (1 - ramp(t, tSo + .5, tSo + 1.4, E.io2)) });
  }, { mb: 4 });

  // P069 · ayrıntı · H01 · Toprak kandil, alev (aşağıdan, yakın)
  //   H01@kandil: alev kıpırdar (sıçrar)
  plan('P069', (ctx, st) => {
    const t = st.t, tK = PE('P069', 0), u = E.sine(st.p), fl = ramp(t, tK - .05, tK + .2, E.out3) * (1 - ramp(t, tK + .4, tK + 1.3, E.io2));
    baseView(ctx); camAt(ctx, lerp(1060, 1100, u), lerp(470, 450, u), lerp(1.0, 1.06, u));
    epkGlaze(ctx, { x: 1200, y: 400, r: 1000, warm: 'rgba(150,88,50,.45)' });
    lampShelf(ctx, -200, 2200, 780);
    clayLamp(ctx, 900, 740, 12, t, { flick: .25 + .9 * fl });
  }, { mb: 4 });

  // P070 · orta · H02 · Bir alıcı keseyi verir, kandili alır; köşede hiciv yazarı not tutar
  //   H02@yazarı: yazar belirir (solda köşede, tabletine yazar) · H02@drahmi: kese el değiştirir, sonra alıcı kandili alır
  plan('P070', (ctx, st) => {
    const S3 = S(), t = st.t, tY = PE('P070', 0), tD = PE('P070', 1), tO = Wd('H02', 'ödemiş'), u = E.sine(st.p);
    baseView(ctx); camAt(ctx, lerp(1010, 1040, u), lerp(520, 510, u), lerp(1.04, 1.1, u));
    epkGlaze(ctx, { x: 1000, y: 460, r: 1400 }); wallBand(ctx, 140); epkFloor(ctx, 900);
    const fl = 900, give = ramp(t, tD - .5, tD + .4, E.io2), take = ramp(t, tO, tO + .9, E.io2);
    // kandil taburede; alıcı 'ödemiş'te alır (kandil eline geçer)
    const lampHome = [1000, fl - 132], aHand = [1170, 560];
    stool(ctx, 1000, fl, 130, 120);
    // satıcı (solda, sağa bakar), alıcı (sağda, sola bakar)
    const sHand = lerp2([880, 620], [960, 600], give), bHand = lerp2(lerp2([1170, 640], [1040, 600], give), aHand, take);
    const lp = lerp2(lampHome, [bHand[0] - 34, bHand[1] + 26], take); clayLamp(ctx, lp[0], lp[1], 1.6, t);
    stand(ctx, { x: 800, fl, s: 6.2, dir: 1, lk: LK_SATICI, seed: 51, hN: sHand, p: { head: .04 } });
    stand(ctx, { x: 1300, fl, s: 6.6, dir: -1, lk: LK_ALICI, seed: 52, hN: bHand, p: { head: .02, handN: take > .5 ? 'fist' : 'flat' } });
    // kese: alıcının elinde → 'drahmi'de satıcının eline
    const pz = give < 1 ? lerp2([bHand[0] - 6, bHand[1] + 14], [sHand[0] + 6, sHand[1] + 14], E.io2(clamp((t - tD) / .5))) : [sHand[0] + 6, sHand[1] + 14];
    purse(ctx, pz[0], pz[1], 1.2);
    // hiciv yazarı: sol köşede oturur, tabletine yazar; 'yazarı'nda belirir
    S3.reveal(ctx, ramp(t, tY - .25, tY + .6, E.lin), c => {
      const s2 = 5.2, x = 260, w = Math.sin(t * 9) * 4;
      stool(c, x - 6, fl, 110, 27 * s2 - 10);
      const f = { x, y: fl - 27 * s2, s: s2, dir: 1, sty: STY_EPK, lk: LK_HICIV, seed: 53, idle: .5, extra: drape(LK_HICIV.himCol),
        p: { torso: .2, neck: .16, head: .26, hipN: 1.5, knN: 1.55, hipF: 1.45, knF: 1.5, ankN: 0, ankF: 0, handN: 'fist', handF: 'flat', mouthFlat: true }, ik: { fN: [x + 24 * s2, fl - 3, 0], fF: [x + 23 * s2, fl - 3, 0] } };
      const { J, M } = joints(c, f), kn = jointPt(c, M, J.LN.knee), hip = jointPt(c, M, J.hip), tc = lerp2(hip, kn, .62); tc[1] -= 18;
      f.ik.hN = [tc[0] + 10 + w, tc[1] - 22]; f.ik.hF = [tc[0] + 30, tc[1] + 6];
      figure(c, f);
      c.save(); c.translate(tc[0], tc[1]); c.fillStyle = '#8A5A34'; c.fillRect(-34, -18, 68, 36); c.fillStyle = '#4A2E1C'; c.fillRect(-30, -15, 60, 30); c.restore(); // tablet
      c.save(); c.strokeStyle = '#2A1A10'; c.lineWidth = 3; c.lineCap = 'round'; c.beginPath(); c.moveTo(f.ik.hN[0] - 2, f.ik.hN[1] - 12); c.lineTo(f.ik.hN[0] - 14, f.ik.hN[1] + 12); c.stroke(); c.restore(); // kalem
    }, { seed: 77 });
  }, { mb: 4 });

  // P071 · yakın · H03 · Alıcı kandil ışığında rulo okur; hiciv yazarı güler (kandil başın önünde ve altında; başın arkasında değil)
  //   H03@ışığında: rulo açılır · ara: H03@kavuşacağını alıcı ruloya eğilir, H03@hiciv kamera yazara kayar · H03@gülüyor: yazarın omzu sarsılır
  plan('P071', (ctx, st) => {
    const t = st.t, tI = PE('P071', 0), tG = PE('P071', 1), tK = Wd('H03', 'kavuşacağını'), tH = Wd('H03', 'hiciv'), u = E.sine(st.p);
    const pan = ramp(t, tH - .2, tG + .3, E.io2);
    baseView(ctx); camAt(ctx, lerp(900, 1080, pan), 540, lerp(1.0, 1.04, u));
    epkGlaze(ctx, { x: 1100, y: 600, r: 1100, warm: 'rgba(150,88,50,.45)' });
    // hiciv yazarı arkada sağda, küçük; 'gülüyor'da omzu sarsılır, ağzı açılır
    const lg = t > tG - .05 ? Math.exp(-(t - tG) * .7) : 0, sh = lg * Math.abs(Math.sin((t - tG) * 15));
    const s2 = 8, x2 = 1720, fl2 = 1040;
    stool(ctx, x2 + 6, fl2, 130, 27 * s2 - 10);
    figure(ctx, { x: x2, y: fl2 - 27 * s2, s: s2, dir: -1, sty: STY_EPK, lk: LK_HICIV, seed: 53, idle: .5, extra: drape(LK_HICIV.himCol),
      p: { torso: .04 - .1 * sh, neck: .02 - .08 * sh, head: -.06 - .14 * lg - .06 * sh, breath: sh * 2.5, hipN: 1.5, knN: 1.55, hipF: 1.45, knF: 1.5, handN: 'flat', handF: 'flat', smile: .5 * lg, mouthOpen: .5 * sh, mouthFlat: lg <= 0 } });
    // masa (önde, alçak): yazarın bacaklarını örter; kandil üstünde
    ctx.fillStyle = '#6A3420'; ctx.fillRect(-200, 930, 2400, 300); ctx.strokeStyle = INK; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-200, 930); ctx.lineTo(2400, 930); ctx.stroke();
    // alıcı yakın planda (baş ve omuz), sağa bakar; 'kavuşacağını'nda ruloya eğilir
    const lean = ramp(t, tK - .2, tK + .8, E.io2), open = ramp(t, tI - .1, tI + .9, E.io2), s = 19, x = 560;
    const fB = { x, y: 1300, s, dir: 1, sty: STY_EPK, lk: LK_ALICI, seed: 52, idle: .4, faceW: 1.1, extra: shoulderCloak(LK_ALICI.himCol),
      p: { torso: .1 + .08 * lean, neck: .12 + .08 * lean, head: .2 + .1 * lean, handN: 'flat', handF: 'flat', mouthFlat: true, blink: .25 * lean } };
    const cx = 1000 + 20 * lean, cy = 830, half = lerp(20, 170, open);
    fB.ik = { hN: [cx + half - 46, cy + 34], hF: [cx - half + 30, cy + 40] }; fB.p.handN = 'fist';
    figure(ctx, fB);
    // rulo: iki sap arası açılır; okunmaz satırlar
    ctx.save(); ctx.fillStyle = '#F1E4C6'; ctx.fillRect(cx - half, cy - 70, half * 2, 140); ctx.strokeStyle = 'rgba(74,48,32,.6)'; ctx.lineWidth = 2; ctx.strokeRect(cx - half, cy - 70, half * 2, 140);
    if (open > .3) window.S3.rows(ctx, cx - half + 20, cy - 44, half * 2 - 40, 4, 26, 141, { k: .55, lw: 2.2, a: clamp((open - .3) / .5) });
    for (const xe of [cx - half, cx + half]) { ctx.fillStyle = '#E3CDA4'; ctx.beginPath(); ctx.ellipse(xe, cy, 16, 78, 0, 0, TAU); ctx.fill(); ctx.strokeStyle = '#4A3020'; ctx.lineWidth = 2.4; ctx.stroke(); }
    ctx.restore();
    // kandil masada, rulonun önünde (yüzün altında, önünde)
    clayLamp(ctx, 1330, 922, 2.8, t, { flick: .2 * ramp(t, tK, tK + .3, E.out3) * (1 - ramp(t, tK + .5, tK + 1.2, E.io2)) });
  }, { mb: 4 });

  // P073 · geniş · H05 · Ekran ikiye: solda efendinin elleri, sağda hasta yatağı; ortada aynı sakin yüz. İki levha yan yana, saydamlıkla karışmaz.
  //   H05@zalimin: sol belirir · H05@hastalığın: sağ belirir · H05@hayatıdır: iki yan söner, yüz kalır (kamera yüze yaklaşır)
  plan('P073', (ctx, st) => {
    const S3 = S(), t = st.t, tZ = PE('P073', 0), tH = PE('P073', 1), tY = PE('P073', 2), u = E.sine(st.p);
    const push = ramp(t, tY - .1, st.end, E.io2);
    baseView(ctx); camAt(ctx, lerp(960, 960, push), lerp(520, 500, push), lerp(1.0, 1.5, push) + .02 * u);
    epkGlaze(ctx, { x: 960, y: 480, r: 1400 }); wallBand(ctx, 100); epkFloor(ctx, 950);
    const y0 = 170, h = 680, gone = ramp(t, tY - .1, tY + 1.0, E.lin);
    const pL = ramp(t, tZ - .2, tZ + .6, E.lin) * (1 - gone), pR = ramp(t, tH - .2, tH + .6, E.lin) * (1 - gone);
    S3.reveal(ctx, pL, c => S3.tri(c, t, 0, 80, y0, 620, h, { f0: [760, 700], z0: 1.75 }), { seed: 81 });
    S3.reveal(ctx, pR, c => S3.tri(c, t, 2, 1220, y0, 620, h, { z2: 1.45 }), { seed: 83 });
    // ortada kölenin sakin yüzü (kapak A'nın yüzü; kapalı ağızlı kısa gülümseme)
    S3.panel(ctx, 730, y0, 460, h, 1062, 190, 11.5, c => { epkGlaze(c, { x: 1300, y: 420, r: 1300 }); wallBand(c, 150);
      const fS = kSlave(t, S3.kP(.3, .06 * (1 - ramp(t, tY - .1, tY + .8, E.io2))), {}); fS.lk = { ...LK_KOLE, jaw: false }; /* Fable [6]: sakin, kısa kavis, çene çizgisi yok; 'hayatıdır'da düz ağız */ fS.preArm = seatPatch('#7A3A22'); shadedFigure(c, fS, { light: { x: 1000, y: 240, r: 260, c: 'rgba(255,190,120,A)', a: .12 } }); }); // yalnız köle (kollar ve gölge çizilmez: hız)
  }, { mb: 4 });

  // P075 · yakın · H07 · Kandil ve boş tabure
  //   H07@suçlusu: alev kıpırdar · H07@koyarsın: kamera durur (yavaşlayarak)
  plan('P075', (ctx, st) => {
    const t = st.t, tS = PE('P075', 0), tK = PE('P075', 1);
    const cam = E.out3(clamp((t - st.at) / (tK + .3 - st.at))), fl = ramp(t, tS - .05, tS + .2, E.out3) * (1 - ramp(t, tS + .4, tS + 1.3, E.io2));
    baseView(ctx); camAt(ctx, lerp(1060, 960, cam), lerp(640, 600, cam), lerp(1.45, 1.6, cam));
    epkGlaze(ctx, { x: 1100, y: 520, r: 1100, warm: 'rgba(150,88,50,.4)' }); wallBand(ctx, 260); epkFloor(ctx, 900);
    stool(ctx, 820, 900, 170, 200);
    clayLamp(ctx, 1160, 892, 2.6, t, { flick: .15 + .9 * fl });
  }, { mb: 4 });

  // P076 · geniş · H08-0.3 · Bitiş ekranı (son 20 sn): krem zemin, kandil solda; orta-sağ ve üst YouTube öğelerine boş; uzakta fresk sarayın kapısı
  //   H08@Seneca: uzakta fresk kapısı aralanır · H08@ekranda: kapı aralığında yaşlı bir siluet profil (Seneca) belirir, sağdaki boş alana bakar
  //   ara: H08@gönderdi Seneca başını hafifçe eğer; sessizlikte (H08 sonuna bağlı): alev üç kez kıpırdar, Seneca başını iki kez hafif oynatır, kapı aralığının ışığı bir kez soluklanır
  const LK_SEN = { hair: 'nape', hairPts: HAIR_BALD, beard: 'short', eyeS: .82, bfHair: '#17100C', noBand: true, noCurls: true, garment: 'robe', himation: true, robeCol: '#33302A', himCol: '#4A3A2C', noHemBand: true };
  plan('P076', (ctx, st) => {
    const t = st.t, tS = PE('P076', 0), tE = PE('P076', 1), tEnd = Se('H08'), u = E.sine(st.p);
    baseView(ctx); camAt(ctx, lerp(960, 940, u), lerp(540, 548, u), lerp(1.0, 1.025, u));
    epkGlaze(ctx, { x: 1100, y: 420, r: 1500 }); epkFloor(ctx, 930);
    // uzak kapı: duvarda dar bir aralık; arkasında Pompei kırmızısı fresk oda (Roma: Seneca'nın dünyası)
    const dx = 580, dy = 560, dw = 150, dh = 370, open = ramp(t, tS - .2, tS + 1.0, E.io2), breath = .1 * Math.sin(Math.max(0, t - tEnd - 7.5) * 1.2) * ramp(t, tEnd + 7, tEnd + 8, E.io2) * (1 - ramp(t, tEnd + 11, tEnd + 12.5, E.io2));
    ctx.save(); ctx.beginPath(); ctx.rect(dx, dy, dw, dh); ctx.clip();
    ctx.fillStyle = FR.red; ctx.fillRect(dx, dy, dw, dh); ctx.fillStyle = FR.ochre; ctx.fillRect(dx, dy + dh - 60, dw, 60); ctx.fillStyle = FR.redD; ctx.fillRect(dx, dy, dw, 40);
    ctx.globalAlpha = .35 + breath; glow(ctx, dx + dw * .6, dy + dh * .5, 160, 'rgba(255,214,150,.6)'); ctx.globalAlpha = 1;
    // Seneca: 'ekranda'da kapı aralığında belirir (koyu fresk silueti, profil, sağa bakar)
    const tGo = Wd('H08', 'gönderdi'), sa = ramp(t, tE - .2, tE + .8, E.io2), nod = .05 * ramp(t, tGo - .1, tGo + .6, E.io2) * (1 - ramp(t, tGo + 1.4, tGo + 2.4, E.io2)) + .05 * Math.sin(Math.max(0, t - tEnd - 3.5) * 2) * ramp(t, tEnd + 3.3, tEnd + 3.8, E.io2) * (1 - ramp(t, tEnd + 5.2, tEnd + 6, E.io2))
      + .06 * ramp(t, tEnd + 11.3, tEnd + 12.3, E.io2);
    if (sa > 0) S3sen(ctx, dx + 56, dy + dh - 50, 2.35, sa, nod);
    // kapı kanadı: 'Seneca'da içe doğru açılır (daralır)
    const lw = dw * (1 - .78 * open); ctx.fillStyle = '#6E3A22'; ctx.fillRect(dx + dw - lw, dy, lw, dh); ctx.strokeStyle = INK; ctx.lineWidth = 2; ctx.strokeRect(dx + dw - lw, dy, lw, dh);
    for (let k = 1; k < 3; k++) { ctx.beginPath(); ctx.moveTo(dx + dw - lw + lw * k / 3, dy + 6); ctx.lineTo(dx + dw - lw + lw * k / 3, dy + dh - 6); ctx.stroke(); }
    ctx.restore();
    ctx.strokeStyle = SK.clayD; ctx.lineWidth = 14; ctx.strokeRect(dx - 7, dy - 7, dw + 14, dh + 7); ctx.strokeStyle = INK; ctx.lineWidth = 2; ctx.strokeRect(dx - 14, dy - 14, dw + 28, dh + 14);
    // kandil solda, alçak rafta (başın arkasında değil; tek sıcak odak)
    const gust = [1.5, 5.5, 9.5, 13.5].reduce((a, o) => a + ramp(t, tEnd + o - .05, tEnd + o + .2, E.out3) * (1 - ramp(t, tEnd + o + .4, tEnd + o + 1.3, E.io2)), 0);
    lampShelf(ctx, 120, 470, 860);
    clayLamp(ctx, 290, 842, 2.6, t, { flick: .15 + .8 * gust + .4 * ramp(t, tS - .05, tS + .2, E.out3) * (1 - ramp(t, tS + .4, tS + 1.2, E.io2)) });
  }, { mb: 4 });
  function S3sen(ctx, x, fl, s, a, nod) {
    figure(ctx, { x, y: fl - 46.2 * s, s, dir: 1, sty: STY_FR, lk: LK_SEN, seed: 61, idle: .6, alpha: a,
      p: { torso: .05, neck: .06 + nod * .5, head: .04 + nod, hipN: .02, knN: .04, hipF: -.03, knF: .04, shN: .1, elN: .4, shF: -.05, elF: .3, handN: 'flat', handF: 'flat', mouthFlat: true },
      ik: { fN: [x + 4 * s, fl - 3, 0], fF: [x - 4 * s, fl - 3, 0] } });
  }
})();
