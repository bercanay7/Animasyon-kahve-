// ATINA seti, SAHİP-3: P065, P080. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Ortak yardımcılar: window.S3 (s3/hucre.js).
'use strict';
(() => {
  // P065 · geniş · E13 · Kapı A planı: alacakaranlıkta Atina, güneş tepelerde; 'Hapishanenin görevlisi'nde kapıda ışık, 'girdi'de kapanır
  // sok.js sceneA'nın kopyası; ZAMAN.planId yerine çekim aralığı (st.at − 0,6 → st.end), çapalar Wd (0 tabanlı).
  function s3sceneA(ctx, st) {
      const t = st.t;
    const P = { t0: st.at - .6, t1: st.end }, tS = Wd('E13', 'Güneş'), tB = Wd('E13', 'batmak'), tH = Wd('E13', 'Hapishanenin'), tG = Wd('E13', 'girdi');
    baseView(ctx);
    const u = clamp((t - P.t0) / (P.t1 - P.t0));
    camAt(ctx, lerp(960, 1080, E.sine(u)), lerp(540, 600, E.sine(u)), lerp(1.0, 1.07, E.sine(u)));
    // gökyüzü: kara sır; batıda (sağda) alçak, sönük sıcak ışık; üstte soğuk
    nightGlaze(ctx, { x: 900, y: 150, r: 1200, cool: 'rgba(40,54,78,.38)' });
    // güneş: tepelerin üstünde, 'batmak'tan sonra yavaşça alçalır (halka ve ışın yok)
    const sy = lerp(540, 566, ramp(t, tB, P.t1 + 2, E.lin)), sx = 1480;
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, sx, sy, 520, 'rgba(170,80,34,.42)'); ctx.restore();
    ctx.fillStyle = '#D27D48'; ctx.beginPath(); ctx.arc(sx, sy, 40, 0, TAU); ctx.fill();
    // uzak tepeler (batı: Aigaleo), seyreltik sır
    ctx.fillStyle = '#3A1C10'; ctx.beginPath(); hillPath(ctx, [[1000, 640], [1180, 590], [1330, 560], [1480, 575], [1640, 548], [1800, 570], [2000, 600]]); ctx.lineTo(2100, 900); ctx.lineTo(1000, 900); ctx.fill();
    // Akropolis kayası (solda), üstünde tapınak (kil, sır kazıma)
    crag(ctx, [[180, 760], [300, 610], [420, 575], [760, 568], [880, 600], [980, 760]], { fill: '#5A2C16', seed: 21, wob: 6, strata: 3, lobes: 3, lw: 3 });
    temple(ctx, 600, 578, .62, 8, SK.clay, SK.ink);
    // ova ve şehir: alçak damlar (koyu), tepeler arası düzlük
    ctx.fillStyle = '#1C0F09'; ctx.fillRect(-400, 700, 2800, 600);
    const r = rng(5);
    for (let i = 0; i < 26; i++) { const hx = 60 + i * 72 + r() * 30, hw = 40 + r() * 34, hh = 18 + r() * 22; if (hx > 1080 && hx < 1560) continue; ctx.fillStyle = r() < .5 ? '#3A1D10' : '#4A2414'; ctx.fillRect(hx, 712 - hh, hw, hh + 10); }
    ctx.strokeStyle = 'rgba(201,112,63,.5)'; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.moveTo(-400, 712); ctx.lineTo(2400, 712); ctx.stroke();
    for (const [cx, ch] of [[1020, 120], [1050, 96], [1600, 130], [1640, 104], [260, 110]]) cypress(ctx, cx, 716, ch);
    // hapishane (önde sağ), kapı ışığı 'Hapishanenin'de açılır, 'girdi'de kapanır
    const door = ramp(t, tH - .2, tH + .4, E.io2) * (1 - ramp(t, tG, tG + .5, E.io2));
    prison(ctx, 1320, 760, 1.0, t, door);
    // ön zemin (tur 2): çarşıdan hapishane kapısına inen yol; kapının önünde karanlıkta bekleyen birkaç kişi
    ctx.fillStyle = '#120A07'; ctx.fillRect(-400, 760, 2800, 600);
    ctx.strokeStyle = SK.clay; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-400, 762); ctx.lineTo(2400, 762); ctx.stroke();
    // yol: çarşıdan kıvrılarak kapıya iner (düz koni değil: ışık konisi okunmasın); kenarında seyrek taşlar
    const road = [[1300, 764], [1345, 764], [1300, 820], [1150, 900], [1060, 980], [1080, 1100], [560, 1100], [700, 980], [900, 880], [1180, 805]];
    ctx.fillStyle = '#1F120C'; ctx.beginPath(); spline(ctx, road, true, .7); ctx.fill();
    const rs = rng(19); ctx.fillStyle = 'rgba(201,112,63,.22)';
    for (let k = 0; k < 26; k++) { const v = rs(), sd = rs() < .5 ? 0 : 1, x = sd ? lerp(1320, 1080, v) + (v > .6 ? -60 * (v - .6) : 0) : lerp(1200, 640, v), y = lerp(790, 1080, v) + (rs() - .5) * 14; ctx.beginPath(); ctx.ellipse(x + (sd ? 12 : -12), y, 5 + rs() * 5, 2.5 + rs() * 2, 0, 0, TAU); ctx.fill(); }
    // bekleyenler: dik duran, sırasız (farklı boy, aralık ve yön); 'Hapishanenin'de kapıdaki ışığa döner
    const turn = ramp(t, tH, tH + .8, E.io2);
    const W8 = [[880, 985, 2.25, 1, .2, .15, .35], [1020, 952, 2.05, -1, .15, .05, .55], [1200, 858, 1.6, 1, .05, .12, .25], [1262, 884, 1.75, -1, .25, .05, .45], [690, 905, 1.5, 1, -.05, .2, .3]]; // [x, y, ölçek, yön, baş, kol, dirsek]
    W8.forEach(([x, y, sc, dir, hd, sh, el], i) => {
      const lk = { rf: true, beard: i % 2 ? 'short' : 'long', hair: 'nape', hairPts: HAIR_RF_N, noCurls: true, garment: 'robe', himation: true, robeCol: '#A85A33', himCol: '#5E2C18', noHemBand: true };
      const tr = i === 3 ? turn : 0; // kapının önündeki biri kapıdaki ışığa döner
      const f = { x, y: y - 48 * sc, s: sc, dir: tr > .5 ? -dir : dir, sty: STY.red, lk, seed: 51 + i, idle: .8,
        p: { torso: .02 + .03 * (i % 2), neck: .05, head: hd, shN: sh, elN: el, shF: .1, elF: .25 + .2 * (i % 3), handN: 'flat', handF: 'flat', ankN: 0, ankF: 0 } };
      shadedFigure(ctx, f, { tint: 'rgba(10,12,18,.56)' });
    });
    // kuşlar yok; ışık kıpırtısı: güneş ışığı tepelerin kenarında hafifçe nefes alır
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, 1480, 600, 260, `rgba(200,96,40,${.10 + .03 * Math.sin(t * .9)})`); ctx.restore();
  }
  plan('P065', (ctx, st) => s3sceneA(ctx, st), { mb: 4 });

  // ── horoz (vazo motifi, kırmızı figür): kil gövde, siyah sır kuyruk (kil çizgili), koyu kırmızı ibik; tek kontur ──
  // (x, y): ayakların yere bastığı nokta; s ölçek (1 ≈ 220 px boy); dir -1 sola bakar; o: {peck 0..1, look 0..1, flap 0..1 (kanat açıklığı), ph (adım)}
  function rooster(ctx, x, y, s, o = {}) {
    const dir = o.dir ?? -1, pk = o.peck || 0, fl = o.flap || 0, lk = o.look || 0;
    ctx.save(); ctx.translate(x, y); ctx.scale(dir * s, s);
    // yerel: ileri +x, yukarı -y; gövde merkezi (0, -120)
    const hx = lerp(58, 96, pk) + 6 * lk, hy = lerp(-214, -100, pk) - 6 * lk, nk = [[30, -150], [44, -176], [hx - 8, hy + 6]];
    const body = [[-56, -150], [-20, -158], [22, -168], [44, -150], [48, -122], [30, -98], [-4, -88], [-38, -96], [-60, -122]];
    const neck = [[16, -160], [30, -186], [hx - 14, hy - 6], [hx + 8, hy - 4], [hx + 8, hy + 16], [50, -150], [46, -130]];
    const head = [[hx - 14, hy - 8], [hx - 2, hy - 18], [hx + 12, hy - 14], [hx + 16, hy - 2], [hx + 8, hy + 10], [hx - 8, hy + 8]];
    const legs = [[-4, -92], [-12, -48], [-16, 0], [12, -92], [16, -48], [22, 0]];
    const wingUp = fl, wing = [[-44, -132 - 40 * wingUp], [-8, -160 - 70 * wingUp], [30, -150 - 40 * wingUp], [32, -122], [-2, -106], [-42, -112]];
    const shapes = [
      { path: c => spline(c, body), fill: SK.clay }, { path: c => spline(c, neck), fill: SK.clay }, { path: c => spline(c, head), fill: SK.clay },
    ];
    // kuyruk: arkada yukarı kalkıp geriye ve aşağı kıvrılan uzun orak tüyler (siyah sır, kil orta çizgi)
    ctx.lineCap = 'round';
    for (let i = 0; i < 4; i++) { const sw = Math.sin((window.FIG_T || 0) * 1.3 + i) * 3, h = 150 - i * 22, bk = 70 + i * 14;
      ctx.beginPath(); ctx.moveTo(-52, -140 + i * 6); ctx.bezierCurveTo(-60, -140 - h * .9, -70 - bk * .6, -150 - h + sw, -60 - bk, -120 - h * .35 + sw); ctx.quadraticCurveTo(-62 - bk * 1.1, -110 - h * .1, -56 - bk * 1.05, -100 + i * 6);
      ctx.strokeStyle = SK.ink; ctx.lineWidth = 16 - i * 2; ctx.stroke(); ctx.strokeStyle = 'rgba(201,112,63,.5)'; ctx.lineWidth = 1.8; ctx.stroke(); }
    ctx.fillStyle = SK.ink; ctx.beginPath(); ctx.moveTo(-50, -150); ctx.quadraticCurveTo(-86, -150, -96, -112); ctx.quadraticCurveTo(-74, -104, -54, -112); ctx.closePath(); ctx.fill();
    // bacaklar ve parmaklar (siyah sır çizgi), mahmuz
    ctx.strokeStyle = SK.ink; ctx.lineWidth = 7; for (let k = 0; k < 2; k++) { const L = legs.slice(k * 3, k * 3 + 3); ctx.beginPath(); ctx.moveTo(...L[0]); ctx.lineTo(...L[1]); ctx.lineTo(...L[2]); ctx.stroke();
      ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(L[2][0] - 18, 0); ctx.lineTo(L[2][0] + 24, 0); ctx.moveTo(L[2][0], 0); ctx.lineTo(L[2][0] - 10, -8); ctx.moveTo(L[1][0] - 2, L[1][1] + 26); ctx.lineTo(L[1][0] - 10, L[1][1] + 24); ctx.stroke(); ctx.lineWidth = 7; }
    ctx.restore();
    ctx.save(); ctx.translate(x, y); ctx.scale(dir * s, s);
    S3.union(ctx, shapes, { lw: 3, detail: c => {
      // kanat (siyah sır, kil kazıma tüy çizgileri); flap ile kalkar
      c.fillStyle = '#2A140C'; c.beginPath(); spline(c, wing); c.fill(); c.strokeStyle = SK.ink; c.lineWidth = 3; c.stroke();
      c.strokeStyle = 'rgba(201,112,63,.6)'; c.lineWidth = 2.2; for (let i = 0; i < 4; i++) { const u = (i + 1) / 5; c.beginPath(); c.moveTo(lerp(-38, 22, u), lerp(-116, -122, u)); c.quadraticCurveTo(lerp(-28, 12, u), lerp(-142, -162, u) - 40 * wingUp, lerp(-34, 26, u), lerp(-132, -152, u) - 50 * wingUp); c.stroke(); }
      // boyun tüyleri (kazıma)
      c.strokeStyle = SK.ink; c.lineWidth = 1.8; for (let i = 0; i < 5; i++) { const u = i / 5; c.beginPath(); c.moveTo(lerp(26, hx - 10, u), lerp(-160, hy + 10, u)); c.lineTo(lerp(34, hx - 2, u) + 4, lerp(-150, hy + 20, u)); c.stroke(); }
      // ibik ve sakal (koyu kırmızı, küçük; kan okunmasın: koyu, sır kenarlı), gaga, göz
      c.fillStyle = '#7A2A1A'; c.beginPath(); c.moveTo(hx - 12, hy - 14); for (let i = 0; i < 4; i++) { c.quadraticCurveTo(hx - 10 + i * 7, hy - 30, hx - 6 + i * 7, hy - 16); } c.closePath(); c.fill(); c.strokeStyle = SK.ink; c.lineWidth = 1.8; c.stroke();
      c.beginPath(); c.ellipse(hx + 8, hy + 16, 5, 8, 0, 0, TAU); c.fill(); c.stroke();
      c.fillStyle = '#E0A050'; c.beginPath(); c.moveTo(hx + 14, hy - 6); c.lineTo(hx + 28, hy - 1); c.lineTo(hx + 14, hy + 3); c.closePath(); c.fill(); c.stroke();
      c.fillStyle = SK.ink; c.beginPath(); c.arc(hx + 4, hy - 6, 2.6, 0, TAU); c.fill();
      // göğüs tüyleri (pul kazıma)
      c.strokeStyle = 'rgba(14,9,7,.6)'; c.lineWidth = 1.6; for (let i = 0; i < 9; i++) { const px = 8 + (i % 3) * 12, py = -150 + Math.floor(i / 3) * 15; c.beginPath(); c.arc(px, py, 6, .2, PI - .2); c.stroke(); }
    } });
    ctx.restore();
  }

  // P080 · orta · E28 · Asklepios tapınağı önünde bir horoz (vazo motifi); tanrı figürü yok, ışık ve tapınak
  //   'Asklepios' horoz başını kaldırır; 'şifa' tapınağın içinde kandil yanar; 'borcun' horoz yerden gagalar; 'iki bin' başını çevirir; 'tartışılıyor' kanat çırpar
  plan('P080', (ctx, st) => {
    const t = st.t, W = (w, n) => Wd('E28', w, n), tAs = W('asklepios'), tSi = W('şifa'), tBo = W('borcun'), tIk = W('iki'), tTa = W('tartışılıyor');
    S3.cam(ctx, [900, 600, 1.12], [920, 620, 1.2], st);
    nightGlaze(ctx, { x: 980, y: 420, r: 1200, cool: 'rgba(42,56,84,.42)' });
    // uzakta tepeler ve servi (kapı A ile aynı dil)
    ctx.fillStyle = '#2A140B'; ctx.beginPath(); ctx.moveTo(-300, 700); ctx.quadraticCurveTo(400, 600, 900, 660); ctx.quadraticCurveTo(1400, 610, 2300, 680); ctx.lineTo(2300, 900); ctx.lineTo(-300, 900); ctx.fill();
    for (const [cx, ch] of [[300, 260], [350, 200], [1640, 280], [1700, 220]]) { ctx.fillStyle = '#1E0E08'; ctx.beginPath(); ctx.moveTo(cx, 760 - ch); ctx.quadraticCurveTo(cx + ch * .16, 760 - ch * .45, cx + ch * .07, 760); ctx.lineTo(cx - ch * .07, 760); ctx.quadraticCurveTo(cx - ch * .16, 760 - ch * .45, cx, 760 - ch); ctx.fill(); }
    // tapınak: kil ve sır kazıma; içi karanlık, 'şifa'da içeride kandil ışığı (tanrı figürü yok)
    const lit = ramp(t, tSi - .2, tSi + .9, E.io2), fl = .03 * Math.sin(t * 8) + .02 * Math.sin(t * 5.1);
    ctx.fillStyle = '#060404'; ctx.fillRect(1060 - 240, 800 - 330, 480, 260);
    if (lit > 0) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, 1060, 700, 260, `rgba(255,170,90,${(lit * (.32 + fl)).toFixed(3)})`); ctx.restore();
      ctx.save(); ctx.globalAlpha = lit; oilLamp(ctx, 1060, 742, 1.8, t); ctx.restore(); }
    temple(ctx, 1060, 800, 2.9, 6, SK.clay, SK.ink);
    // zemin
    ctx.fillStyle = '#140B07'; ctx.fillRect(-400, 800, 2800, 400); ctx.strokeStyle = SK.clay; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-400, 800); ctx.lineTo(2400, 800); ctx.stroke();
    // horoz: basamağın önünde, sola bakar
    const look = ramp(t, tAs - .1, tAs + .4, E.io2) * (1 - ramp(t, tBo - .2, tBo + .2));
    const peck = t > tBo - .1 && t < tBo + 1.1 ? Math.pow(Math.sin(clamp((t - tBo + .1) / 1.2) * PI * 2), 2) : 0;
    const turn = ramp(t, tIk - .1, tIk + .4, E.io2);
    const flap = t > tTa - .1 ? Math.abs(Math.sin((t - tTa + .1) * 9)) * (1 - ramp(t, tTa + 1.2, tTa + 1.8)) : 0;
    rooster(ctx, 560, 900, 1.45, { dir: turn > .5 ? 1 : -1, peck, look, flap });
    ctx.fillStyle = 'rgba(0,0,0,.25)'; ctx.beginPath(); ctx.ellipse(560, 904, 110, 12, 0, 0, TAU); ctx.fill();
  }, { mb: 4 });
})();
