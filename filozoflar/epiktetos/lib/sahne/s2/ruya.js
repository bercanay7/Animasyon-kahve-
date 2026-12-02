// RUYA seti, SAHİP-2: P038, P039, P046, P048, P049. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Simgesel yüzey: siyah sır üstünde kırmızı figür. Tanrı figürle çizilmez: lir ve ışık.
// Yasalar figür değil gölge: kapı aralığından düşen ışıkta yere uzanan sütun ve insan gölgeleri (kanat, yüz, ayakta duran beden yok).
'use strict';
(() => {
  const w = (id, s, n = 0, e = false) => Wd(id, s, n, e);
  const r = (t, a, b, e = E.io2) => ramp(t, a, b, e);
  const FL = 880;
  // ── lir (khelys): kaplumbağa kabuğu ses kutusu, iki kıvrık kol, boyunduruk, yedi tel. o.vib: tel titreşimi (0..1), a: görünürlük ──
  function lyre(ctx, x, y, s, t, o = {}) {
    const a = o.a ?? 1; if (a <= 0) return;
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.globalAlpha *= a; ctx.lineJoin = 'round'; ctx.lineCap = 'round';
    const ink = SK.ink, clay = o.col || SK.clay;
    // kollar (keçi boynuzu kavsi): kutunun iki yanından yukarı, uçta dışa kıvrılır
    for (const sg of [-1, 1]) {
      const P = [[sg * 34, -10], [sg * 52, -60], [sg * 40, -120], [sg * 46, -170], [sg * 66, -182]];
      ctx.beginPath(); spline(ctx, P, false, .8); ctx.strokeStyle = ink; ctx.lineWidth = 15; ctx.stroke(); ctx.strokeStyle = clay; ctx.lineWidth = 9; ctx.stroke();
    }
    // boyunduruk (yatay çubuk, kolların ucuna yakın; uçları kolların dışına taşmaz: haç okunmasın)
    ctx.strokeStyle = ink; ctx.lineWidth = 12; ctx.beginPath(); ctx.moveTo(-44, -160); ctx.lineTo(44, -160); ctx.stroke(); ctx.strokeStyle = clay; ctx.lineWidth = 6; ctx.stroke();
    // ses kutusu: kabuk (dilimli), önde köprü
    ctx.fillStyle = clay; ctx.strokeStyle = ink; ctx.lineWidth = 3.2; ctx.beginPath(); ctx.ellipse(0, 14, 56, 40, 0, 0, TAU); ctx.fill(); ctx.stroke();
    ctx.lineWidth = 1.8; for (const [cx, cy, rx, ry] of [[0, 14, 30, 20], [-34, 4, 12, 10], [34, 4, 12, 10], [-26, 34, 12, 9], [26, 34, 12, 9]]) { ctx.beginPath(); ctx.ellipse(cx, cy, rx, ry, 0, 0, TAU); ctx.stroke(); }
    ctx.fillStyle = ink; ctx.fillRect(-26, 40, 52, 6);
    // teller: köprüden boyunduruğa; titreşimde ortası yana salınır
    const vib = o.vib || 0;
    ctx.strokeStyle = o.str || '#E8C9A0'; ctx.lineWidth = 1.6;
    for (let i = 0; i < 7; i++) {
      const xb = -21 + i * 7, xt = -27 + i * 9, amp = vib * (2.4 + (i % 3)) * Math.sin(t * (40 + i * 7) + i);
      ctx.beginPath(); ctx.moveTo(xb, 42); ctx.quadraticCurveTo((xb + xt) / 2 + amp, -60, xt, -158); ctx.stroke();
    }
    ctx.restore();
  }
  // vazo frizleri (üst ve alt bant): simgesel yüzeyin çerçevesi
  function bands(ctx, y0 = 120, y1 = 960) { meander(ctx, -400, 2400, y0, 34, SK.clay, SK.glaze); meander(ctx, -400, 2400, y1, 34, SK.clay, SK.glaze); }
  // kazıma açılışı: soldan sağa (ya da merkezden) açılan maske; draw(c) yalnız açılan bölgede görünür
  function reveal(ctx, p, x0, x1, draw) {
    if (p <= 0) return; if (p >= 1) return draw(ctx);
    const xm = lerp(x0, x1, E.io2(p));
    ctx.save(); ctx.beginPath(); ctx.rect(-4000, -4000, xm + 4000, 9000); ctx.clip(); draw(ctx); ctx.restore();
    // açılan kenarda ince kil kazıma çizgisi
    ctx.save(); ctx.strokeStyle = 'rgba(224,138,82,.6)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(xm, -2000); ctx.lineTo(xm, 3000); ctx.stroke(); ctx.restore();
  }

  // P038 · geniş · D05 · Rüya: siyah sır üstünde bir lir ve ışık; uyuyan Sokrates'in silueti
  //   D05@müzik: lirin telleri titrer · ara: D05@rüya lir ışıktan belirir; D05@Sokrates uyuyanın başı kıpırdar
  plan('P038', (ctx, st) => {
    const t = st.t, tR = w('D05', 'rüya'), tS = w('D05', 'sokrates'), tM = w('D05', 'müzik');
    S2.cam(ctx, st, [960, 560, .98], [960, 520, 1.06]);
    nightGlaze(ctx, { x: 960, y: 380, r: 1100, cool: 'rgba(40,52,78,.30)' });
    bands(ctx, 90, 990);
    const appear = r(t, tR - .4, tR + 1.4, E.sine), vib = r(t, tM - .05, tM + .2) * (1 - .6 * r(t, tM + 1.2, tM + 2.2)) + .15 * appear;
    // ışık: lirin ardında sıcak, yumuşak; başın çevresinde değil
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, 960, 340, 420, `rgba(242,164,83,${(.08 + .22 * appear + .06 * vib * Math.sin(t * 9)).toFixed(3)})`); ctx.restore();
    lyre(ctx, 960, 420, 1.35, t, { a: .15 + .85 * appear, vib });
    // uyuyan Sokrates: alt bantta, yatağıyla küçük ve soğuk gölgede (silüet)
    const L = layer('s2sl'); L.setTransform(ctx.getTransform());
    L.save(); L.translate(960 - 1270 * .55, 860 - 690 * .55); L.scale(.55, .55);
    klineBed(L, 880, 1660, 690, { leg: 164 }); S2.sleeper(L, t + .6 * Math.sin(r(t, tS - .1, tS + .8) * PI)); L.restore();
    L.setTransform(1, 0, 0, 1, 0, 0); L.globalCompositeOperation = 'source-atop'; L.fillStyle = 'rgba(14,16,24,.62)'; L.fillRect(0, 0, CW, CH); L.globalCompositeOperation = 'source-over';
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(LY.s2sl, 0, 0); ctx.restore();
    // müzikte havaya yükselen birkaç ışık noktası (lirden; notalar değil)
    if (t > tM - .1) motesN(ctx, t, 14, 77, 960, 300, 160, 120, .5 * r(t, tM, tM + .8), '242,190,120');
  });

  // ── Ezop: tilki ve karga (kırmızı figür: kil siluet, siyah kazıma) ──
  function fox(ctx, x, y, s, t, look = 0) { // yan profil: ince uzun gövde, gür kuyruk kalkık, sivri kulak ve burun; ayaklar ince, pençeli
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.lineJoin = 'round'; ctx.lineCap = 'round';
    const tw = Math.sin(t * 1.7) * 5;
    ctx.fillStyle = SK.clay; ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.2;
    const leg = (x0, y0, a, k) => { ctx.save(); ctx.translate(x0, y0); ctx.rotate(a); ctx.beginPath(); spline(ctx, [[-5, 0], [-4, 16], [-3 + k, 30], [-4 + k, 38], [6 + k, 40], [3 + k, 34], [3, 16], [5, 0]], true, .6); ctx.fill(); ctx.stroke(); ctx.restore(); };
    leg(-48, -22, .15, -2); leg(30, -24, -.12, 1); // uzak bacaklar
    ctx.beginPath(); spline(ctx, [[-62, -40], [-96, -62 + tw], [-142, -70 + tw], [-168, -52 + tw], [-150, -40 + tw * .5], [-110, -36], [-70, -26]], true, .8); ctx.fill(); ctx.stroke(); // kuyruk
    ctx.beginPath(); spline(ctx, [[-70, -44], [-30, -56], [20, -58], [50, -50], [56, -30], [34, -20], [-20, -18], [-62, -22]], true, .85); ctx.fill(); ctx.stroke(); // gövde
    leg(-40, -24, -.05, 2); leg(40, -26, .08, 2); // yakın bacaklar
    ctx.save(); ctx.translate(52, -48); ctx.rotate(-.45 - .4 * look);
    ctx.beginPath(); spline(ctx, [[-12, 10], [-10, -10], [0, -20], [12, -16], [22, -10], [48, -4], [46, 2], [20, 8]], true, .7); ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(-2, -16); ctx.lineTo(0, -40); ctx.lineTo(12, -18); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.fillStyle = SK.ink; ctx.beginPath(); ctx.ellipse(20, -8, 3, 1.6, -.2, 0, TAU); ctx.fill(); ctx.beginPath(); ctx.arc(47, -1, 2.4, 0, TAU); ctx.fill();
    ctx.restore();
    ctx.strokeStyle = SK.ink; ctx.lineWidth = 1.3; ctx.beginPath(); ctx.moveTo(-150, -56 + tw); ctx.quadraticCurveTo(-118, -54, -84, -42); ctx.moveTo(-40, -50); ctx.quadraticCurveTo(0, -44, 36, -50); ctx.moveTo(-50, -30); ctx.quadraticCurveTo(0, -26, 40, -30); ctx.stroke();
    ctx.restore();
  }
  function crow(ctx, x, y, s, t, beak = 0, drop = 0) {
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.lineJoin = 'round'; ctx.lineCap = 'round';
    ctx.fillStyle = SK.clay; ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.2;
    ctx.beginPath(); spline(ctx, [[-30, 0], [-12, -20], [14, -24], [26, -16], [20, 4], [-6, 12], [-40, 18], [-46, 10]], true, .8); ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.arc(22, -26, 11, 0, TAU); ctx.fill(); ctx.stroke();
    // gaga: açılınca alt çene iner
    ctx.fillStyle = SK.ink; ctx.beginPath(); ctx.moveTo(31, -30); ctx.lineTo(50, -26); ctx.lineTo(32, -24); ctx.closePath(); ctx.fill();
    ctx.beginPath(); ctx.moveTo(32, -24); ctx.lineTo(48, -23 + 10 * beak); ctx.lineTo(31, -20); ctx.closePath(); ctx.fill();
    ctx.beginPath(); ctx.arc(24, -29, 2, 0, TAU); ctx.fill();
    ctx.lineWidth = 1.4; for (let k = 0; k < 4; k++) { ctx.beginPath(); ctx.moveTo(-6 + k * 6, -14); ctx.quadraticCurveTo(-14 + k * 5, 0, -30 + k * 4, 10); ctx.stroke(); }
    ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.moveTo(0, 12); ctx.lineTo(-2, 24); ctx.moveTo(8, 10); ctx.lineTo(8, 24); ctx.stroke();
    // peynir: gagada, açılınca düşer
    const py = -24 + 260 * E.in2(drop), px = 50 + 20 * drop;
    ctx.fillStyle = '#E8C9A0'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 1.4; ctx.beginPath(); ctx.moveTo(px - 6, py - 4); ctx.lineTo(px + 6, py - 6); ctx.lineTo(px + 5, py + 5); ctx.lineTo(px - 6, py + 4); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.restore();
  }
  // P039 · orta · D06 · Duvarda Ezop hayvanları belirir: tilki, karga; bir yanda Apollon'un lir motifi
  //   D06@Apollon: lir belirir · D06@Ezop: tilki ve karga · ara: D06@çevirdi karga gagasını açar, peynir düşer
  plan('P039', (ctx, st) => {
    const t = st.t, tA = w('D06', 'apollona'), tE = w('D06', 'ezopun'), tC = w('D06', 'çevirdi');
    S2.cam(ctx, st, [960, 540, 1.04], [990, 545, 1.1]);
    nightGlaze(ctx, { x: 960, y: 480, r: 1200, cool: 'rgba(40,52,78,.26)' });
    ctx.strokeStyle = 'rgba(201,112,63,.10)'; ctx.lineWidth = 2;
    for (let k = 0; k < 7; k++) { const y = 100 + k * 140; ctx.beginPath(); ctx.moveTo(-400, y); ctx.lineTo(2400, y); ctx.stroke(); }
    bands(ctx, 150, 930);
    const la = r(t, tA - .3, tA + .9), ea = r(t, tE - .3, tE + 1.4), beak = r(t, tC - .2, tC + .2), drop = r(t, tC + .1, tC + 1.1, E.lin);
    reveal(ctx, la, 260, 700, c => { c.save(); c.globalCompositeOperation = 'lighter'; glow(c, 480, 520, 260, 'rgba(242,164,83,.16)'); c.restore(); lyre(c, 480, 600, 1.15, t, { vib: .2 }); });
    reveal(ctx, ea, 860, 1720, c => {
      // dal (zeytin), üstünde karga; altta tilki yukarı bakar
      vaseTree(c, 1640, 900, 2.3, 31, t, { branches: 6, reach: 110, fill: SK.clay, ink: SK.ink });
      crow(c, 1540, 352, 2.5, t, beak, drop);
      fox(c, 1150, 900, 2.0, t, .7 + .3 * beak);
    });
  });

  // ── kapı ve ışık (yasalar sahneleri) ──
  // gölge şeritleri: eşikten (x0..x1, FL) izleyiciye doğru yerde uzanır; tür 'c' sütun (başlıklı), 'i' insan (omuz + baş)
  const LAWS = [['c', -.32, 1.0], ['i', -.18, .9], ['i', -.07, .95], ['c', .05, 1.05], ['i', .16, .85], ['i', .26, .92], ['c', .38, 1.0]];
  function lawShadows(ctx, ox, oy, L, a, spread = 1) { // ox,oy: eşikteki ışık noktası; gölgeler aşağı (izleyiciye) yelpaze açar, uzaklaştıkça genişler
    ctx.save(); ctx.fillStyle = `rgba(8,6,6,${(.88 * a).toFixed(3)})`;
    for (const [k, ang, ln] of LAWS) {
      const A = PI / 2 + ang * 2.7 * spread, d = [Math.cos(A), Math.sin(A)], n = [-d[1], d[0]], len_ = L * ln * (1 - .25 * Math.abs(ang)), w0 = k === 'c' ? 8 : 6, w1 = k === 'c' ? 58 : 48;
      const P = (u, ww) => [ox + d[0] * len_ * u + n[0] * ww, oy + d[1] * len_ * u + n[1] * ww];
      const W_ = u => lerp(w0, w1, u);
      ctx.beginPath(); ctx.moveTo(...P(0, -w0)); ctx.lineTo(...P(.84, -W_(.84)));
      if (k === 'c') { ctx.lineTo(...P(.86, -W_(.86) * 1.5)); ctx.lineTo(...P(.94, -W_(.94) * 1.6)); ctx.lineTo(...P(.94, W_(.94) * 1.6)); ctx.lineTo(...P(.86, W_(.86) * 1.5)); }
      else { ctx.quadraticCurveTo(...P(.88, -W_(.88) * 1.3), ...P(.89, -W_(.89) * .45)); ctx.quadraticCurveTo(...P(1.0, -W_(1) * .75), ...P(1.0, 0)); ctx.quadraticCurveTo(...P(1.0, W_(1) * .75), ...P(.89, W_(.89) * .45)); ctx.quadraticCurveTo(...P(.88, W_(.88) * 1.3), ...P(.84, W_(.84))); }
      ctx.lineTo(...P(.84, W_(.84))); ctx.lineTo(...P(0, w0)); ctx.closePath(); ctx.fill();
      if (k === 'c') { ctx.save(); ctx.strokeStyle = `rgba(60,34,20,${(.55 * a).toFixed(3)})`; ctx.lineWidth = 2; for (const f of [-.3, .3]) { ctx.beginPath(); ctx.moveTo(...P(.05, w0 * f)); ctx.lineTo(...P(.82, W_(.82) * f)); ctx.stroke(); } ctx.restore(); }
    }
    ctx.restore();
  }
  // geniş kapı görünümü: duvar, söve, aralık (gap 0..1), yerde ışık kaması (perspektifli)
  function doorWall(ctx, t, gap, o = {}) {
    nightGlaze(ctx, { x: 900, y: 500, r: 1300, cool: 'rgba(40,52,78,.28)' });
    ctx.strokeStyle = 'rgba(201,112,63,.12)'; ctx.lineWidth = 2;
    for (let k = 0; k < 6; k++) { const y = 160 + k * 120; ctx.beginPath(); ctx.moveTo(-400, y); ctx.lineTo(2400, y); ctx.stroke(); for (let i = 0; i < 10; i++) { const x = (k % 2) * 140 + i * 280 - 240; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y + 120); ctx.stroke(); } }
    ctx.fillStyle = '#140B07'; ctx.fillRect(-400, FL, 2800, 900);
    const X = o.x ?? 760, Wd_ = 240, top = 300, fl = .85 + .08 * Math.sin(t * 6.1) + .05 * Math.sin(t * 13.3) - (o.flick || 0);
    const gw = Wd_ * gap;
    // kaba söve
    ctx.fillStyle = SK.clayD; ctx.fillRect(X - 26, top - 30, Wd_ + 52, FL - top + 30); ctx.strokeStyle = SK.ink; ctx.lineWidth = 3; ctx.strokeRect(X - 26, top - 30, Wd_ + 52, FL - top + 30);
    ctx.fillStyle = '#050403'; ctx.fillRect(X, top, Wd_, FL - top);
    if (gw > .5) {
      ctx.fillStyle = `rgba(255,214,160,${(.92 * fl).toFixed(3)})`; ctx.fillRect(X + Wd_ - gw, top, gw, FL - top);
      // yerde ışık kaması: eşikten izleyiciye açılır
      ctx.save(); ctx.globalCompositeOperation = 'lighter';
      const g = ctx.createLinearGradient(0, FL, 0, FL + 420); g.addColorStop(0, `rgba(255,190,120,${(.5 * fl * Math.min(1, gap * 3)).toFixed(3)})`); g.addColorStop(1, 'rgba(255,190,120,0)');
      ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(X + Wd_ - gw, FL); ctx.lineTo(X + Wd_, FL); ctx.lineTo(X + Wd_ + 420 * gap + 260, FL + 460); ctx.lineTo(X + Wd_ - gw - 120 - 180 * gap, FL + 460); ctx.closePath(); ctx.fill();
      glow(ctx, X + Wd_ - gw / 2, (top + FL) / 2, 300, `rgba(255,190,120,${(.12 * fl * Math.min(1, gap * 2)).toFixed(3)})`);
      ctx.restore();
    }
    // kanat (sol menteşe): aralık kadar daralır
    ctx.fillStyle = '#6A3119'; ctx.fillRect(X, top, Wd_ - gw, FL - top);
    ctx.strokeStyle = 'rgba(14,9,7,.75)'; ctx.lineWidth = 2; for (let k = 1; k < 4; k++) { const xx = X + (Wd_ - gw) * k / 4; ctx.beginPath(); ctx.moveTo(xx, top + 6); ctx.lineTo(xx, FL - 6); ctx.stroke(); }
    ctx.fillStyle = 'rgba(201,112,63,.35)'; ctx.fillRect(X, top + 170, Wd_ - gw, 6); ctx.fillRect(X, top + 420, Wd_ - gw, 6);
    ctx.fillStyle = SK.ink; ctx.fillRect(X + Wd_ - gw - 6, top, 6, FL - top);
    ctx.strokeStyle = SK.clay; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-400, FL); ctx.lineTo(X - 26, FL); ctx.moveTo(X + Wd_ + 26, FL); ctx.lineTo(2400, FL); ctx.stroke();
    return { X, Wd: Wd_, top, gw };
  }
  // P046 · geniş · D13 · Kapı aralığında ışık; yerde uzun gölgeler belirir (yasalar: figür değil gölge)
  //   D13@yasaları: gölgeler büyür · ara: D13@sahneyle kapı aralanır; D13@kaçarken aralıktan bir gölge geçer
  // tur 2 (yönetmen): gölgeler soyut kalıyordu. Kapı aralığının dışında duran birkaç insanın uzun gölgesi içeri düşer: yerde (kapıdan izleyiciye uzanır)
  // ve kapının yanındaki duvarda (ışık lekesinin içinde); arkada sütun gölgeleri. İnsanların kendisi hiç görünmez; gölgeler yere basar, kanat ve yüz yok.
  const LAWP = [[0, 5.6, .0, 141], [1, 6.2, .04, 142], [2, 5.3, -.03, 143], [3, 5.9, .02, 144]]; // [sıra, ölçek, baş, tohum]
  function shadowFig(ctx, items, col) { // figür silüetlerini (gölge rengi) dönüşümle tek katmanda bas: [sx, sy, kx, ky, f]; (sx,sy) ayak noktası; kx yatay kayma, ky dikey ölçek (eksi: yere yatık, baş izleyiciye)
    const L = layer('s2law'), T = ctx.getTransform();
    for (const [sx, sy, kx, ky, f] of items) { L.setTransform(T); L.translate(sx, sy); L.transform(1, 0, kx, ky, 0, 0); figure(L, { ...f, x: 0, y: -47.6 * f.s, idle: 0, still: true }); }
    L.setTransform(1, 0, 0, 1, 0, 0); L.globalCompositeOperation = 'source-in'; L.fillStyle = col; L.fillRect(0, 0, CW, CH); L.globalCompositeOperation = 'source-over';
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(LY.s2law, 0, 0); ctx.restore();
  }
  plan('P046', (ctx, st) => {
    const t = st.t, tSa = w('D13', 'sahneyle'), tK = w('D13', 'kaçarken'), tY = w('D13', 'yasaları'), tB = w('D13', 'belirdi');
    S2.cam(ctx, st, [900, 700, .92], [880, 720, .98]);
    const gap = .12 + .55 * r(t, tSa - .3, tSa + 1.4), pass = r(t, tK - .2, tK + .9, E.lin);
    const D = doorWall(ctx, t, gap, { x: 360, flick: .25 * Math.sin(pass * PI) });
    const grow = r(t, tY - .3, tB + .6, E.out2), a = Math.min(1, .15 + grow), fl = .85 + .07 * Math.sin(t * 6.1) + .04 * Math.sin(t * 13.3);
    // duvarda ışık lekesi: kapının sağında, eğik (aralık açıldıkça genişler)
    const wx0 = D.X + D.Wd + 40, wx1 = wx0 + 260 + 620 * gap;
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = `rgba(214,140,84,${(.30 * fl * Math.min(1, gap * 2)).toFixed(3)})`;
    ctx.beginPath(); ctx.moveTo(wx0, FL); ctx.lineTo(wx0, 330); ctx.lineTo(wx1, 250); ctx.lineTo(wx1 + 80, FL); ctx.closePath(); ctx.fill(); ctx.restore();
    const shd = `rgba(9,6,5,${(.9 * a).toFixed(3)})`;
    ctx.save(); ctx.beginPath(); ctx.moveTo(wx0, FL); ctx.lineTo(wx0, 330); ctx.lineTo(wx1, 250); ctx.lineTo(wx1 + 80, FL); ctx.closePath(); ctx.clip();
    // arkada sütun gölgeleri (düz gövde, başlık), sonra insan gölgeleri: 'yasaları'nda uzar (dikey ölçek büyür)
    for (const [k, cx] of [[0, wx0 + 470], [1, wx0 + 640]]) { const top = lerp(FL - 120, 210, grow); ctx.fillStyle = `rgba(9,6,5,${(.75 * a).toFixed(3)})`; ctx.fillRect(cx, top + 40, 46, FL - top); ctx.fillRect(cx - 18, top + 14, 82, 28); ctx.fillRect(cx - 10, top, 66, 16); }
    shadowFig(ctx, LAWP.map(([i, s, hd, sd]) => [wx0 + 80 + i * 105, FL, -.16, lerp(.3, .92, grow), S2.standing({ x: 0, s, dir: i % 2 ? -1 : 1, lk: S2.LK_OGR[i % 5], seed: sd, sleeve: false, p: { neck: .04 + hd, head: hd, shN: .12, elN: .3 + .1 * i } })]), shd);
    ctx.restore();
    // yerde: aynı insanların gölgeleri eşikten izleyiciye uzanır (baş aşağıda, ışık kamasının içinde)
    ctx.save(); ctx.beginPath(); ctx.rect(-400, FL, 2800, 900); ctx.clip();
    shadowFig(ctx, LAWP.map(([i, s, hd, sd]) => [D.X + D.Wd - D.gw * .5 + (i - 1.5) * 16, FL + 4, (i - 1.5) * .45 + .3, -lerp(.15, .62, grow), S2.standing({ x: 0, s, dir: 1, lk: S2.LK_OGR[i % 5], seed: sd, sleeve: false, p: { neck: .04 + hd, head: hd, shN: .12, elN: .3 } })]), `rgba(9,6,5,${(.82 * a).toFixed(3)})`);
    ctx.restore();
    // aralıktan geçen gölge (kaçış anı): ışık şeridi bir an kararır
    if (pass > 0 && pass < 1) { ctx.fillStyle = `rgba(8,6,6,${(.8 * Math.sin(pass * PI)).toFixed(3)})`; ctx.fillRect(D.X + D.Wd - D.gw, D.top, D.gw, FL - D.top); }
    // Sokrates sağda, karanlıkta (sahnenin tanığı)
    ctx.save(); ctx.translate(1660, 0); stool(ctx, 0, FL, 100, 140);
    shadedFigure(ctx, S2.seated({ x: 0, seat: FL - 140, s: 5.2, dir: -1, lk: LK_SOK, seed: 3, idle: .5, feet: [23, 18], p: { neck: .02, head: .02 } }), { tint: 'rgba(10,12,18,.62)' });
    ctx.restore();
  });
  // P048 · orta · D15 · Duvarda gölgeler mahkeme sahnesini oynar: kürsü ve sürgün yolu; D15@Seçmedin: sürgün yolu silinir
  //   ara: D15@Sürgünü yol belirir; D15@ölümü ışık kısılır
  plan('P048', (ctx, st) => {
    const t = st.t, tS = w('D15', 'sürgünü'), tSe = w('D15', 'seçmedin'), tO = w('D15', 'ölümü');
    S2.cam(ctx, st, [960, 520, 1.08], [960, 530, 1.16]);
    nightGlaze(ctx, { x: 960, y: 520, r: 1200, cool: 'rgba(40,52,78,.24)' });
    // duvarda kapıdan düşen sıcak ışık lekesi (eğik dörtgen): gölge oyununun perdesi
    const fl = .85 + .07 * Math.sin(t * 6.1) + .04 * Math.sin(t * 13.3) - .25 * r(t, tO - .2, tO + .8);
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = `rgba(214,140,84,${(.34 * fl).toFixed(3)})`;
    ctx.beginPath(); ctx.moveTo(240, 180); ctx.lineTo(1640, 120); ctx.lineTo(1760, 880); ctx.lineTo(180, 900); ctx.closePath(); ctx.fill(); ctx.restore();
    ctx.strokeStyle = 'rgba(201,112,63,.12)'; ctx.lineWidth = 2; for (let k = 0; k < 7; k++) { const y = 140 + k * 120; ctx.beginPath(); ctx.moveTo(-400, y); ctx.lineTo(2400, y); ctx.stroke(); }
    const sh = 'rgba(10,7,6,.88)';
    ctx.fillStyle = sh;
    // zemin çizgisi (gölge)
    ctx.fillRect(200, 760, 1560, 14);
    // kürsü (bema): basamaklı taş, üstünde ayakta Sokrates'in gölgesi (kel baş, sakal; kollar aşağıda)
    ctx.beginPath(); ctx.moveTo(380, 760); ctx.lineTo(380, 690); ctx.lineTo(430, 690); ctx.lineTo(430, 640); ctx.lineTo(620, 640); ctx.lineTo(620, 690); ctx.lineTo(670, 690); ctx.lineTo(670, 760); ctx.closePath(); ctx.fill();
    { const L2 = layer('s2sh'); L2.setTransform(ctx.getTransform()); figure(L2, S2.standing({ x: 525, s: 3.4, dir: 1, lk: LK_SOK, seed: 3, floor: 640, p: { neck: .02, head: .04, shN: .05, elN: .25 }, sleeve: false }));
      L2.setTransform(1, 0, 0, 1, 0, 0); L2.globalCompositeOperation = 'source-in'; L2.fillStyle = sh; L2.fillRect(0, 0, CW, CH); L2.globalCompositeOperation = 'source-over';
      ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(LY.s2sh, 0, 0); ctx.restore(); }
    // yargıçlar: düzensiz yükseklikte birkaç baş ve omuz (sıra değil; eğilen dizi yok)
    for (const [x, y, s] of [[740, 742, 1], [800, 728, .9], [868, 748, 1.08], [930, 730, .94], [1000, 744, 1.02]]) { ctx.beginPath(); ctx.ellipse(x, y - 40 * s, 15 * s, 17 * s, 0, 0, TAU); ctx.fill(); ctx.beginPath(); ctx.moveTo(x - 30 * s, y + 18); ctx.quadraticCurveTo(x - 26 * s, y - 22 * s, x, y - 22 * s); ctx.quadraticCurveTo(x + 26 * s, y - 22 * s, x + 30 * s, y + 18); ctx.closePath(); ctx.fill(); }
    // sürgün yolu: kürsünün ardından uzak tepelere kıvrılır; 'Sürgünü'de belirir, 'Seçmedin'de uzak ucundan silinir
    const on = r(t, tS - .2, tS + .8), off = r(t, tSe - .15, tSe + 1.2, E.in2);
    if (on > 0 && off < 1) {
      ctx.save(); ctx.globalAlpha *= on;
      ctx.beginPath(); ctx.moveTo(1080, 760); ctx.lineTo(1700, 760); ctx.lineTo(1700, 520); ctx.lineTo(1600, 470); ctx.lineTo(1480, 520); ctx.lineTo(1380, 480); ctx.lineTo(1260, 560); ctx.lineTo(1080, 620); ctx.closePath(); ctx.fill(); // tepeler
      const road = [[1100, 760], [1250, 730], [1300, 690], [1420, 650], [1460, 610], [1560, 560]];
      const keep = 1 - off; ctx.save(); ctx.beginPath(); ctx.rect(1060, 300, 40 + 500 * keep, 600); ctx.clip();
      ctx.strokeStyle = 'rgba(214,140,84,.8)'; ctx.lineWidth = 16; ctx.lineCap = 'round'; ctx.beginPath(); spline(ctx, road, false, .8); ctx.stroke();
      ctx.restore(); ctx.restore();
    }
  });
  // P049 · ayrıntı · D16 · Kapı aralığındaki ışık daralır; D16@insanlar: ışık tek çizgiye iner
  //   ara: D16@ölürsen aralık bir adım daralır; D16@Ama aralığın önünden bir gölge geçer
  plan('P049', (ctx, st) => {
    const t = st.t, tO = w('D16', 'ölürsen'), tA = w('D16', 'ama'), tI = w('D16', 'insanlar');
    S2.cam(ctx, st, [940, 600, 2.3], [930, 610, 2.45]);
    const gap = lerp(.42, .27, r(t, tO - .2, tO + .7)) * (1 - .9 * r(t, tA + .6, tI - .2, E.sine)) * (1 - r(t, tI - .1, tI + .6)) + .012;
    const pass = r(t, tA - .1, tA + .9, E.lin);
    const D = doorWall(ctx, t, gap, { flick: .3 * Math.sin(pass * PI) });
    if (pass > 0 && pass < 1) { ctx.fillStyle = `rgba(8,6,6,${(.85 * Math.sin(pass * PI)).toFixed(3)})`; ctx.fillRect(D.X + D.Wd - D.gw - 2, D.top, D.gw + 4, FL - D.top); }
    motesN(ctx, t, 18, 91, D.X + D.Wd - D.gw / 2, 600, Math.max(6, D.gw / 2), 260, .45, '255,214,160');
  });
})();
