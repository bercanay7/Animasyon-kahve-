// VASIYET seti, SAHİP-3: P036, P038, P039, P040, P041, P042, P050, P052. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Oda, K3 kapısının sceneY sahnesinin (lib/ari.js) parametreli kopyasıdır: aynı yatak, örtü, şal, kâtip ve kapı;
// kamera, kapı açıklığı, baş ve kâtip eylemleri plana göre verilir. Ortak yardımcılar (door, tabletY, scrollY, lapDrapeY, head34, LK_*) ari.js'ten ödünç.
// Genel adlar s3 önekli ya da IIFE içinde. Her eylem planlar.json eylemine (PE) ya da cümledeki kelimeye (Wd) bağlı; sabit saniye yok.
'use strict';
(() => {
  const S3 = window.S3 = window.S3 || {};
  const io = E.io2;

  // ---------- kapı (ari.js door() kopyası; Tur 4) ----------
  // Fable: genç çıkıyor mu giriyor mu belli değildi. Burada: 'azat'ta eşikte geri bakar (¾ baş), sonra sırtı odaya dönük DIŞARI, sokağın derinine
  // iki adım atar (her adımda küçülür ve yükselir: uzaklaşma), ardından kanat kapanır (closeT). Zincir, halka yok; elinde torba.
  function kapi(ctx, open, t, tA, P, closeT = Infinity) {
    const D = Y_DOOR, w = D.x1 - D.x0, h = D.y1 - D.y0;
    ctx.fillStyle = SK.clayD; ctx.fillRect(D.x0 - 24, D.y0 - 28, w + 48, h + 28); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.6; ctx.strokeRect(D.x0 - 24, D.y0 - 28, w + 48, h + 28);
    ctx.save(); ctx.beginPath(); ctx.rect(D.x0, D.y0, w, h); ctx.clip();
    ctx.fillStyle = '#ECDCBC'; ctx.fillRect(D.x0, D.y0, w, h);
    ctx.fillStyle = '#CFAA80'; ctx.fillRect(D.x0, D.y0 + h * .2, w, h * .5); ctx.strokeStyle = 'rgba(74,48,32,.4)'; ctx.lineWidth = 1.6; for (let k = 1; k < 4; k++) { ctx.beginPath(); ctx.moveTo(D.x0, D.y0 + h * .2 + k * h * .125); ctx.lineTo(D.x1, D.y0 + h * .2 + k * h * .125); ctx.stroke(); }
    ctx.fillStyle = '#D9B98E'; ctx.fillRect(D.x0, D.y0 + h * .7, w, h * .3); // sokak zemini (derin: yukarı doğru uzaklaşır)
    if (t > tA - .5 && t < closeT + .6) {
      const s = 4.4, tW = tA + .65, back = t < tW;
      const dep = ramp(t, tW, tW + 1.0, E.io2);              // iki adımda uzaklaşma (0 → 1)
      const k = lerp(1, .62, dep), gy = lerp(D.y1 - 4, D.y0 + h * .76, dep), cx = lerp(D.x0 + 70, D.x0 + 120, dep);
      const step = { x: cx, poz: null };
      const yol = yurur({ t0: tA - .5, t1: P.t1 + 1, x0: cx, dir: 1, s, tip: 'yuru', go: t2 => ramp(t2, tW, tW + .2, E.io2) * (1 - ramp(t2, tW + .9, tW + 1.1, E.io2)) });
      const stt = { ...yol(t), x: cx };
      ctx.save(); ctx.translate(cx, gy); ctx.scale(k, k); ctx.translate(-cx, -gy);
      const f = walkerFig(stt, gy, s, 1, { sty: STY_ARI, lk: LK_AZT, seed: 61, idle: .3, hold: { N: sackHold }, p: { torso: .06, shN: -.05, elN: .1 } });
      if (back) f.head34 = (G, J) => G.at(J.neckT, J.headA, () => { G.g.scale(-1, 1); head34(G, { pal: PAL_AZT, young: true }); });
      figure(ctx, f); ctx.restore();
    }
    ctx.restore();
    const op = open * (isFinite(closeT) ? 1 - ramp(t, closeT, closeT + .7, E.io2) : 1);
    const pw = w * (1 - .8 * op);
    ctx.fillStyle = '#6E331B'; ctx.fillRect(D.x0, D.y0, pw, h); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.4; ctx.strokeRect(D.x0, D.y0, pw, h);
    ctx.strokeStyle = 'rgba(14,9,7,.45)'; ctx.lineWidth = 1.6; for (let k = 1; k < 4; k++) { ctx.beginPath(); ctx.moveTo(D.x0 + pw * k / 4, D.y0 + 6); ctx.lineTo(D.x0 + pw * k / 4, D.y1 - 6); ctx.stroke(); }
    ctx.fillStyle = SK.clay; ctx.fillRect(D.x0 - 28, D.y1, w + 56, 14); ctx.strokeStyle = SK.ink; ctx.strokeRect(D.x0 - 28, D.y1, w + 56, 14);
  }
  S3.kapi = kapi;
  // ara kare (P047, P049): eşikteki azatlı genç, kapıya yakın kamera. o: {tA (geri bakış anı), closeT, P}
  S3.kapiKare = (ctx, t, o) => {
    baseT(ctx); camAt(ctx, 1090, 450, 1.75);
    lightGround(ctx, { x: 1100, y: 420, r: 1300 }); meander(ctx, -400, 2400, 64, 40, 'rgba(122,58,34,.6)');
    ctx.fillStyle = 'rgba(160,110,70,.2)'; ctx.fillRect(-400, 740, 2800, 500);
    kapi(ctx, 1, t, o.tA, o.P, o.closeT ?? Infinity);
  };
  // ---------- oda (sceneY kopyası, parametreli) ----------
  // o: { cam: [fx, fy, z] (st.p ile çağıran hesaplar), doorOpen, tA (kapıdan çıkan gencin 'azat' anı; yoksa Infinity), P: {t0,t1},
  //      talk (0..1 dudak), opn (rulo açıklığı 0..1), headDown (0..1: baş öne eğilir, susar), katUp (0..1: kâtip başını kaldırır), katWrite (0..1 yazma hızı),
  //      ariTurn (0..1: Aristoteles başını kapıya, sağ üste çevirir) }
  function oda(ctx, t, o) {
    const P = o.P;
    baseT(ctx); camAt(ctx, ...o.cam);
    lightGround(ctx, { x: 1100, y: 420, r: 1300 });
    meander(ctx, -400, 2400, 64, 40, 'rgba(122,58,34,.6)');
    ctx.fillStyle = 'rgba(160,110,70,.2)'; ctx.fillRect(-400, 740, 2800, 500);
    ctx.strokeStyle = 'rgba(122,58,34,.5)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-400, 740); ctx.lineTo(2400, 740); ctx.stroke();
    kapi(ctx, o.doorOpen || 0, t, o.tA ?? Infinity, P, o.closeT ?? Infinity);
    // kâtip (sağda, tabureye oturmuş, sola bakar; dizindeki tablete yazar)
    const sK = 10.5, kx = 1540, fl = 1010, ky = fl - 23 * sK;
    const ku = clamp(o.katUp || 0), kw = o.katWrite ?? 1;
    const wr = (t - P.t0) * 1.3 * kw, wob = Math.sin(t * 10) * 6 * kw * (1 - ku);
    const fK = { x: kx, y: ky, s: sK, dir: -1, sty: STY_ARI, lk: LK_KAT, seed: 12, idle: .4, margin: 22, // kenar payı (varsayılan 34 birim): ara katman alanı küçülür, kare süresi düşer
      p: { torso: .2 - .06 * ku, neck: .2 - .14 * ku, head: .26 - .3 * ku, hipN: 1.55, knN: 1.65, hipF: 1.45, knF: 1.6, ankN: 0, ankF: 0, handN: 'fist', handF: 'flat', mouthFlat: true },
      ik: { fN: [kx - 22 * sK, fl - 3, 0], fF: [kx - 18 * sK, fl - 3, 0] } };
    const Wm = ctx.getTransform();
    { const { J, M } = joints(ctx, fK); const kn = jointPt(ctx, M, J.LN.knee), hip = jointPt(ctx, M, J.hip); const tc = lerp2(hip, kn, .62); tc[1] -= 24;
      fK.ik.hN = [tc[0] + 32 - 56 * (wr % 1) * (1 - ku) + wob, tc[1] - 28 - 30 * ku]; fK.ik.hF = [tc[0] + 44, tc[1] + 8];
      fK.preArm = (G, J2) => { G.drapeCol = LK_KAT.himCol; lapDrapeY(G, J2); tabletY(G, Wm, tc, .06, 92, 52, clamp((t - P.t0) / 8)); };
      fK.extra = (G) => { const g = G.g; g.save(); g.setTransform(Wm); const h = fK.ik.hN; g.strokeStyle = '#2A1A10'; g.lineWidth = 3.2; g.lineCap = 'round'; g.beginPath(); g.moveTo(h[0] - 4, h[1] - 17); g.lineTo(h[0] - 23, h[1] + 15); g.stroke(); g.restore(); }; }
    figure(ctx, fK);
    // yatak
    const BY = 905;
    ctx.fillStyle = SK.clayD; ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.6;
    ctx.fillRect(90, BY + 22, 1440, 36); ctx.strokeRect(90, BY + 22, 1440, 36);
    for (const lx of [150, 1450]) { ctx.fillRect(lx - 16, BY + 58, 32, 140); ctx.strokeRect(lx - 16, BY + 58, 32, 140); }
    ctx.fillStyle = '#C49A72'; ctx.beginPath(); ctx.roundRect(80, BY - 18, 1460, 48, 18); ctx.fill(); ctx.stroke();
    // sırtın arkasına dürülmüş şal (omuz hizasının altında; başın arkasında hiçbir şey yok)
    ctx.fillStyle = '#5E2C18'; ctx.beginPath(); spline(ctx, [[170, BY - 10], [160, BY - 120], [230, BY - 190], [380, BY - 200], [470, BY - 150], [480, BY - 20]], true, .8); ctx.fill(); ctx.stroke();
    ctx.strokeStyle = 'rgba(201,112,63,.5)'; ctx.lineWidth = 2; for (let k = 0; k < 3; k++) { ctx.beginPath(); ctx.moveTo(200 + k * 20, BY - 150 + k * 40); ctx.quadraticCurveTo(320, BY - 175 + k * 45, 455, BY - 140 + k * 40); ctx.stroke(); }
    // Aristoteles: yarı doğrulmuş, sağa döner; ¾ baş; düz ağız
    const s = 16, px = 560, py = BY - 34;
    const hd = clamp(o.headDown || 0), at = clamp(o.ariTurn || 0);
    const opn = clamp(o.opn || 0);
    const sc = [px + 200, py - 330], sw = lerp(56, 230, opn);
    const fA = { x: px, y: py, s, dir: 1, sty: STY_ARI, lk: LK_ARI, seed: 7, idle: .25, margin: 22,
      p: { torso: -.3 + .05 * hd, neck: .2 + .16 * hd - .08 * at, head: .08 + .2 * hd - .12 * at, hipN: 1.52, knN: .08, hipF: 1.5, knF: .1, ankN: -.2, ankF: -.2, handN: 'fist', handF: 'fist', mouthFlat: true, breath: Math.sin((t - P.t0) * 1.1) * .6 },
      ik: { hN: [sc[0] + sw / 2 - 46, sc[1] + 34 + 10 * hd], hF: [sc[0] - sw / 2 - 30, sc[1] + 30 + 10 * hd] } };
    fA.head34 = (G, J) => G.at(J.neckT, J.headA, () => head34(G, { pal: PAL_ARI, blink: fA.p.blink, talk: o.talk || 0 }));
    const scH = [sc[0], sc[1] + 10 * hd];
    fA.extra = (G) => scrollY(G, Wm, scH, sw, true);
    figure(ctx, fA);
    // örtü: pişmiş toprak turuncusu, dikey kıvrımlı, yatağın önüne sarkar (kefen/sanduka okunmasın)
    ctx.fillStyle = '#B0643A'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.6;
    const top = [[400, BY - 40], [425, BY - 165], [560, BY - 190], [760, BY - 140], [960, BY - 150], [1140, BY - 108], [1320, BY - 118], [1395, BY - 80], [1420, BY - 20]];
    const hem = [[1440, BY + 104], [1300, BY + 92], [1150, BY + 112], [1000, BY + 94], [850, BY + 112], [700, BY + 95], [550, BY + 108], [420, BY + 92]];
    ctx.beginPath(); spline(ctx, top.concat(hem), true, .6); ctx.fill(); ctx.stroke();
    ctx.strokeStyle = 'rgba(14,9,7,.38)'; ctx.lineWidth = 2; for (let k = 0; k < 7; k++) { const x = 560 + k * 130, y0 = BY - 150 + (k % 2) * 30 + k * 6; ctx.beginPath(); ctx.moveTo(x, y0); ctx.quadraticCurveTo(x + 14, (y0 + BY + 95) / 2, x - 4 + (k % 2) * 8, BY + 98); ctx.stroke(); }
    ctx.strokeStyle = 'rgba(14,9,7,.3)'; ctx.beginPath(); ctx.moveTo(470, BY + 8); ctx.quadraticCurveTo(900, BY + 26, 1410, BY + 10); ctx.stroke();
  }
  S3.oda = oda;
  // dikte: dudak kıpırtısı (t0–t1 arasında; sesin olduğu yerde)
  const talkAt = (t, t0, t1) => (t > t0 && t < t1 ? Math.max(0, Math.sin(t * 8.1) * Math.sin(t * 2.7)) * .5 : 0);
  const PLs = st => ({ t0: st.at, t1: st.end });

  // ---------- P038 · yakın · E03 · Yatakta Aristoteles yazdırır, kâtip yazar (kapı Y1) ----------
  //   E03@kemikleri: Aristoteles bir an susar, başını çevirir (öne, örtüye eğilir)
  //   ara eylemler (5 sn'yi aşan boşluk 6,7 sn): 'çünkü'de başı geri gelir, dikte sürer; 'istemişti'de kâtip başını kaldırır
  plan('P038', (ctx, st) => {
    const t = st.t, tK = PE('P038', 0), tC = Wd('E03', 'çünkü'), tI = Wd('E03', 'istemişti');
    const u = E.sine(st.p);
    const hd = ramp(t, tK, tK + .6, io) * (1 - ramp(t, tC - .3, tC + .4, io));
    const talk = hd > .2 ? 0 : talkAt(t, S('E03'), tK) + talkAt(t, tC, Se('E03'));
    oda(ctx, t, { P: PLs(st), cam: [lerp(845, 860, u), lerp(538, 530, u), lerp(1.1, 1.15, u)], talk, headDown: hd, katUp: ramp(t, tI, tI + .5, io), katWrite: 1 - ramp(t, tI - .2, tI + .3, io) });
  });

  // ---------- P041 · orta · E06 · Rulo açılır, 'satılmasın' (kapı Y2–Y4); 'azat'ta genç eşikte geri bakıp çıkar ----------
  // K3 sahnesi (sceneY) aynı kurulumla; kamera orta (P038 yakından ayrışsın). Ara eylem (5,5 sn'lik boşluk): 'yaşa'da kâtip başını kaldırıp
  // Aristoteles'e bakar (yazmayı bırakır), 'azat'tan sonra yeniden yazar.
  plan('P041', (ctx, st) => {
    const t = st.t, tSa = PE('P041', 0), tA = PE('P041', 1), tQ = Wd('E06', 'bana'), tY = Wd('E06', 'yaşa');
    const u = E.sine(st.p);
    const ku = ramp(t, tY, tY + .5, io) * (1 - ramp(t, tA + .4, tA + 1.0, io));
    oda(ctx, t, { P: PLs(st), cam: [lerp(880, 900, u), lerp(560, 552, u), lerp(.96, 1.01, u)], tA, closeT: tA + 1.45, doorOpen: ramp(t, tA - .9, tA - .2, io), // Tur 4: iki adım dışarı, sonra kanat kapanır
      talk: t > tQ && t < Se('E06') ? Math.max(0, Math.sin(t * 8.1) * Math.sin(t * 2.7)) * .5 : 0, opn: ramp(t, tSa - .1, tSa + .7, io), katUp: ku, katWrite: 1 - ku });
  });

  // ---------- tablet yakın planı (P039, P042): kâtibin dizindeki mumlu tablet, kalem harf harf kazır; arkada kapı ----------
  // Dünya: kendi küçük sahnesi (oda ile aynı palet). Kâtip büyük ölçekte sağda (yalnız baş, omuz ve kollar kadrajda), tablet ortada.
  const TB = { c: [860, 640], w: 760, h: 380, ang: .05 };
  // satırlar: Yunanca bitişik büyük harf, kaynak/diogenes_laertios_V_1-35_grc.txt'ten programla (tools: scratchpad s3/grc.py; aksan ve imler düşer)
  const DL_V13 = 'ΕΡΠΥΛΛΙΔΟΣΟΤΙΣΠΟΥΔΑΙΑΠΕΡΙΕΜΕΕΓΕΝΕΤΟ'; // DL V.13 "Ἑρπυλλίδος, ὅτι σπουδαία περὶ ἐμὲ ἐγένετο" (bana karşı iyi davrandı)
  const DL_V15_SIMON = 'ΕΙΣΠΑΙΔΑΛΛΟΝΗΠΑΙΔΑΠΡΙΑΣΘΑΙΗΑΡΓΥΡΙΟΝΕΠΙΔΟΥΝΑΙ'; // DL V.15 "εἰς παῖδʼ ἄλλον, ἢ παῖδα πρίασθαι ἢ ἀργύριον ἐπιδοῦναι" (Simon'a köle alınsın)
  const DL_V15_AZAT = 'ΟΤΑΝΔΕΝΗΛΙΚΙΑΓΕΝΩΝΤΑΙΕΛΕΥΘΕΡΟΥΣΑΦΕΙΝΑΙΚΑΤΑΞΙΑΝ'; // DL V.15 "ὅταν δʼ ἐν ἡλικίᾳ γένωνται, ἐλευθέρους ἀφεῖναι κατʼ ἀξίαν"
  const split = (s, n) => { const L = []; for (let i = 0; i < s.length; i += n) L.push(s.slice(i, i + n)); return L; };
  S3.split = split;
  // satır listesi: [{s, p}] p yazılma oranı; tip: kalem ucu (tablet yereli)
  const TL_H = 40, TL_X0 = -TB.w / 2 + 46, TL_Y0 = -TB.h / 2 + 62, TL_DY = 62;
  function lineTip(s, p, row) { const n = [...s].length, q = clamp(p) * n; let x = 0, k = 0; for (const ch of s) { const g = DIP[ch] || DIP[' ']; if (k + 1 <= q) x += (g[0] + .22) * TL_H; else { x += (q - k) * g[0] * TL_H; break; } k++; } return [TL_X0 + x, TL_Y0 + row * TL_DY + Math.sin(q * PI * 2) * TL_H * .25]; }
  function tabletScene(ctx, st, o) {
    const t = st.t, u = E.sine(st.p);
    baseT(ctx); camAt(ctx, lerp(900, 930, u), lerp(462, 476, u), lerp(1.0, 1.05, u));
    lightGround(ctx, { x: 700, y: 360, r: 1300 });
    // arka: oda duvarı, meander, zemin çizgisi ve kapı (uzakta, sol üst); kapı bulanık değil, küçük
    meander(ctx, -400, 2400, 40, 34, 'rgba(122,58,34,.55)');
    ctx.save(); ctx.translate(120, 120); ctx.scale(.62, .62); ctx.translate(-990, -170);
    door(ctx, o.doorOpen || 0, t, Infinity, { t0: st.at, t1: st.end });
    ctx.restore();
    ctx.fillStyle = 'rgba(160,110,70,.2)'; ctx.fillRect(-400, 470, 2800, 900);
    ctx.strokeStyle = 'rgba(122,58,34,.5)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-400, 470); ctx.lineTo(2400, 470); ctx.stroke();
    // kâtip: büyük ölçekte, sağda oturur, sola bakar; uyluklar tabletin altında (kucak himationla örtülü), tablet kucakta, yakın eli kalemle yazar
    const s = 20, kx = 1500, ky = 930, Wm = ctx.getTransform();
    const ku = clamp(o.katUp || 0), lift = clamp(o.lift || 0);
    // tablet dünyadaki yeri (kucak üstü): kalem ucu dünya koordinatına çevrilir
    const tM = new DOMMatrix().translate(...TB.c).rotate(TB.ang * 180 / PI);
    const tw = (q => { const r = tM.transformPoint(new DOMPoint(q[0], q[1])); return [r.x, r.y]; })(o.tip);
    const hand = [tw[0] + 96, tw[1] + 70 - 46 * lift];
    const tablet = (G) => { const g = G.g; g.save(); g.setTransform(Wm.multiply(tM));
      G.part(c => c.roundRect(-TB.w / 2, -TB.h / 2, TB.w, TB.h, 10), { fill: '#8A5A34', cutW: 3 / s / G.LWK });
      G.part(c => c.rect(-TB.w / 2 + 22, -TB.h / 2 + 22, TB.w - 44, TB.h - 44), { fill: '#4A2E1C', cut: false });
      if (G.pass === 'fig') {
        g.strokeStyle = 'rgba(30,18,10,.6)'; g.lineWidth = 2; g.strokeRect(-TB.w / 2 + 22, -TB.h / 2 + 22, TB.w - 44, TB.h - 44);
        g.save(); g.beginPath(); g.rect(-TB.w / 2 + 24, -TB.h / 2 + 24, TB.w - 48, TB.h - 48); g.clip();
        o.lines.forEach((L, i) => { if (L.p > 0) dipinto(g, L.s, TL_X0, TL_Y0 + i * TL_DY, TL_H, { col: 'rgba(226,186,138,.92)', align: 'left', p: L.p, w: .09, seed: 11 + i }); });
        g.restore();
      }
      g.restore(); };
    const fK = { x: kx, y: ky, s, dir: -1, sty: STY_ARI, lk: LK_KAT, seed: 12, idle: .35, margin: 60,
      p: { torso: .3 - .12 * ku, neck: .25 - .2 * ku, head: .32 - .4 * ku, hipN: 1.5, knN: 1.6, hipF: 1.42, knF: 1.55, ankN: 0, ankF: 0, handN: 'fist', handF: 'flat', mouthFlat: true },
      ik: { hN: hand, hF: [TB.c[0] + TB.w / 2 - 20, TB.c[1] + 40] },
      preArm: (G, J) => { G.drapeCol = LK_KAT.himCol; lapDrapeY(G, J);
        // kucağın önü (dünya koordinatı): himation dizlere dek iner; uyluk çıplak görünmesin
        const g = G.g; g.save(); g.setTransform(Wm);
        G.part(c => spline(c, [[900, 1120], [940, 900], [1120, 850], [1380, 820], [1600, 860], [1720, 1000], [1700, 1140]], true, .7), { fill: LK_KAT.himCol, cutW: 3 / s / G.LWK });
        for (let k = 0; k < 4; k++) G.cut(c => { c.moveTo(1000 + k * 170, 880 - k * 8); c.quadraticCurveTo(1030 + k * 170, 990, 990 + k * 175, 1110); }, .25);
        g.restore(); tablet(G);
        // kalem (stilus) yakın kolun arkasında: yumruk kalemin sapını örter, uç tablete değer
        g.save(); g.setTransform(Wm); if (G.pass === 'fig') { g.strokeStyle = '#2A1A10'; g.lineWidth = 6; g.lineCap = 'round'; g.beginPath(); g.moveTo(hand[0] + 30, hand[1] + 26); g.lineTo(tw[0], tw[1] - 30 * lift); g.stroke(); } g.restore(); } };
    figure(ctx, fK);
  }
  // P039 · ayrıntı · E04 · Kâtibin tableti, satırlar
  //   E04@davrandı: kâtip başını kaldırır. Ara eylemler: 'ev'de yeni satıra geçer; 'Gerekçesi'nde kalem durur, 'bana'da Herpyllis satırını yazar.
  plan('P039', (ctx, st) => {
    const t = st.t, tD = PE('P039', 0), tEv = Wd('E04', 'ev'), tG = Wd('E04', 'gerekçesi'), tB = Wd('E04', 'bana');
    const L0 = 'ΕΣΤΑΙΜΕΝΕΥΕΑΝΔΕΤΙ', L1 = DL_V13.slice(0, 18), L2 = DL_V13.slice(18); // DL V.11 başı (zaten yazılı) + DL V.13
    const p1 = ramp(t, st.at - 2, tEv, E.lin), p2a = ramp(t, tEv + .2, tG, E.lin) * .5, p2b = ramp(t, tB, tD + .2, E.lin) * .5;
    const lines = [{ s: L0, p: 1 }, { s: L1, p: p1 }, { s: L2, p: p2a + p2b }];
    const writing = (t > tEv + .2 && t < tG) || (t > tB && t < tD + .2) || t < tEv;
    const cur = t < tEv + .2 ? lineTip(L1, p1, 1) : lineTip(L2, p2a + p2b, 2);
    tabletScene(ctx, st, { lines, tip: cur, lift: writing ? 0 : ramp(t, tG, tG + .4, io) * (1 - ramp(t, tB - .3, tB, io)) + ramp(t, tD, tD + .4, io), katUp: ramp(t, tD, tD + .5, io), doorOpen: 0 });
  });
  // P042 · ayrıntı · E07 · Kâtibin tabletinde başka satırlar; kapı yine kapanır
  //   E07@değil: kapı kapanır. Ara eylemler (7,3 sn'lik boşluk): 'mirasçılarına'da yeni satır; 'köle'de kalem durur, 'istiyor'da satır biter.
  plan('P042', (ctx, st) => {
    const t = st.t, tD = PE('P042', 0), tM = Wd('E07', 'mirasçılarına'), tK = Wd('E07', 'köle', 1), tI = Wd('E07', 'istiyor');
    // yeni tablet sayfası: Simon maddesi (DL V.15, kesintisiz): ilk satır yazılı, ikincisi 'mirasçılarına'dan 'köle'ye, üçüncüsü 'köle'den sonra
    const S0 = DL_V15_SIMON.slice(0, 12), S1 = DL_V15_SIMON.slice(12, 29), S2 = DL_V15_SIMON.slice(29);
    const p1 = ramp(t, tM, tK, E.lin), p2 = ramp(t, tK + .5, tI + .3, E.lin);
    const lines = [{ s: S0, p: 1 }, { s: S1, p: p1 }, { s: S2, p: p2 }];
    const wr = (t > tM && t < tK) || (t > tK + .5 && t < tI + .3);
    tabletScene(ctx, st, { lines, tip: t < tK + .5 ? lineTip(S1, p1, 1) : lineTip(S2, p2, 2), lift: wr ? 0 : (t < tM ? 1 - ramp(t, tM - .5, tM, io) : ramp(t, tK, tK + .3, io) * (1 - ramp(t, tK + .3, tK + .5, io)) + ramp(t, tI + .3, tI + .7, io)),
      doorOpen: .35 * (1 - ramp(t, tD - .15, tD + .45, io)) }); // P041 sonunda kanat yarı kapanmıştı (Tur 4); 'değil'de tam kapanır
  });

  // ---------- P040 · ters açı · E05 · Kapı aralığında bekleyen gençler (azat edilecekler), yüzleri ayrık ----------
  //   E05@hemen: biri (Ambrakis, DL V.14) eşikten içeri bir adım atar. E05@evlendiğinde: ötekiler bekler (biri yere bakar, biri ona döner).
  //   Ara eylem: 'üç'te geride duranlardan biri başını kaldırıp odaya bakar. Ters açı: yataktan kapıya bakış; önde örtünün kenarı.
  //   Kurallar: ten serinin tonu (kil); zincir/halka/bilek bandı yok (noHemBand, noBelt); sıra değil (derinlik, aralık, bakış, giysi tonu farklı).
  const STY_KAD = { ...STY_ARI, white: SK.clay, red: '#2A1C14' }; // kadın teni de kil (kırmızı figürde beyaz ten uylaşımı kölelik karesinde kullanılmaz); saç bandı kırmızı değil
  const LK_AMB = { fem: true, rf: true, smooth: true, noBand: true, noInner: true, garment: 'robe', robeCol: '#B26A40', himation: true, himCol: '#7A3A1E', noHemBand: true, noBelt: true };
  const LK_G1 = { ...LK_AZT, khiton: { col: '#5E2C18', edge: 1.1 }, hairPts: HAIR_MOD };
  const LK_G2 = { rf: true, smooth: true, noBand: true, noInner: true, hairPts: HAIR_RF_N, noCurls: true, garment: 'robe', robeCol: '#9A5230', himation: true, himCol: '#3E2016', noHemBand: true, noBelt: true, jaw: true };
  const LK_G3 = { ...LK_AZT, khiton: { col: '#8A4424', edge: 1.1 } };
  function kapiArka(ctx, t, dx0, dx1) { // kapının ötesi: avlu (gündüz kremi), avlu duvarı, toprak zemin
    ctx.fillStyle = '#ECDCBC'; ctx.fillRect(dx0, 120, dx1 - dx0, 800);
    ctx.fillStyle = '#D8BA90'; ctx.fillRect(dx0, 300, dx1 - dx0, 330); ctx.strokeStyle = 'rgba(74,48,32,.35)'; ctx.lineWidth = 1.6;
    for (let k = 1; k < 5; k++) { ctx.beginPath(); ctx.moveTo(dx0, 300 + k * 66); ctx.lineTo(dx1, 300 + k * 66); ctx.stroke(); }
    ctx.fillStyle = '#D9B98E'; ctx.fillRect(dx0, 630, dx1 - dx0, 300);
    ctx.strokeStyle = 'rgba(122,58,34,.35)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(dx0, 630); ctx.lineTo(dx1, 630); ctx.stroke();
  }
  plan('P040', (ctx, st) => {
    const t = st.t, u = E.sine(st.p), tH = PE('P040', 0), tEv = PE('P040', 1), tU = Wd('E05', 'üç');
    baseT(ctx); camAt(ctx, lerp(960, 950, u), lerp(520, 510, u), lerp(1.0, 1.05, u));
    lightGround(ctx, { x: 960, y: 420, r: 1300 });
    meander(ctx, -400, 2400, 40, 36, 'rgba(122,58,34,.6)');
    const D0 = 470, D1 = 1450, DT = 150, DB = 880;
    // kasa ve açıklık
    ctx.fillStyle = SK.clayD; ctx.strokeStyle = SK.ink; ctx.lineWidth = 3; ctx.fillRect(D0 - 40, DT - 44, D1 - D0 + 80, DB - DT + 44); ctx.strokeRect(D0 - 40, DT - 44, D1 - D0 + 80, DB - DT + 44);
    ctx.save(); ctx.beginPath(); ctx.rect(D0, DT, D1 - D0, DB - DT); ctx.clip();
    kapiArka(ctx, t, D0, D1);
    // Başkan düzeltmesi (3 Aralık, durdurucu): dört kişi yan yana ayakta "köle pazarı / satışa dizilmiş insanlar" okunuyordu.
    // Şimdi üç kişi, üç ayrı iş: biri eşikte alçak taburede oturmuş sepet örer; biri yarı dönük (gövdesi dışarı, başı içeri); Ambrakis 'hemen'de öne adım atar.
    // Kimse cepheden dimdik ayakta değil; aynı yöne bakan sıra yok. Ten kil, zincir/halka/bilek bandı yok.
    const sw = ramp(t, tH - .1, tH + .9, io); // Ambrakis'in adımı
    // Tur 4: adım belirgin: 'hemen'de ağırlık öne (gövde eğilir), iki tam adım (ayaklar kalkar), eşikte durur
    const yA = yurur({ t0: tH - .1, t1: st.end + 1, x0: 1100, dir: -1, s: 5.3, tip: 'yuru', go: t2 => ramp(t2, tH - .15, tH + .05, io) * (1 - ramp(t2, tH + 1.0, tH + 1.25, io)) });
    const lean = Math.sin(clamp((t - tH + .15) / 1.4) * PI);
    const look3 = ramp(t, tU, tU + .5, io);
    const tEvB = ramp(t, tEv, tEv + .6, io);
    // 1) yarı dönük (geride, avluda): gövde dışarı (sağa), başı odaya döner; 'evlendiğinde' omzunun üstünden yeniden içeri bakar
    figure(ctx, { x: 1310, y: 772 - 45 * 4.4 + 2, s: 4.4, dir: 1, sty: STY_ARI, lk: LK_G2, seed: 71, idle: .5,
      p: { torso: .04, handN: 'flat', handF: 'flat', mouthFlat: true, shN: .25, elN: .9, shF: -.1, elF: .3, head: .1 - .12 * tEvB, neck: .04, headBack: true, headBackA: .1 + .08 * tEvB },
      ik: { fN: [1310 + 4 * 4.4, 772, 0], fF: [1310 - 5 * 4.4, 772, 0] } });
    // 2) Ambrakis: avludan eşiğe bir adım ('hemen'), sola, odaya bakar
    figure(ctx, walkerFig(yA(t), 850, 5.3, -1, { sty: STY_KAD, lk: LK_AMB, seed: 74, idle: .4, p: { torso: .07 + .14 * lean, head: .16 - .08 * sw, neck: .06, shN: .02, elN: .35, shF: -.04, elF: .3, handN: 'fist', handF: 'flat', mouthFlat: true } })); // öne hafif eğik, kollar aşağıda (dimdik değil; avuç uzanmaz)
    // 3) eşikte alçak taburede oturan genç: kucağında sepet örer (eller sepetin üstünde gider gelir); 'üç'te başını kaldırıp odaya bakar
    const sw3 = 4.9, px3 = 720, fl3 = 876, py3 = fl3 - 15 * sw3, weave = Math.sin((t - st.at) * 3.1);
    ctx.fillStyle = '#B07848'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.2; ctx.fillRect(px3 - 40, py3 + 4 * sw3, 90, 12); ctx.strokeRect(px3 - 40, py3 + 4 * sw3, 90, 12);
    ctx.fillRect(px3 - 34, py3 + 4 * sw3 + 12, 12, fl3 - py3 - 4 * sw3 - 12); ctx.fillRect(px3 + 30, py3 + 4 * sw3 + 12, 12, fl3 - py3 - 4 * sw3 - 12);
    const bc = [px3 - 70, py3 - 6]; // sepet (kucakta, öne)
    const fW = { x: px3, y: py3, s: sw3, dir: -1, sty: STY_ARI, lk: LK_G3, seed: 72, idle: .4,
      p: { torso: .32 - .12 * look3, neck: .3 - .25 * look3, head: .3 - .32 * look3, hipN: 1.7, knN: 2.3, hipF: 1.6, knF: 2.2, ankN: 0, ankF: 0, handN: 'flat', handF: 'flat', mouthFlat: true },
      ik: { fN: [px3 - 15 * sw3, fl3 - 2, 0], fF: [px3 - 12 * sw3, fl3 - 2, 0], hN: [bc[0] + 18 + 10 * weave, bc[1] - 26], hF: [bc[0] - 22 - 6 * weave, bc[1] - 22] },
      preArm: (G, J) => { G.drapeCol = '#7A3A22'; lapDrapeY(G, J);
        const g = G.g; g.save(); g.setTransform(ctx.getTransform());
        G.part(c => { c.moveTo(bc[0] - 52, bc[1] - 30); c.lineTo(bc[0] + 52, bc[1] - 30); c.quadraticCurveTo(bc[0] + 46, bc[1] + 26, bc[0], bc[1] + 28); c.quadraticCurveTo(bc[0] - 46, bc[1] + 26, bc[0] - 52, bc[1] - 30); }, { fill: '#C8A060', cutW: 2 / sw3 / G.LWK });
        if (G.pass === 'fig') { g.strokeStyle = 'rgba(90,60,30,.7)'; g.lineWidth = 2; for (let k = -4; k <= 4; k++) { g.beginPath(); g.moveTo(bc[0] + k * 12, bc[1] - 28); g.lineTo(bc[0] + k * 10 + 10, bc[1] + 22); g.moveTo(bc[0] + k * 12, bc[1] - 28); g.lineTo(bc[0] + k * 10 - 10, bc[1] + 22); g.stroke(); } } // çapraz örgü (halka tarama yok)
        g.restore(); } };
    figure(ctx, fW);
    ctx.restore();
    // kanatlar (içeri açılmış, iki yanda dar)
    ctx.fillStyle = '#6E331B'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.6;
    ctx.beginPath(); ctx.moveTo(D0, DT); ctx.lineTo(D0 + 70, DT + 30); ctx.lineTo(D0 + 70, DB - 10); ctx.lineTo(D0, DB); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(D1, DT); ctx.lineTo(D1 - 70, DT + 30); ctx.lineTo(D1 - 70, DB - 10); ctx.lineTo(D1, DB); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.fillStyle = SK.clay; ctx.fillRect(D0 - 50, DB, D1 - D0 + 100, 16); ctx.strokeRect(D0 - 50, DB, D1 - D0 + 100, 16); // eşik
    ctx.fillStyle = 'rgba(160,110,70,.22)'; ctx.fillRect(-400, DB + 16, 2800, 400);
    // ön plan (ters açı): yatağın ayak ucu ve turuncu örtünün kenarı, solda alt köşe
    ctx.fillStyle = '#B0643A'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 3;
    ctx.beginPath(); spline(ctx, [[-200, 900], [120, 930], [330, 990], [420, 1120], [-200, 1200]], true, .6); ctx.fill(); ctx.stroke();
    ctx.strokeStyle = 'rgba(14,9,7,.35)'; ctx.lineWidth = 2.4; for (let k = 0; k < 3; k++) { ctx.beginPath(); ctx.moveTo(60 + k * 100, 930 + k * 20); ctx.quadraticCurveTo(80 + k * 100, 1020, 50 + k * 110, 1120); ctx.stroke(); }
  });

  // ---------- Khalkis evi dışarıdan (P036 gündüz, P050 akşam). Euripos kıyısı: solda deniz ve karşı kıyının tepeleri, sağda tek katlı ev ----------
  // Pencere tek dikdörtgen (kepenk kanadı yanda; haç okunan kayıt yok). Kapı dikdörtgen. Akşam da açık zemin: gök şeftali, güneş diski yok.
  const EV = { x0: 980, x1: 1640, y0: 470, y1: 840, door: [1130, 1250, 600, 840], win: [1420, 1530, 560, 660] };
  function ev(ctx, t, o) {
    const ak = o.aksam || 0, D = EV;
    const sg = ctx.createLinearGradient(0, -300, 0, 640); sg.addColorStop(0, mixCol('#F5EBD5', '#F1D9BC', ak)); sg.addColorStop(1, mixCol('#E9D2AA', '#E7B88C', ak));
    ctx.fillStyle = sg; ctx.fillRect(-1200, -600, 4400, 1300);
    // karşı kıyı (Euboia'dan Boiotia): alçak tepeler
    const ridge = [[-800, 640], [-300, 600], [200, 612], [600, 584], [1000, 616], [1500, 596], [2200, 620], [3000, 610]];
    ctx.fillStyle = mixCol('#CDB291', '#C9A07E', ak); ctx.beginPath(); spline(ctx, ridge, false, .8); ctx.lineTo(3000, 700); ctx.lineTo(-800, 700); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = 'rgba(90,62,42,.3)'; ctx.lineWidth = 2; ctx.beginPath(); spline(ctx, ridge, false, .8); ctx.stroke();
    // deniz (Euripos): yatay kısa çizgiler yavaş kayar
    ctx.fillStyle = mixCol('#A9B9B2', '#A6A9A0', ak); ctx.fillRect(-1200, 640, 4400, 1400);
    const r = rng(5); ctx.strokeStyle = 'rgba(243,234,215,.55)'; ctx.lineCap = 'round';
    for (let i = 0; i < 46; i++) { const y = 660 + Math.pow(r(), 1.3) * 260, x = -900 + r() * 2600 + Math.sin(t * .5 + i) * 14, L = 40 + r() * 120; ctx.lineWidth = 2 + (y - 640) / 120; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + L, y); ctx.stroke(); }
    // kıyı ve ön zemin (evin önü toprak)
    ctx.fillStyle = '#D6B286'; ctx.beginPath(); ctx.moveTo(700, 1300); ctx.lineTo(760, 860); ctx.quadraticCurveTo(820, 780, 940, 800); ctx.lineTo(3000, 790); ctx.lineTo(3000, 1300); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = 'rgba(122,58,34,.45)'; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.moveTo(760, 860); ctx.quadraticCurveTo(820, 780, 940, 800); ctx.lineTo(3000, 790); ctx.stroke();
    // ev: sıvalı duvar (açık taş kremi), kiremit dam, kapı, pencere
    ctx.fillStyle = ST.stone; ctx.strokeStyle = ST.line; ctx.lineWidth = 2.6; ctx.fillRect(D.x0, D.y0, D.x1 - D.x0, D.y1 - D.y0); ctx.strokeRect(D.x0, D.y0, D.x1 - D.x0, D.y1 - D.y0);
    ctx.fillStyle = 'rgba(160,120,80,.14)'; ctx.fillRect(D.x0, D.y0, 120, D.y1 - D.y0);
    // taş temel (blok çizgili) ve kerpiç sıraları (seyreltik sepya): kutu ev okunmasın
    ctx.fillStyle = ST.stoneD; ctx.fillRect(D.x0, D.y1 - 46, D.x1 - D.x0, 46); ctx.strokeRect(D.x0, D.y1 - 46, D.x1 - D.x0, 46);
    ctx.strokeStyle = 'rgba(90,62,42,.4)'; ctx.lineWidth = 1.4; for (let x = D.x0 + 50, k = 0; x < D.x1; x += 70, k++) { ctx.beginPath(); ctx.moveTo(x + (k % 2) * 20, D.y1 - 46); ctx.lineTo(x + (k % 2) * 20, D.y1); ctx.stroke(); }
    ctx.strokeStyle = 'rgba(90,62,42,.13)'; for (let y = D.y0 + 40; y < D.y1 - 50; y += 38) { ctx.beginPath(); ctx.moveTo(D.x0, y); ctx.lineTo(D.x1, y); ctx.stroke(); }
    ctx.strokeStyle = ST.line; ctx.lineWidth = 2.6;
    ctx.fillStyle = ST.roof; ctx.beginPath(); ctx.moveTo(D.x0 - 50, D.y0 + 6); ctx.lineTo(D.x0 + 40, D.y0 - 90); ctx.lineTo(D.x1 - 40, D.y0 - 90); ctx.lineTo(D.x1 + 50, D.y0 + 6); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.strokeStyle = 'rgba(90,62,42,.35)'; ctx.lineWidth = 1.6; for (let x = D.x0 - 20; x < D.x1 + 20; x += 34) { ctx.beginPath(); ctx.moveTo(x, D.y0 + 2); ctx.lineTo(x + 26, D.y0 - 86); ctx.stroke(); }
    // kapı: içerisi (açıksa) sıcak krem oda, yatağın turuncu örtüsü ve kâtibin küçük silueti değil, yalnız örtü ve duvar meanderi
    const [dx0, dx1, dy0, dy1] = D.door, op = o.doorOpen || 0;
    ctx.fillStyle = SK.clayD; ctx.fillRect(dx0 - 14, dy0 - 16, dx1 - dx0 + 28, dy1 - dy0 + 16); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.2; ctx.strokeRect(dx0 - 14, dy0 - 16, dx1 - dx0 + 28, dy1 - dy0 + 16);
    ctx.save(); ctx.beginPath(); ctx.rect(dx0, dy0, dx1 - dx0, dy1 - dy0); ctx.clip();
    ctx.fillStyle = '#E8D3AE'; ctx.fillRect(dx0, dy0, dx1 - dx0, dy1 - dy0);
    meander(ctx, dx0 - 40, dx1 + 40, dy0 + 14, 12, 'rgba(122,58,34,.55)');
    ctx.fillStyle = '#B0643A'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 1.6; ctx.beginPath(); ctx.roundRect(dx0 + 10, dy1 - 80, 140, 44, 10); ctx.fill(); ctx.stroke();
    ctx.fillStyle = 'rgba(160,110,70,.25)'; ctx.fillRect(dx0, dy1 - 36, dx1 - dx0, 36);
    ctx.restore();
    const pw = (dx1 - dx0) * (1 - .82 * op);
    ctx.fillStyle = '#6E331B'; ctx.fillRect(dx0, dy0, pw, dy1 - dy0); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.strokeRect(dx0, dy0, pw, dy1 - dy0);
    ctx.strokeStyle = 'rgba(14,9,7,.4)'; ctx.lineWidth = 1.4; for (let k = 1; k < 3; k++) { ctx.beginPath(); ctx.moveTo(dx0 + pw * k / 3, dy0 + 6); ctx.lineTo(dx0 + pw * k / 3, dy1 - 6); ctx.stroke(); }
    // pencere: kandil ışığı (akşam) ya da gündüz gölgesi; tek kanatlı kepenk solda açık
    const [wx0, wx1, wy0, wy1] = D.win, L = clamp(o.lamp || 0);
    ctx.fillStyle = mixCol('#8A5A3A', '#F0C27E', L); ctx.fillRect(wx0, wy0, wx1 - wx0, wy1 - wy0);
    if (L > 0) { const g = ctx.createRadialGradient((wx0 + wx1) / 2, (wy0 + wy1) / 2, 0, (wx0 + wx1) / 2, (wy0 + wy1) / 2, 150); g.addColorStop(0, `rgba(255,214,150,${(.35 * L).toFixed(3)})`); g.addColorStop(1, 'rgba(255,214,150,0)'); ctx.fillStyle = g; ctx.fillRect(wx0 - 160, wy0 - 160, wx1 - wx0 + 320, wy1 - wy0 + 320); }
    ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.4; ctx.strokeRect(wx0, wy0, wx1 - wx0, wy1 - wy0);
    ctx.fillStyle = '#6E331B'; ctx.beginPath(); ctx.moveTo(wx0, wy0); ctx.lineTo(wx0 - 26, wy0 + 6); ctx.lineTo(wx0 - 26, wy1 - 6); ctx.lineTo(wx0, wy1); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.fillStyle = ST.stoneD; ctx.fillRect(wx0 - 52, wy1, wx1 - wx0 + 60, 12); ctx.strokeRect(wx0 - 52, wy1, wx1 - wx0 + 60, 12);
    // avlu duvarı (alçak) ve zeytin (vazo ağacı değil: tek gövde, yuvarlak taç)
    ctx.fillStyle = ST.stoneD; ctx.fillRect(D.x1, 740, 520, 100); ctx.strokeStyle = ST.line; ctx.lineWidth = 2.2; ctx.strokeRect(D.x1, 740, 520, 100);
    planeTree(ctx, 1830, 760, 260, 9, { lw: 1.8, crown: '#B99468', trunk: '#8A5A38' });
  }
  // P036 · geniş · E01 · Khalkis: deniz kıyısında ev; içeri girilir. E01@yazdırıyor: kamera kapıdan odaya girer (yaklaşma hızlanır).
  plan('P036', (ctx, st) => {
    const t = st.t, tY = PE('P036', 0), u = E.sine(st.p);
    const k = ramp(t, tY - .3, st.end, E.in3); // 'yazdırıyor'da kapıya dalış
    baseT(ctx); camAt(ctx, lerp(lerp(960, 1000, u), 1190, k), lerp(lerp(560, 570, u), 720, k), lerp(lerp(1.0, 1.06, u), 5.2, k));
    ev(ctx, t, { aksam: 0, doorOpen: 1, lamp: 0 });
  });
  // P050 · geniş · G01 · Khalkis evi dışarıdan, akşam (açık); kapı kapalı. G01@öldü: pencerede ışık söner. Ölüm gösterilmez.
  //   Ara eylem: 'Altmış'ta kamera geri çekilmeye başlar (ev küçülür, deniz genişler).
  plan('P050', (ctx, st) => {
    const t = st.t, tO = PE('P050', 0), tA = Wd('G01', 'altmış'), u = E.sine(st.p);
    const back = ramp(t, tA, st.end + .5, E.sine);
    baseT(ctx); camAt(ctx, lerp(1150, 980, back), lerp(600, 560, back), lerp(1.12, .98, back) + .02 * u);
    ev(ctx, t, { aksam: 1, doorOpen: 0, lamp: 1 - ramp(t, tO + .1, tO + 1.1, E.io2) });
  }, { post: { vig: 1.15 } });

  // ---------- P052 · yakın · G03 · Aristoteles'in eli vasiyet rulosunu kâtibe uzatır (el ten tonunda) ----------
  //   G03@Gitti: el bırakır ve kadrajdan çekilir. G03@yaptı: rulo kâtibin elinde kalır. Ara eylem: 'sayfa'da kâtip ruloyu kendine çeker, mühür öne döner.
  //   Eller kırmızı figür kili + koyu kontur (siyah uzuv yok); eller birbirine değmez (arada rulo).
  function el(ctx, x, y, ang, k, o) { // yandan el: bilek solda; avuç ve dört parmak sağa; o.open 0..1 (bırakma), o.sleeve (renk), o.old (yaşlı: damar çizgisi)
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(k * (o.mirror ? -1 : 1), k); ctx.lineJoin = 'round'; ctx.lineCap = 'round';
    const INK = SK.ink, CL = SK.clay, fs = (f, lw = 3) => { ctx.fillStyle = f; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = lw / k; ctx.stroke(); };
    ctx.beginPath(); spline(ctx, [[-900, -60], [-300, -48], [-120, -40], [-30, -46], [-26, 60], [-120, 70], [-300, 66], [-900, 70]], true, .5); fs(CL);
    if (o.old) { ctx.strokeStyle = 'rgba(14,9,7,.35)'; ctx.lineWidth = 1.6 / k; ctx.beginPath(); ctx.moveTo(-240, 8); ctx.quadraticCurveTo(-150, -6, -70, 10); ctx.stroke(); }
    // giysi: yen ya da himation kenarı (kol bileğe dek değil, dirsek öncesinde biter)
    ctx.beginPath(); spline(ctx, [[-1000, -120], [-520, -96], [-380, -70], [-400, 90], [-560, 104], [-1000, 120]], true, .5); fs(o.sleeve);
    ctx.strokeStyle = 'rgba(201,112,63,.4)'; ctx.lineWidth = 2.4 / k; for (const yy of [-50, 10, 60]) { ctx.beginPath(); ctx.moveTo(-900, yy); ctx.quadraticCurveTo(-640, yy + 14, -420, yy * .7); ctx.stroke(); }
    // dört parmak (rulonun önünde kıvrık; açılınca düzleşir)
    const op = clamp(o.open || 0);
    for (let i = 0; i < 4; i++) { const yy = -30 + i * 22, L = 50 - Math.abs(i - 1.2) * 4 + op * 26;
      ctx.beginPath(); ctx.moveTo(-36, yy - 10); ctx.quadraticCurveTo(-36 + L * .6, yy - 12 - op * 4, -36 + L, yy - 6 - op * 6); ctx.quadraticCurveTo(-36 + L + 7, yy + 2 - op * 6, -36 + L - 1, yy + 10 - op * 4); ctx.quadraticCurveTo(-36 + L * .5, yy + 12, -36, yy + 11); ctx.closePath(); fs(CL, 2.6); }
    // başparmak (üstte, rulonun arkasına)
    // başparmak: üst parmağın üstünde yatay, ileri uzanır (yukarı kalkmaz: 'beğeni' okunmasın)
    ctx.beginPath(); ctx.moveTo(-70, -40); ctx.quadraticCurveTo(-30, -54, 4 + op * 10, -48); ctx.quadraticCurveTo(14 + op * 10, -42, 2 + op * 10, -38); ctx.quadraticCurveTo(-30, -34, -50, -28); ctx.closePath(); fs(CL, 2.6);
    ctx.restore();
  }
  function rulo(ctx, x, y, ang, w, sealA) { // kapalı vasiyet rulosu: yatay silindir, ip bağı ve kırmızı kabartma mühür
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang);
    const h = 92; ctx.fillStyle = SK.papyrus; ctx.strokeStyle = SK.sepia; ctx.lineWidth = 3;
    ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, 30); ctx.fill(); ctx.stroke();
    const g = ctx.createLinearGradient(0, -h / 2, 0, h / 2); g.addColorStop(0, 'rgba(255,250,236,.5)'); g.addColorStop(.5, 'rgba(255,250,236,0)'); g.addColorStop(1, 'rgba(120,80,40,.25)');
    ctx.fillStyle = g; ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, 30); ctx.fill();
    ctx.strokeStyle = 'rgba(74,48,32,.45)'; ctx.lineWidth = 1.6; for (const dx of [-w / 2 + 30, w / 2 - 30]) { ctx.beginPath(); ctx.ellipse(dx, 0, 8, h / 2 - 2, 0, 0, TAU); ctx.stroke(); }
    ctx.strokeStyle = '#7A5A3A'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(30, -h / 2); ctx.lineTo(36, h / 2); ctx.stroke(); // ip
    ctx.restore();
    const sp = [x + Math.cos(ang) * 33 - Math.sin(ang) * 4, y + Math.sin(ang) * 33 + Math.cos(ang) * 4];
    seal(ctx, sp[0], sp[1], 26 * (.8 + .2 * (sealA ?? 1)));
  }
  S3.el = el; S3.rulo = rulo;
  plan('P052', (ctx, st) => {
    const t = st.t, u = E.sine(st.p), tG = PE('P052', 0), tY = PE('P052', 1), tS = Wd('G03', 'sayfa');
    baseT(ctx); camAt(ctx, lerp(960, 990, u), lerp(560, 556, u), lerp(1.18, 1.24, u));
    lightGround(ctx, { x: 960, y: 500, r: 1200 });
    meander(ctx, -400, 2400, 140, 38, 'rgba(122,58,34,.55)');
    // alt: yatağın turuncu örtüsü (dikey kıvrım), yatay kenarı
    ctx.fillStyle = '#B0643A'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 3; ctx.beginPath(); spline(ctx, [[-300, 860], [300, 830], [900, 850], [1500, 830], [2300, 850], [2300, 1300], [-300, 1300]], true, .6); ctx.fill(); ctx.stroke();
    ctx.strokeStyle = 'rgba(14,9,7,.35)'; ctx.lineWidth = 2.4; for (let k = 0; k < 9; k++) { const x = -60 + k * 240; ctx.beginPath(); ctx.moveTo(x, 850); ctx.quadraticCurveTo(x + 20, 960, x - 6, 1100); ctx.stroke(); }
    // rulo: uzatılır (sol → orta), kâtibin eline geçer, 'sayfa'da kâtibe doğru çekilir, 'yaptı'da kâtibin iki elinde durur
    const give = ramp(t, st.at, tG - .5, E.io2), pull = ramp(t, tS - .2, tS + .9, E.io2), settle = ramp(t, tY, tY + .8, E.io2);
    // Tur 3 (simge: yatay uzun rulo fallik okunabilir): rulo eğik tutulur, kâtip tarafı yukarıda (uç yukarı); eller rulonun uçlarında eğimi izler
    const RW = 560, rx = lerp(700, 900, give) + 160 * pull, ry = lerp(560, 540, give) + 14 * settle - 30 * pull, ra = -.2 - .08 * pull;
    const ex = Math.cos(ra) * (RW / 2 - 30), ey = Math.sin(ra) * (RW / 2 - 30);
    const kGrip = ramp(t, tG - .9, tG - .3, E.io2);
    // kâtibin eli (sağdan, aynalı; kil, yen kahverengi): rulonun sağ ucunu kavrar
    el(ctx, rx + ex + lerp(260, 0, kGrip), ry + ey + 4, ra, 1.3, { sleeve: '#9A5230', open: 1 - kGrip, mirror: true });
    rulo(ctx, rx, ry, ra, RW, .6 + .4 * pull);
    // Aristoteles'in eli (soldan; yaşlı, himation koyu kahve): rulonun sol ucunu tutar; 'Gitti'de açılır ve sola çekilir
    const rel = ramp(t, tG - .05, tG + .35, E.io2), out = ramp(t, tG + .25, tG + 1.4, E.in2);
    el(ctx, rx - ex - 1000 * out, ry - ey + 4 + 30 * out, ra + .06 * out, 1.3, { sleeve: '#5E2C18', open: rel, old: true });
  });
})();
