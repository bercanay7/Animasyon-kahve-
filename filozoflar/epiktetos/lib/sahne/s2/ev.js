// EV seti, SAHİP-2: P048, P051. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Epiktetos'un evi (vazo, açık zemin; gece yalnız pencerede gri-mavi gök): ev tanrılarının nişi DİKDÖRTGEN ve figürsüz,
// demir kandil, yüksek pencere (dikmesiz). Kandil ışığı başın arkasında değil; bebek sahnesinde (F10) Epiktetos sakallı, profil, hale ve yuvarlak motif yok.
'use strict';
(() => {
  const W_ = (id, w, n = 0) => Wd(id, w, n);
  const NI = { x: 900, w: 170, top: 400, shelf: 560 }, WIN0 = { x: 1180, y: 300, w: 160, h: 130 }, WIN1 = { x: 1160, y: 392, w: 190, h: 150 };
  // oda: duvar, figürsüz niş (dikdörtgen, rafı var), pencere (gece göğü), döşeme
  const room = (ctx, t, o = {}) => {
    const S2E = window.S2E, FL = S2E.FL, WIN = o.win || WIN0;
    epkGlaze(ctx, { x: o.lx ?? 700, y: 520, r: 1300 });
    wallBand(ctx, 120);
    // pencere: gece göğü (açık gri-mavi), dikmesiz
    ctx.fillStyle = '#A9B3B2'; ctx.fillRect(WIN.x, WIN.y, WIN.w, WIN.h);
    if (o.shadow) o.shadow(ctx);
    ctx.strokeStyle = SK.clayD; ctx.lineWidth = 6; ctx.strokeRect(WIN.x, WIN.y, WIN.w, WIN.h);
    ctx.fillStyle = SK.clayD; ctx.fillRect(WIN.x - 16, WIN.y + WIN.h, WIN.w + 32, 12); // pervaz
    // niş: dikdörtgen girinti, içi bir ton koyu kil; boş (figür yok)
    ctx.fillStyle = 'rgba(162,78,43,.35)'; ctx.fillRect(NI.x, NI.top, NI.w, NI.shelf - NI.top);
    ctx.strokeStyle = SK.dil; ctx.lineWidth = 4; ctx.strokeRect(NI.x, NI.top, NI.w, NI.shelf - NI.top);
    ctx.fillStyle = SK.clayD; ctx.fillRect(NI.x - 20, NI.shelf, NI.w + 40, 16); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.strokeRect(NI.x - 20, NI.shelf, NI.w + 40, 16);
    epkFloor(ctx, FL);
  };
  // demir kandil (koyu metal, kısa burun, halka tutamak); a görünürlük
  const ironLamp = (ctx, x, y, s, t, lit = 1) => {
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    if (lit > 0) { ctx.save(); ctx.globalAlpha = lit; glow(ctx, 34, -26, 110, 'rgba(255,170,80,.22)'); ctx.restore(); }
    ctx.fillStyle = '#3A302A'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 1.4;
    ctx.beginPath(); ctx.ellipse(0, 0, 24, 9, 0, 0, TAU); ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(16, -5); ctx.quadraticCurveTo(34, -6, 38, -2); ctx.quadraticCurveTo(34, 3, 16, 4); ctx.fill();
    ctx.lineWidth = 3; ctx.strokeStyle = '#3A302A'; ctx.beginPath(); ctx.moveTo(-20, -4); ctx.quadraticCurveTo(-34, -14, -30, 2); ctx.stroke();
    ctx.fillStyle = '#2A1C16'; ctx.fillRect(-12, 8, 24, 5);
    if (lit > 0) { const fh = 13 + Math.sin(t * 11) * 1.6; ctx.globalAlpha = lit; ctx.fillStyle = '#FFCB7A'; ctx.beginPath(); ctx.moveTo(34, -3); ctx.quadraticCurveTo(38, -3 - fh * .6, 35, -3 - fh); ctx.quadraticCurveTo(29, -3 - fh * .45, 34, -3); ctx.fill(); }
    ctx.restore();
  };

  // ── P048 · orta · F07 · Gece Epiktetos'un evi: nişin rafında demir kandil; pencerede gölge; kandil yok olur ──
  // F07@çalınıyor: pencerede gölge kol uzanır, kandili alır, pencereden çıkar; @kendine: Epiktetos soldan topal adımla gelir; F07@toprak: toprak kandili rafa koyar (alev yanar)
  plan('P048', (ctx, st) => {
    const S2E = window.S2E, t = st.t, tC = W_('F07', 'çalınıyor'), tT = W_('F07', 'toprak'), tKe = W_('F07', 'kendine'), tD = W_('F07', 'demir'), FL = S2E.FL, WIN = WIN1;
    S2E.cam(ctx, st, [960, 560, 1.12], [990, 552, 1.18]);
    const sill = [WIN.x + WIN.w * .45, WIN.y + WIN.h - 6];
    // hırsız: 'demir'de pencerede baş-omuz gölgesi belirir; 'çalınıyor'da kol pencereden uzanır, kandili alır, dışarı çeker (kol pencere aralığında kırpılı)
    const sh = ramp(t, tD - .2, tD + .5, E.io2) * (1 - ramp(t, tC + 1.6, tC + 2.2, E.io2));
    const reach = ramp(t, tC - .25, tC + .35, E.io2), back = ramp(t, tC + .5, tC + 1.2, E.io2);
    const hand = lerp2(lerp2([WIN.x + WIN.w + 40, WIN.y + 40], [sill[0] + 18, sill[1] - 20], reach), [WIN.x + WIN.w + 80, WIN.y + 50], back);
    const held = t > tC + .35;
    room(ctx, t, { win: WIN, shadow: c => { c.save(); c.beginPath(); c.rect(WIN.x, WIN.y, WIN.w, WIN.h); c.clip();
      if (sh > 0) { c.globalAlpha = sh; c.fillStyle = 'rgba(60,62,66,.8)'; c.beginPath(); c.ellipse(WIN.x + WIN.w - 40, WIN.y + 46, 30, 36, 0, 0, TAU); c.fill(); c.fillRect(WIN.x + WIN.w - 84, WIN.y + 80, 100, 80); }
      if (reach > 0 && back < 1) { c.globalAlpha = 1; c.strokeStyle = '#3A302A'; c.lineCap = 'round'; c.lineWidth = 30; c.beginPath(); c.moveTo(WIN.x + WIN.w + 60, WIN.y + 70); c.quadraticCurveTo((WIN.x + WIN.w + hand[0]) / 2 + 20, hand[1] - 40, hand[0] + 20, hand[1] - 6); c.stroke();
        c.fillStyle = '#3A302A'; c.beginPath(); c.ellipse(hand[0], hand[1], 22, 14, -.2, 0, TAU); c.fill();
        if (held) ironLamp(c, hand[0] - 6, hand[1] + 18, 1.4, t, 1 - back); }
      c.restore(); } });
    // demir kandil pervazda (nişin yanında), çalınana kadar
    if (!held) ironLamp(ctx, sill[0], sill[1], 1.4, t, 1);
    // Epiktetos: 'kendine'de soldan gelir (topal adım, değnek), pencerenin önünde durur; 'toprak'ta toprak kandili pervaza koyar
    const s = 6.2, tA = tKe - .3, arrive = clamp((t - tA) / 1.9), x = lerp(240, 820, 1 - (1 - arrive) * (1 - arrive));
    const place = ramp(t, tT - .2, tT + .6, E.io2), put = t > tT + .55;
    if (t > tA) {
      const stand = ramp(t, tA + 1.5, tA + 1.9, E.io2);
      const lampH = lerp2([x + 70, FL - 46.5 * s + 150], [sill[0] - 40, sill[1] - 10], place);
      S2E.limp(ctx, x, s, t, 1, { stand, lk: LK_EPK, seed: 3, p: { handF: 'flat', head: -.08 * place, neck: .04 }, ik: { hF: put ? [x + 70, FL - 46.5 * s + 170] : lampH } });
      if (!put) clayLamp(ctx, lampH[0] + 10, lampH[1] - 6, 1.4, t);
    }
    if (put) clayLamp(ctx, sill[0] - 30, sill[1], 1.4, t, { flick: .3 * (1 - ramp(t, tT + .6, tT + 1.4)) });
  }, { post: window.S2E.POST });

  // ── P051 · orta · F10 · Epiktetos evinde yalnız; sonra kucağında kundak bebek, yanında bir kadın (dadı) ──
  // F10@yalnız: kandilin yanındaki tabureye oturur; @dostu: sağdan kadın kundakla girer; F10@bebeği#1: bebeği alır, kucağında tutar (sakallı, profil; hale yok, yuvarlak motif yok)
  // bebek: kundak (bantlı, bezin ucu açık) + yuvarlakça baş, küçük profil yüz (göz, burun, ağız çizgisi), kundaktan çıkan küçük el.
  // p: başın merkezi; a: gövdenin baştan ayağa yönü (açı). Hale/disk yok: baş ten renginde, saçlı, kenarı koyu kontur.
  const baby = (c, p, a, t) => { c.save(); c.translate(...p); c.rotate(a); c.scale(1.4, 1.4);
    c.fillStyle = '#E9DCC0'; c.strokeStyle = SK.ink; c.lineWidth = 2.4;
    c.beginPath(); spline(c, [[10, -20], [40, -22], [78, -16], [96, -4], [92, 12], [60, 20], [24, 22], [6, 14]], true, .8); c.fill(); c.stroke();
    c.strokeStyle = 'rgba(122,58,34,.7)'; c.lineWidth = 2; for (const k of [36, 58, 78]) { c.beginPath(); c.moveTo(k - 3, -19); c.quadraticCurveTo(k + 4, 0, k - 2, 18); c.stroke(); }
    // baş (kundağın ucundan çıkar), yüz yukarı bakar
    c.fillStyle = SK.clayL; c.strokeStyle = SK.ink; c.lineWidth = 2;
    c.beginPath(); spline(c, [[8, -14], [-4, -20], [-18, -16], [-24, -4], [-20, 10], [-6, 16], [8, 12]], true, .9); c.fill(); c.stroke();
    c.fillStyle = '#3A2418'; c.beginPath(); spline(c, [[2, -16], [-8, -20], [-20, -15], [-23, -6], [-14, -10], [-4, -10]], true, .8); c.fill(); // ince saç
    c.strokeStyle = SK.ink; c.lineWidth = 1.6; c.beginPath(); c.moveTo(-12, 2); c.quadraticCurveTo(-10, 0, -8, 2); c.stroke(); // kapalı göz
    c.beginPath(); c.moveTo(-6, 14); c.quadraticCurveTo(-2, 18, 2, 14); c.stroke(); // ağız
    c.beginPath(); c.moveTo(-14, 12); c.lineTo(-16, 17); c.lineTo(-11, 16); c.stroke(); // burun ucu
    // küçük el kundaktan çıkar, hafifçe kıpırdar
    const w = Math.sin(t * 2.3) * 2; c.fillStyle = SK.clayL; c.beginPath(); c.ellipse(26 + w, 20, 7, 5, .4, 0, TAU); c.fill(); c.stroke();
    c.restore(); };
  // P051'in sahnesi (P052 aynı odayı yakın planda sürdürür): o.cam [a, b] kamera
  S2E.ev51 = (ctx, st, o = {}) => {
    const S2E = window.S2E, t = st.t, tY = W_('F10', 'yalnız'), tD = W_('F10', 'dostu'), tB = W_('F10', 'bebeği', 1), tBu = W_('F10', 'büyütüyor'), FL = S2E.FL;
    S2E.cam(ctx, st, ...(o.cam || [[960, 560, 1.15], [985, 556, 1.2]]));
    room(ctx, t, { lx: 900 });
    clayLamp(ctx, NI.x + 66, NI.shelf - 8, 1.4, t); // rafta toprak kandil
    clayLamp(ctx, 900, FL - 6, 1.5, t);             // yerde kandil (önde, başın arkasında değil)
    const s = 6.4, ex = 560, sit = ramp(t, tY - .3, tY + .9, E.io2) * (1 - ramp(t, tD, tD + .8, E.io2)); // 'yalnız': baş eğilir, omuz düşer
    stool(ctx, ex - 10, FL, 150, 27 * s - 10);
    S2E.cane(ctx, [ex - 160, FL - 4], [ex - 110, FL - 430]);
    const take = ramp(t, tB - .25, tB + .55, E.io2), hold = t > tB + .3;
    // kadın: 'dostu'nda sağdan girer, bebeği iki kolla göğüs hizasında taşır; verince bir adım geride durur
    const wgo = ramp(t, tD - .2, tD + 1.9, E.lin), wst = ramp(t, tD + 1.5, tD + 2.1, E.io2), wx = lerp(1900, 1030, E.out2(wgo));
    const LKW = { fem: true, rf: true, smooth: true, noBand: true, hair: 'nape', hairPts: HAIR_RF_N, noCurls: true, garment: 'robe', himation: true, robeCol: '#A85A33', himCol: '#6E331B', noHemBand: true };
    const STW = { ...STY_EPK, white: '#D98A55', red: '#2E1E16' }; // saç bandı koyu (kırmızı bant yok)
    const chestE = [ex + 70, FL - 27 * s - 118]; // Epiktetos'un göğsü: bebeğin başı omzuna yakın
    if (t > tD - .2) {
      const chest = [wx - 46, FL - 46.5 * 6 - 96];
      const bp = hold ? null : lerp2(chest, [chestE[0] + 120, chestE[1] + 10], take);
      // kısa, alçak adım (etek açılmaz, diz eteğin içinde kalır)
      walkScene(ctx, null, wx, 6.0, t, -1, { noCam: true, ground: groundOf(() => FL), sty: STW, lk: LKW, stand: wst, lean: .02, seed: 55, stride: 20,
        p: { mouthFlat: true, handN: 'flat', handF: 'flat', head: .1, smile: .15 }, ik: hold ? { hN: [wx - 30, FL - 46.5 * 6 + 10], hF: [wx - 14, FL - 46.5 * 6 + 24] } : { hN: [bp[0] + 30, bp[1] + 22], hF: [bp[0] - 50, bp[1] + 20] } });
      if (bp) baby(ctx, [bp[0] + 50, bp[1] - 4], PI + .15, t); // baş kadının omzuna doğru (sağ), gövde kolları üstünde
    }
    // Epiktetos: bebeği göğsüne alır, baş bebeğe eğik
    const fE = S2E.seat({ x: ex, s, dir: 1, lk: LK_EPK, seed: 3, feet: [26, 26], extra: longDrape(LK_EPK.himCol), p: { torso: .06 + .06 * sit + .06 * take, neck: .08 + .1 * sit + .14 * take, head: .1 + .12 * sit + .16 * take, handN: 'flat', handF: 'flat', mouthFlat: !(t > tBu), smile: .3 * ramp(t, tBu, tBu + .6) } });
    const tgt = hold ? chestE : lerp2([ex + 110, FL - 27 * s + 40], [chestE[0] + 90, chestE[1] + 10], take);
    fE.ik.hN = [tgt[0] + 105, tgt[1] + 34]; fE.ik.hF = [tgt[0] - 4, tgt[1] + 30];
    figure(ctx, fE);
    if (hold) baby(ctx, [chestE[0] - 6, chestE[1] - 8], -.18, t); // başı omzuna yakın (solda), ayak ucu sağda
  };
  // ── P051 · orta · F10 · Epiktetos evinde yalnız; sonra kucağında kundak bebek, yanında bir kadın (dadı) ──
  // F10@yalnız: baş ve omuz düşer; @dostu: kadın bebeği göğsünde taşıyarak girer; F10@bebeği#1: bebeği göğsüne alır (sakallı, profil; hale ve yuvarlak motif yok)
  plan('P051', (ctx, st) => window.S2E.ev51(ctx, st), { post: window.S2E.POST });
})();
