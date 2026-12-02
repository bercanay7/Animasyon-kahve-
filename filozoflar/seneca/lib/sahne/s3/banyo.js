// BANYO seti, SAHİP-3: P053, P054, P056, P057, P060, P061. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Fresk yardımcıları: SEN.* (lib/sen.js).
// Bu dosya s3 dosyalarının ilki (film.html sırası): SAHİP-3'ün ortak yardımcıları burada, tek önekli nesnede: window.s3_ortak.
// Öteki s3 dosyaları ona çizim anında (geç) erişir; yükleme sırasına bağlı değil.
// ÖLÜM GECESİ: yara, kan, bıçak, kesme hareketi yok. Yöntem yalnız anlatımda (F10). Görüntüde buhar, gölge, kandil, el.
'use strict';
(() => {
  const F = SEN.FR, O = (window.s3_ortak = {});
  // ── poz kısayolu: ölüm ve bedel sahnelerinde herkesin ağzı düz ──
  O.STY_PB = { ...SEN.STY_FR, red: '#4A3326' };
  O.STY_PB_PALE = { ...SEN.STY_FR_PALE, red: '#4A3326' };
  O.flat = (p = {}) => ({ handN: 'flat', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true, ...p });
  // ── miğfer tepeliği: motorun tepeliğindeki ışınsal kazıma çizgileri küçük boyda "ışın/taç/hale" okunuyordu (başkan, 3 Aralık).
  //    Aynı yayın üstüne tek parça, dolu, kıvrık sorguç basılır (kazımasız). J, M: figürün eklemleri; hs: baş ölçeği.
  O.plume = (ctx, J, M, hs = 1) => {
    const P = q => headPt(ctx, J, M, q, hs);
    const pts = [[4.8, -16.4], [2.0, -19.6], [-2.4, -20.8], [-7.0, -19.6], [-10.6, -16.1], [-12.0, -11.4], [-12.4, -7.2], [-10.4, -7.6], [-9.7, -11.4], [-8.0, -14.6], [-5.0, -16.6], [-1.4, -17.0], [2.2, -16.2]].map(P);
    ctx.save(); ctx.beginPath(); spline(ctx, pts, true, .9); ctx.fillStyle = '#4E1A12'; ctx.fill(); ctx.lineWidth = Math.max(1.2, len(sub(P([0, 0]), P([1, 0]))) * .35); ctx.strokeStyle = '#1A0E08'; ctx.stroke(); ctx.restore();
  };
  // ── kandil (pişmiş toprak, emzikli). k: alev 0..1 (söner), smoke: sönünce ince duman 0..1 ──
  O.lamp = (ctx, x, y, s, t, k = 1, o = {}) => {
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    ctx.fillStyle = 'rgba(40,24,14,.30)'; ctx.beginPath(); ctx.ellipse(4, 4, 34, 6, 0, 0, TAU); ctx.fill();
    ctx.fillStyle = '#8A5A3A'; ctx.beginPath(); ctx.ellipse(-4, -8, 26, 10, 0, 0, TAU); ctx.fill();
    ctx.fillStyle = '#6E4428'; ctx.beginPath(); ctx.ellipse(-4, -12, 12, 4, 0, 0, TAU); ctx.fill();
    ctx.fillStyle = '#8A5A3A'; ctx.beginPath(); ctx.moveTo(14, -14); ctx.lineTo(34, -12); ctx.quadraticCurveTo(38, -8, 33, -5); ctx.lineTo(14, -3); ctx.fill();
    ctx.strokeStyle = '#3A2414'; ctx.lineWidth = 1.6; ctx.beginPath(); ctx.ellipse(-4, -8, 26, 10, 0, 0, TAU); ctx.stroke();
    const fh = (18 + Math.sin(t * 11) * 2.5 + Math.sin(t * 6.7) * 2) * k, lean = (o.lean || 0);
    if (k > .02) {
      ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, 34 + lean * 8, -14 - fh * .6, (60 + 140 * k) * (o.gR || 1), `rgba(255,190,110,${(.24 * k).toFixed(3)})`); ctx.restore();
      ctx.fillStyle = '#F6C66E'; ctx.beginPath(); ctx.moveTo(31, -12); ctx.quadraticCurveTo(38 + lean * 6, -12 - fh * .6, 34 + lean * 14, -12 - fh); ctx.quadraticCurveTo(28 + lean * 6, -12 - fh * .5, 31, -12); ctx.fill();
      ctx.fillStyle = '#FFE6A8'; ctx.beginPath(); ctx.ellipse(33 + lean * 3, -15 - fh * .2, 2.2 * k + .6, 4 * k + .8, lean * .3, 0, TAU); ctx.fill();
    }
    if (o.smoke > 0) { ctx.strokeStyle = `rgba(90,80,70,${(.45 * o.smoke).toFixed(3)})`; ctx.lineWidth = 2.2; ctx.lineCap = 'round'; ctx.beginPath();
      for (let i = 0; i < 18; i++) { const yy = -14 - i * 5 * (.4 + .6 * o.smoke), xx = 33 + Math.sin(t * 1.6 - i * .5) * (1 + i * .5); i ? ctx.lineTo(xx, yy) : ctx.moveTo(xx, yy); } ctx.stroke(); }
    ctx.restore();
  };
  // ── kâse: düz, mat pişmiş toprak; ayaksız, kulpsuz (kupa/kutsal kâse okunmasın). Elips ağız, koyu iç, kenar kalınlığı; parlama ve hale yok ──
  // (x, y): dibin ortası; w: ağız genişliği; o: {view (ağız yassılığı), rot, a, warm (0..1: ışık vurur, renk ısınır; ışık halesi değil)}
  O.cup = (ctx, x, y, w, o = {}) => {
    const k = w / 200, v = o.view ?? .3, ry = 100 * v, my = -86, wm = o.warm || 0;
    const body = mixCol('#A9603A', '#C27445', wm), low = mixCol('#8C4C2C', '#A65A34', wm), rim = mixCol('#BC7449', '#D48A58', wm);
    ctx.save(); ctx.translate(x, y); if (o.rot) ctx.rotate(o.rot); ctx.scale(k, k); ctx.globalAlpha *= o.a ?? 1; ctx.lineJoin = 'round';
    const ln = Math.max(2.4, 2.4 / k);
    const bowl = () => { ctx.beginPath(); ctx.moveTo(-100, my); ctx.bezierCurveTo(-98, my + 60, -60, -4, -34, 0); ctx.lineTo(34, 0); ctx.bezierCurveTo(60, -4, 98, my + 60, 100, my); ctx.ellipse(0, my, 100, ry, 0, 0, PI, false); ctx.closePath(); };
    bowl(); ctx.fillStyle = body; ctx.fill();
    ctx.save(); bowl(); ctx.clip(); ctx.fillStyle = low; ctx.beginPath(); ctx.ellipse(10, -8, 110, 40, 0, 0, TAU); ctx.fill(); ctx.restore();
    bowl(); ctx.strokeStyle = '#1C0E08'; ctx.lineWidth = ln; ctx.stroke();
    ctx.fillStyle = rim; ctx.beginPath(); ctx.ellipse(0, my, 100, ry, 0, 0, TAU); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#2A170E'; ctx.beginPath(); ctx.ellipse(0, my + ry * .04, 88, ry * .8, 0, 0, TAU); ctx.fill();
    ctx.fillStyle = '#3A2214'; ctx.beginPath(); ctx.ellipse(0, my - ry * .25, 84, ry * .5, 0, PI, TAU); ctx.fill();
    ctx.restore();
  };
  // ── duvar ve zemin (banyo: yeşil ve okra panolar; kırmızı pano yok: kola, sargıya yakın kırmızı leke okunmasın) ──
  O.B_DADO = 640; O.B_FL = 740;
  O.wallB = (ctx, key = 'S3B') => SEN.frescoWall(ctx, key, { dado: O.B_DADO, base: O.B_FL, top: 110, phase: -40, mod: [['green', 420], ['vista', 120], ['ochre', 300], ['vista', 120]] });
  O.floor = (ctx, y0, seed = 6) => {
    SEN.brushRect(ctx, -400, y0, 2800, 900, F.floor, seed, { dens: .4 });
    const r = rng(seed); ctx.fillStyle = 'rgba(150,120,80,.16)'; for (let i = 0; i < 700; i++) ctx.fillRect(-300 + r() * 2600, y0 + 4 + r() * 600, 5, 5);
    ctx.strokeStyle = 'rgba(44,37,32,.55)'; ctx.lineWidth = 3; for (const yy of [y0 + 24, y0 + 36]) { ctx.beginPath(); ctx.moveTo(-400, yy); ctx.lineTo(2400, yy); ctx.stroke(); }
  };
  // ── yatan figür (sırtüstü, yastığa yaslı; baş solda, dir 1): göğüs yukarıda. o: {up (baş kalkar), arm: [hNx, hNy] el hedefi} ──
  O.lying = (f0, o = {}) => ({ ...f0, lk: { ...f0.lk, garment: 'short', khiton: { col: f0.lk.robeCol || '#3A2A22', edge: 1.1 }, himation: false },
    p: O.flat({ torso: -1.05 + (o.sit || 0), neck: .55 + (o.up || 0), head: .25 + (o.nod || 0), hipN: 1.95, knN: 1.15, hipF: 1.62, knF: .1, ankN: -.2, ankF: .3, ...(o.p || {}) }) });
  // örtü: göğüsten dizin altına (baştan ayağa değil: kefen okunmasın). Baş, kol ve ayaklar dışarıda.
  O.blanket = (ctx, f, col = '#55603F', o = {}) => {
    const { J, M } = joints(ctx, f), L = q => jointPt(ctx, M, q), T = J.T, tq = q => L(rot(q, T));
    const kn = L(J.LN.knee), kf = L(J.LF.knee), aN = L(J.LN.ank), aF = L(J.LF.ank), u = f.s;
    const sN = lerp2(kn, aN, .42), sF = lerp2(kf, aF, .55);
    const pts = [tq([-7.5, -20.5]), tq([8.5, -20]), tq([9.5, -8]), [kn[0] - 2 * u, kn[1] - 3.2 * u], [kn[0] + 2.4 * u, kn[1] - 2.2 * u], [sN[0] + 3 * u, sN[1] - 1.5 * u], [sN[0] + 3.6 * u, sN[1] + 4 * u], [sF[0] + 3 * u, sF[1] + 2.5 * u], [sF[0] - 1, sF[1] + 5 * u], [lerp(kf[0], L(J.hip)[0], .5), L(J.hip)[1] + 6 * u], tq([-9, 4]), tq([-9, -10])];
    ctx.save(); ctx.beginPath(); spline(ctx, pts, true, .7); ctx.fillStyle = col; ctx.fill(); ctx.lineWidth = Math.max(2, .35 * u); ctx.strokeStyle = '#120C09'; ctx.stroke(); ctx.clip();
    ctx.strokeStyle = SEN.STY_FR.cut; ctx.globalAlpha *= .7; ctx.lineWidth = Math.max(1.2, .2 * u); ctx.lineCap = 'round';
    for (let i = 0; i < 6; i++) { const a = lerp2(tq([6, -18]), tq([-6, 2]), i / 6), b = lerp2([kn[0], kn[1] - 2 * u], [sF[0], sF[1] + 3 * u], i / 6), m = lerp2(a, b, .5); ctx.beginPath(); ctx.moveTo(...a); ctx.quadraticCurveTo(m[0] + (i % 2 ? 1 : -1) * u, m[1] + u, ...b); ctx.stroke(); }
    ctx.restore();
  };
  // figürün tek kolu örtünün üstüne (kol dışarıda): figür ayrı katmana çizilir, kolun çevresi maskelenir
  O.armOver = (ctx, f, side = 'N', wU = 8.5) => {
    const T = ctx.getTransform(), lx = layer('s3arm'); lx.setTransform(T); figure(lx, f);
    const { J, M } = joints(ctx, f), A = J['A' + side], sh = jointPt(ctx, M, lerp2(J.shoulder, A.elb, .3)), el = jointPt(ctx, M, A.elb), wr = jointPt(ctx, M, A.wr), hd = jointPt(ctx, M, add(A.wr, scl([Math.sin(A.haA), Math.cos(A.haA)], 8)));
    lx.globalCompositeOperation = 'destination-in'; lx.lineCap = 'round'; lx.lineJoin = 'round'; lx.lineWidth = wU * f.s; lx.strokeStyle = '#000';
    lx.beginPath(); lx.moveTo(...sh); lx.lineTo(...el); lx.lineTo(...wr); lx.lineTo(...hd); lx.stroke();
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(LY.s3arm, 0, 0); ctx.restore();
  };
  // gölge figür (duvara çarpma ile; SEN.castShadow gibi ama yumuşaklık ve renk ayarlı). still: gölge kıpırdamaz
  O.shadow = (ctx, f, o = {}) => {
    const T = ctx.getTransform(), lx = layer('s3sh'); lx.setTransform(T);
    for (const g of [].concat(f)) figure(lx, { ...g, still: o.still ?? g.still, contour: false, cutW: .001 }); // dizi: birden çok gölge tek katmanda (tek bulanıklık)
    if (o.extra) o.extra(lx);
    lx.globalCompositeOperation = 'source-in'; lx.setTransform(1, 0, 0, 1, 0, 0); lx.fillStyle = o.col || '#3A1A0E'; lx.fillRect(0, 0, CW, CH);
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalCompositeOperation = o.op || 'multiply'; ctx.globalAlpha = o.a ?? .5;
    if (o.blur) ctx.filter = `blur(${o.blur * RS}px)`;
    ctx.drawImage(LY.s3sh, 0, 0); ctx.restore();
  };
  // ön plan: odak dışı koyu siluet (omuz üstünden ters açı)
  O.blurFig = (ctx, f, o = {}) => O.shadow(ctx, f, { col: o.col || '#1E140E', op: 'source-over', a: o.a ?? .96, blur: o.blur ?? 5 });
  // yürüyen figür: düz zeminde walkScene (ayak kaymaz); stand 0..1 durur
  O.walk = (ctx, x, y, s, t, dir, o = {}) => walkScene(ctx, null, x, s, t, dir, { ground: groundOf(() => y), noCam: true, sty: SEN.STY_FR, stripe: 0, ...o, p: { mouthFlat: true, handN: 'flat', handF: 'flat', ...(o.p || {}) } });
  // çerçeveli pano (pinaks): kırmızı-krem çerçeve; draw(ctx) panonun içini çizer (klipli)
  O.panel = (ctx, x, y, w, h, draw, o = {}) => {
    ctx.save(); ctx.fillStyle = 'rgba(40,20,10,.22)'; ctx.fillRect(x + 8, y + 10, w, h); ctx.restore();
    ctx.save(); ctx.beginPath(); ctx.rect(x, y, w, h); ctx.clip(); draw(ctx); ctx.restore();
    SEN.frameLines(ctx, x, y, w, h, 0, o.frame || F.blackL, o.lw || 5, 31); SEN.frameLines(ctx, x, y, w, h, -9, o.outer || F.cream, 3, 37);
  };
  // anı panosu: bir sahneyi katmana çizer, sepya ve soluk olarak dikdörtgene yerleştirir (sahne kendi kamerasını kurar: baseT)
  O.memory = (ctx, x, y, w, h, draw, o = {}) => {
    const lx = layer('s3mem'); draw(lx);
    if (o.sepia !== false) { lx.setTransform(1, 0, 0, 1, 0, 0); lx.globalCompositeOperation = 'color'; lx.fillStyle = o.tone || '#9A7650'; lx.fillRect(0, 0, CW, CH); lx.globalCompositeOperation = 'source-over'; }
    ctx.save(); ctx.globalAlpha *= o.a ?? 1; ctx.drawImage(LY.s3mem, 0, 0, CW, CH, x, y, w, h); ctx.restore();
  };

  // ── Seneca ve Paulina'nın gölgeleri (P053) ──
  const SEN_SH = (x, y, s) => ({ x, y, s, dir: 1, lk: SEN.LK_SEN, still: true, extra: SEN.drape(SEN.LK_SEN.himCol), p: O.flat({ torso: .05, neck: .1, head: .12 }) });

  // P053 · ayrıntı · F10 · Kandil ve gölge: iki gölge duvarda yan yana; buhar başlar
  //   F10@damarlarını: kandil söner gibi kısılır; gölgeler kıpırdamaz
  //   Yöntem yalnız anlatımda. Görüntüde: kandil, iki oturan gölge (elleri kucakta, ellerinde bir şey yok), buhar. Yara, kan, bıçak yok.
  plan('P053', (ctx, st) => {
    const t = st.t, tD = PE('P053', 0), dim = ramp(t, tD - .1, tD + 1.4, E.io2);
    baseT(ctx); camAt(ctx, lerp(760, 790, E.sine(st.p)), lerp(560, 570, E.sine(st.p)), lerp(1.5, 1.58, E.sine(st.p)));
    O.wallB(ctx, 'S3B'); O.floor(ctx, O.B_FL);
    // iki gölge: oturur, yan yana, aynı yöne (sağa) bakar; omuzlar arası küçük boşluk; kollar kucakta
    const sh = (x, lk, sd, s) => {
      const f = { x, y: 560, s, dir: 1, lk, seed: sd, still: true, extra: SEN.drape(lk.himCol), p: O.flat({ torso: .04, neck: .14, head: .1, hipN: 1.5, knN: 1.5, hipF: 1.45, knF: 1.45 }) };
      const { J, M } = joints(ctx, f), th = jointPt(ctx, M, lerp2(J.hip, J.LN.knee, .6)); f.ik = { hN: [th[0] + 4, th[1] - 10], hF: [th[0] - 14, th[1] - 6] };
      return f;
    };
    const lampK = lerp(1, .32, dim), shA = lerp(.5, .3, dim);
    O.shadow(ctx, sh(720, SEN.LK_PAU, 71, 6.4), { a: shA, blur: 3, col: '#2E140A' });
    O.shadow(ctx, sh(1000, SEN.LK_SEN, 72, 7.0), { a: shA, blur: 3, col: '#2E140A' });
    // ışığın kısılması duvarda: odanın tamamı kararır (kandilden uzak köşeler daha çok)
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); const g = ctx.createRadialGradient(CW * .22, CH * .8, 50 * RS, CW * .22, CH * .8, CW * .9);
    g.addColorStop(0, `rgba(30,16,8,${(.08 * dim).toFixed(3)})`); g.addColorStop(1, `rgba(20,10,6,${(.08 + .42 * dim).toFixed(3)})`); ctx.fillStyle = g; ctx.fillRect(0, 0, CW, CH); ctx.restore();
    // ön planda kandil (duvar dibindeki sekide); buhar sağ alttan başlar
    SEN.brushRect(ctx, 240, 790, 520, 46, '#6A5440', 541, { strokes: false });
    O.lamp(ctx, 430, 800, 3.4, t, lampK, { gR: 1.2 });
    steam(ctx, t, 1100, 1700, 300, 980, lerp(.25, .8, ramp(t, st.at, st.end, E.sine)), 53);
  });

  // P054 · orta · F11 · Seneca yatar, Paulina'yı kapıya yönlendirir; köleler Paulina'yı öteki odaya götürür
  //   F11@gecikiyor: Seneca'nın eli yavaşça kalkar (dirsek bükük, omuz altında: selam değil)
  //   F11@odaya: kapı kapanır
  //   Yatan beden: örtü göğüste, kol dışarıda (uyku aynası); baş, kol ve ayaklar açık. Paulina başı eğik yürür.
  const DOOR = { x: 1470, y0: 330, w: 190 };
  plan('P054', (ctx, st) => {
    const t = st.t, tG = PE('P054', 0), tO = PE('P054', 1), tW = Wd('F11', 'acısını'), tK = Wd('F11', 'korkuyor');
    baseT(ctx); camAt(ctx, lerp(1000, 1040, E.sine(st.p)), lerp(600, 590, E.sine(st.p)), lerp(1.0, 1.05, E.sine(st.p)));
    // arka plan ayrı katmanda (kapının sağındaki duvar yürüyenlerin önüne yeniden basılır: kapıdan geçerler)
    const T0 = ctx.getTransform(), bx = layer('s3bg'); bx.setTransform(T0);
    O.wallB(bx, 'S3B'); O.floor(bx, O.B_FL);
    SEN.door(bx, DOOR.x, DOOR.y0, O.B_FL, DOOR.w, 1 - ramp(t, tO - .5, tO + .5, E.io2));
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(LY.s3bg, 0, 0); ctx.restore();
    // Paulina ve iki köle: 'acısını'da kapıya yürümeye başlar, 'odaya'dan önce kapıdan geçer; Paulina'nın başı eğik
    const go = ramp(t, tW + .1, tO - .55, E.lin), stand = 1 - ramp(t, tW - .2, tW + .2, E.io2), s = 4.5, y = 790;
    const grp = [[1240, SEN.LK_DO2, 91, .0], [1120, SEN.LK_PAU, 92, .08], [1000, SEN.LK_DO1, 93, .16]];
    for (const [x0, lk, sd, lag] of grp) {
      const x = x0 + 780 * E.io2(clamp((go - lag) / (1 - lag))), fem = lk === SEN.LK_PAU;
      const lk2 = fem ? lk : { ...lk, garment: 'short', khiton: { col: '#4A4034', edge: 1.1 }, himation: false };
      O.walk(ctx, x, y, s * (fem ? .94 : 1), t, 1, { lk: lk2, seed: sd, stand, p: fem ? { neck: .28, head: .14 } : { neck: .12, head: .05 } });
    }
    // kapının sağındaki duvar (pervaz dahil) yürüyenlerin önünde: kapıdan geçip öteki odaya girerler
    { const p0 = T0.transformPoint(new DOMPoint(DOOR.x + DOOR.w + 2, 0)).x; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.beginPath(); ctx.rect(p0, 0, CW - p0, T0.transformPoint(new DOMPoint(0, O.B_FL + 70)).y); ctx.clip(); ctx.drawImage(LY.s3bg, 0, 0); ctx.restore(); }
    // yatak (ön planda) ve Seneca
    SEN.couch(ctx, 180, 900, 960, { dx: 70, dy: -44, leg: 96, pillow: 230 });
    const fS = O.lying({ x: 430, y: 905, s: 6.6, dir: 1, sty: SEN.STY_FR, lk: SEN.LK_SEN, seed: 72, idle: .4 }, { up: .1 * ramp(t, tG - .3, tG + 1, E.io2) });
    const { J, M } = joints(ctx, fS), sh = jointPt(ctx, M, J.shoulder), hu = ramp(t, tG - .1, tG + 1.6, E.io3) * (1 - ramp(t, tO + .2, tO + 1.4, E.io2));
    fS.ik = { hF: [sh[0] + 60, sh[1] + 70], hN: lerp2([sh[0] + 90, sh[1] + 96], [sh[0] + 140, sh[1] + 20], hu) };
    figure(ctx, fS); O.blanket(ctx, fS, '#4E5A3C'); O.armOver(ctx, fS, 'N');
    steam(ctx, t, 100, 1000, 420, 1000, .35, 54);
  });

  // P056 · geniş · F13 · Öteki oda: haberci koşarak gelir; köleler Paulina'nın yanında
  //   F13@ölmeyecek: haberci durur. Ara (eylemsiz 7 sn): 'Nedeni'nde ayaktaki köle habercive döner; 'zalimliğinin'de haberci tableti indirir;
  //   'hocasını'nda kamera duvardaki panoya kayar. F13@söylemişti: kısa geri dönüş panosu (tahttaki Neron'un gölgesi ve karşısında Seneca; dokunma yok).
  const MEM = { x: 1330, y: 170, w: 330, h: 380 };
  // geri dönüş panosu (izleyici okuması: sarılma panosunda el boyuna gidiyor, "boğma" okunuyordu → değiştirildi):
  // "hocasını bırakmadığı gün": tahtta oturan Neron'un gölgesi, karşısında ayakta Seneca, başı eğik; aralarında boşluk, dokunma yok.
  const embrace = (ctx, t, lit) => {
    ctx.fillStyle = mixCol('#C9B48E', '#E6D6B4', lit); ctx.fillRect(MEM.x - 10, MEM.y - 10, MEM.w + 20, MEM.h + 20);
    const yb = MEM.y + MEM.h - 28, s = 3.2;
    ctx.fillStyle = F.floor; ctx.fillRect(MEM.x, yb, MEM.w, 40);
    const fN = { x: MEM.x + 235, y: yb - 22 * s, s, dir: -1, lk: SEN.LK_NER_A, still: true, p: O.flat({ torso: .04, neck: .04, head: .02, hipN: 1.5, knN: 1.5, hipF: 1.45, knF: 1.45 }) };
    { const { J, M } = joints(ctx, fN), th = jointPt(ctx, M, lerp2(J.hip, J.LN.knee, .7)); fN.ik = { hN: [th[0] - 6, th[1] - 10], hF: [th[0] + 12, th[1] - 8] }; }
    O.shadow(ctx, fN, { a: .55, blur: 2, col: '#2A0E08', extra: x => { x.fillStyle = '#000'; x.fillRect(MEM.x + 200, yb - 22 * s, 90, 12); x.fillRect(MEM.x + 278, yb - 130, 12, 130); } });
    const fS = { x: MEM.x + 95, y: yb - 48 * s + 4, s, dir: 1, sty: SEN.STY_FR, lk: SEN.LK_SEN, seed: 7, idle: .2, p: O.flat({ torso: .04, neck: .22, head: .14 }), ik: { fN: [MEM.x + 104, yb - 3, 0], fF: [MEM.x + 84, yb - 3, 0] } };
    { const { J, M } = joints(ctx, fS), hip = jointPt(ctx, M, J.hip); fS.ik.hN = [hip[0] + 10, hip[1] + 30]; fS.ik.hF = [hip[0] - 6, hip[1] + 32]; }
    figure(ctx, fS);
    ctx.fillStyle = `rgba(150,120,80,${(.35 - .2 * lit).toFixed(3)})`; ctx.fillRect(MEM.x - 10, MEM.y - 10, MEM.w + 20, MEM.h + 20);
  };
  plan('P056', (ctx, st) => {
    const t = st.t, tStop = PE('P056', 0), tM = PE('P056', 1), tN = Wd('F13', 'nedeni'), tZ = Wd('F13', 'zalimliğinin'), tH = Wd('F13', 'hocasını', 0);
    const pan = ramp(t, tH - .2, tM + .9, E.io2);
    baseT(ctx); camAt(ctx, lerp(lerp(900, 940, E.sine(st.p)), 1420, pan), lerp(560, 450, pan), lerp(1.0, 1.5, pan));
    O.wallB(ctx, 'S3B2'); O.floor(ctx, O.B_FL, 8);
    // geri dönüş panosu (duvarın vistasının üstünde asılı pinaks)
    O.panel(ctx, MEM.x, MEM.y, MEM.w, MEM.h, c => embrace(c, t, ramp(t, tM - .8, tM + .4, E.io2)));
    // sağda kandil ayağı (yatay çubuksuz)
    SEN.lampStand(ctx, 1780, 900, 300, t, 1.1);
    // Paulina sedirde yatar (örtü göğüste, kol dışarıda); köleler yanında: biri sedirin ucunda oturur, biri ayakta
    SEN.couch(ctx, 620, 1460, 900, { dx: 60, dy: -40, leg: 90, pillow: 680 });
    const fP = O.lying({ x: 860, y: 850, s: 5.6, dir: 1, sty: O.STY_PB, lk: SEN.LK_PAU, seed: 92, idle: .3, extra: SEN.drape('#5B5240') }, { sit: .5, up: -.1, p: { blink: .5 } }); // yaşıyor: yarı yaslı, gözler yarı açık (başkan: taşta beden okunmasın)
    { const { J, M } = joints(ctx, fP), sh = jointPt(ctx, M, J.shoulder); fP.ik = { hF: [sh[0] + 50, sh[1] + 40], hN: [sh[0] + 120, sh[1] + 64] }; }
    figure(ctx, fP); O.blanket(ctx, fP, '#5B5240'); O.armOver(ctx, fP, 'N');
    const turn = ramp(t, tN - .1, tN + .6, E.io2);
    const fK1 = { x: 1420, y: 838, s: 5.4, dir: -1, sty: SEN.STY_FR, lk: { ...SEN.LK_DO2, garment: 'short', khiton: { col: '#4A4034', edge: 1.1 }, himation: false }, seed: 93, idle: .5,
      p: O.flat({ torso: .1, neck: .22 - .3 * turn, head: .1 - .1 * turn, hipN: 1.55, knN: 1.6, hipF: 1.5, knF: 1.5 }) };
    { const { J, M } = joints(ctx, fK1), th = jointPt(ctx, M, lerp2(J.hip, J.LN.knee, .6)); fK1.ik = { hN: [th[0] - 20, th[1] - 12], hF: [th[0] + 6, th[1] - 8] }; }
    figure(ctx, fK1);
    // haberci: soldan koşar (walkScene, uzun adım, öne eğik), 'ölmeyecek'te durur; elinde kapalı tablet (omuz altında, dirsek bükük)
    const run = ramp(t, st.at, tStop, E.out2), stand = ramp(t, tStop - .35, tStop + .25, E.io2), low = ramp(t, tZ - .1, tZ + .8, E.io2);
    const xm = lerp(-120, 420, run); let hand = null, mJ = null;
    O.walk(ctx, xm, 860, 5.4, t, 1, { lk: SEN.LK_CEN, seed: 94, stand, stride: 44, lean: lerp(.22, .03, stand), p: { handN: 'fist', shN: lerp(.3, .25 + .35 * (1 - low), stand), elN: lerp(.6, 1.35 - .5 * low, stand) },
      onJoints: (J, M) => { hand = jointPt(ctx, M, J.AN.wr); mJ = [J, M]; } });
    if (mJ) O.plume(ctx, mJ[0], mJ[1]);
    if (hand) { ctx.fillStyle = '#9C7A52'; ctx.strokeStyle = F.black; ctx.lineWidth = 2; ctx.beginPath(); ctx.rect(hand[0] - 10, hand[1] - 26, 34, 24); ctx.fill(); ctx.stroke(); ctx.beginPath(); ctx.moveTo(hand[0] - 10, hand[1] - 14); ctx.lineTo(hand[0] + 24, hand[1] - 14); ctx.stroke(); }
  });

  // P057 · yakın (başkanın tam boy kararı: sırtüstü yatan + bilek yakın planı 'taşta beden' ve yöntem okunuyordu; orta kadraja yakın yeniden çizildi) · F14 · Paulina'nın kolları sargıyla bağlanır
  //   Paulina sedirde YARI OTURUR (yaşıyor, kurtarılıyor): arkasında bir kadın köle omzundan destekler (el omzun üstünde); başı yana eğik, gözleri yarı açık.
  //   Önde ikinci köle taburede, iki eliyle keten renkli bezi ÖN KOLA dolar (yandan; bilek öne çıkarılmaz). Kırmızı yok.
  //   F14@sargıyla: bez dolanır (bant bant). F14@kendinde: Paulina'nın parmakları kıpırdar, başı hafifçe kalkar.
  plan('P057', (ctx, st) => {
    const t = st.t, tS = PE('P057', 0), tK = PE('P057', 1), tB = Wd('F14', 'bağlıyor', 0, true);
    baseT(ctx); camAt(ctx, lerp(900, 930, E.sine(st.p)), lerp(640, 630, E.sine(st.p)), lerp(1.4, 1.45, E.sine(st.p)));
    O.wallB(ctx, 'S3B2'); O.floor(ctx, O.B_FL, 8);
    SEN.lampStand(ctx, 1500, 900, 300, t, 1.0);
    const tw = ramp(t, tK - .05, tK + .25, E.lin) * (1 - ramp(t, tK + .8, tK + 1.2, E.lin)), wake = ramp(t, tK, tK + 1, E.io2);
    // köle kadın 1: Paulina'nın arkasında diz çöker gibi alçak durur, sağa bakar; eli Paulina'nın omzunun üstünde
    const FK = 965, s1 = 5.4; // köleler sedirin arkasında (ayakları sedirin gövdesinin arkasında kalır)
    const fK1 = { x: 560, y: FK - 48 * s1 + 4, s: s1, dir: 1, sty: SEN.STY_FR, lk: { ...SEN.LK_PAU, robeCol: '#4A4A3A', himCol: '#6A5A44' }, seed: 571, idle: .4,
      p: O.flat({ torso: .3, neck: .22, head: .12 }), ik: { fN: [572, FK - 3, 0], fF: [548, FK - 3, 0] } };
    // Paulina: yarı oturur (gövde geriye yaslı, göğüs yukarıda), bacaklar sedir boyunca; başı yana eğik, gözler yarı açık
    const fP = O.lying({ x: 800, y: 905, s: 6.4, dir: 1, sty: O.STY_PB, lk: SEN.LK_PAU, seed: 572, idle: .4, extra: SEN.drape('#55603F') }, { sit: .8, up: -.05 - .1 * wake, nod: .1 - .08 * wake, p: { hipN: 1.6, knN: .15, hipF: 1.52, knF: .05, ankN: -.1, ankF: 0, blink: .55 - .3 * wake, wrN: .2 + Math.sin((t - tK) * 20) * .14 * tw, handN: tw > .3 ? 'open' : 'flat' } });
    const P = joints(ctx, fP), shP = jointPt(ctx, P.M, P.J.shoulder), hipP = jointPt(ctx, P.M, P.J.hip);
    fP.ik = { hN: [shP[0] + 105, shP[1] + 55], hF: [hipP[0] + 40, hipP[1] - 10] }; // ön kol kucakta, dirsek bükük (öne uzanan düz kol yok)
    { const shT = jointPt(ctx, P.M, add(P.J.shoulder, [-4.5, 7.5])), k = joints(ctx, fK1), sh1 = jointPt(ctx, k.M, k.J.shoulder); // el kürek kemiğinde/omuz arkasında (başa değil)
      fK1.ik = { hN: [shT[0] - 4, shT[1] - 2], hF: [sh1[0] + 20, sh1[1] + 80] }; }
    figure(ctx, fK1);
    // köle 2 (sedirin arkasında ayakta, sola eğilir): sedirden önce çizilir, bacakları sedirin arkasında kalır
    const done = ramp(t, tB + .2, tB + 1.0, E.io2), ph = (t - tS) * 5, s2 = 5.6;
    const fK2 = { x: 1000, y: FK - 48 * s2 + 4, s: s2, dir: -1, sty: SEN.STY_FR, lk: { ...SEN.LK_DO2, garment: 'short', khiton: { col: '#4A4034', edge: 1.1 }, himation: false }, seed: 573, idle: .4,
      p: O.flat({ torso: .42, neck: .25, head: .12 }), ik: { fN: [1016, FK - 3, 0], fF: [1042, FK - 3, 0] } };
    const fK2at = (mid) => { const k = joints(ctx, fK2), sh2 = jointPt(ctx, k.M, k.J.shoulder), hip2 = jointPt(ctx, k.M, k.J.hip), wv = (1 - ramp(t, tK + .9, tK + 1.6, E.io2)) * ramp(t, st.at, st.at + .6, E.io2);
      fK2.ik.hN = lerp2([hip2[0] - 20, hip2[1] - 10], [mid[0] + 14 + 10 * Math.cos(ph) * (1 - done), mid[1] + 10 + 10 * Math.sin(ph) * (1 - done)], wv); fK2.ik.hF = lerp2([hip2[0] + 10, hip2[1] - 6], [mid[0] + 34, mid[1] - 8], wv); void sh2; };
    { const Q0 = joints(ctx, { ...fP }), e0 = jointPt(ctx, Q0.M, Q0.J.AN.elb), w0 = jointPt(ctx, Q0.M, Q0.J.AN.wr); fK2at(lerp2(e0, w0, .45)); }
    figure(ctx, fK2);
    SEN.couch(ctx, 540, 1320, 960, { dx: 70, dy: -44, leg: 96, pillow: 620 });
    figure(ctx, fP); SEN.legCover(ctx, fP, '#55603F');
    // sargı: ön kolun ortasında (dirsek ile bilek arasında; bilek öne çıkmaz), yandan; bantlar sırayla belirir
    const Q = joints(ctx, fP), el = jointPt(ctx, Q.M, Q.J.AN.elb), wr = jointPt(ctx, Q.M, Q.J.AN.wr), ax = sub(wr, el), L = len(ax), ux = scl(ax, 1 / L), nx = [-ux[1], ux[0]];
    const wrap = ramp(t, tS - .3, tB + .2, E.lin), nB = 5, hw = 2.6 * fP.s;
    for (let i = 0; i < nB; i++) { const a = clamp(wrap * nB - i); if (a <= 0) break; const c = add(el, scl(ux, L * (.22 + i * .1)));
      ctx.globalAlpha = a; ctx.fillStyle = i % 2 ? '#C9B790' : '#BFAC84'; ctx.strokeStyle = '#8C7A58'; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(...add(c, scl(nx, -hw))); ctx.lineTo(...add(add(c, scl(nx, hw)), scl(ux, .06 * L))); ctx.lineTo(...add(add(c, scl(nx, hw)), scl(ux, .16 * L))); ctx.lineTo(...add(add(c, scl(nx, -hw)), scl(ux, .1 * L))); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.globalAlpha = 1; }
  });
  const seat = (ctx, f) => { const { J, M } = joints(ctx, f); return jointPt(ctx, M, lerp2(J.hip, J.LN.knee, .6)); };

  // P060 · orta · F17 · Seneca kâseyi içer (profil), kâse aşağı iner
  //   F17@Boşuna: eli düşer (kâse örtünün üstüne). F17@soğumuş: nefesi buhar olur (ağızdan kısa, yatay ince buhar; odanın buharına karışır)
  //   Kâse: düz, mat pişmiş toprak (O.cup); ayaksız, parlamasız.
  plan('P060', (ctx, st) => {
    const t = st.t, tB = PE('P060', 0), tS = PE('P060', 1);
    baseT(ctx); camAt(ctx, lerp(680, 700, E.sine(st.p)), lerp(690, 700, E.sine(st.p)), lerp(1.55, 1.62, E.sine(st.p)));
    O.wallB(ctx, 'S3B'); O.floor(ctx, O.B_FL);
    O.lamp(ctx, 1190, 700, 1.4, t, .55);
    SEN.couch(ctx, 330, 1000, 900, { dx: 70, dy: -44, leg: 96, pillow: 380 });
    const fS = O.lying({ x: 590, y: 860, s: 6.6, dir: 1, sty: SEN.STY_FR, lk: SEN.LK_SEN, seed: 72, idle: .3 }, { sit: .55, up: -.15 });
    const drop = ramp(t, tB - .05, tB + .7, E.in2);
    const { J, M } = joints(ctx, fS), sh = jointPt(ctx, M, J.shoulder), mouth = headPt(ctx, J, M, [6.2, -3.6], 1);
    const cupAt = lerp2([mouth[0] + 16, mouth[1] + 14], [sh[0] + 120, sh[1] + 120], drop);
    fS.ik = { hF: [sh[0] + 60, sh[1] + 76], hN: [cupAt[0] - 14, cupAt[1] + 22] };
    fS.p.head -= .12 * (1 - drop);
    figure(ctx, fS); O.blanket(ctx, fS, '#4E5A3C'); O.armOver(ctx, fS, 'N');
    O.cup(ctx, cupAt[0] + 4, cupAt[1] + 24, 52, { rot: lerp(-.7, -.1, drop), view: .3 });
    // kâseyi tutan parmaklar kâsenin önünde (kâse elin içinde okunsun)
    { const hnd = jointPt(ctx, M, J.AN.wr); ctx.fillStyle = SEN.STY_FR.fill; ctx.beginPath(); ctx.ellipse(hnd[0] + 10, hnd[1] - 4, 13, 9, -.6 + .5 * drop, 0, TAU); ctx.fill(); }
    // nefes: 'soğumuş'ta ağızdan kısa, ince, yatay bir buhar; yükselmez, dağılır (ruh/hayalet okunmasın)
    const br = ramp(t, tS - .1, tS + 1.1, E.out2);
    if (br > 0 && br < 1) { const m2 = headPt(ctx, joints(ctx, fS).J, joints(ctx, fS).M, [6.6, -3.6], 1); for (let i = 0; i < 4; i++) { const x = m2[0] + 18 + br * 70 + i * 14, y = m2[1] + Math.sin(i + t * 2) * 3, r = 10 + br * 26 + i * 4;
      const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(240,234,222,${(.32 * Math.sin(PI * br)).toFixed(3)})`); g.addColorStop(1, 'rgba(240,234,222,0)'); ctx.fillStyle = g; ctx.fillRect(x - r, y - r, 2 * r, 2 * r); } }
    steam(ctx, t, 100, 1500, 300, 1000, .45, 60);
  });

  // P061 · geniş · F18 · Hamam: buhar her şeyi kaplar; yalnız gölge
  //   F18@buharına: buhar yükselir. 'ölüyor'da kandil söner, gölge ışıkla birlikte kaybolur (ceset yok, ruh/hayalet yok).
  //   F18@yakılıyor: buharın içinden uzak kor ışığı (pencereden, ufukta; alev değil). F18@vasiyetine: duvardaki panolardan biri kararır.
  plan('P061', (ctx, st) => {
    const t = st.t, tB = PE('P061', 0), tY = PE('P061', 1), tV = PE('P061', 2), tO = Wd('F18', 'ölüyor');
    baseT(ctx); camAt(ctx, lerp(960, 1000, E.sine(st.p)), lerp(540, 520, E.sine(st.p)), lerp(1.0, 1.08, E.sine(st.p)));
    SEN.frescoWall(ctx, 'S3H', { dado: 700, base: 790, top: 120, phase: 60, mod: [['ochre', 360], ['vista', 120], ['green', 360], ['vista', 120]] });
    // kararan pano (vasiyet): okra pano koyulaşır
    const dk = ramp(t, tV - .1, tV + 1.4, E.io2);
    if (dk > 0) { ctx.fillStyle = `rgba(40,26,16,${(.62 * dk).toFixed(3)})`; ctx.fillRect(1260, 122, 360, 576); }
    // pencere (dikdörtgen, gece): uzakta kor ışığı ufukta
    const ember = ramp(t, tY - .1, tY + 1.6, E.io2);
    { const g = ctx.createLinearGradient(0, 230, 0, 490); g.addColorStop(0, '#2C3440'); g.addColorStop(1, '#4A5058'); ctx.fillStyle = g; ctx.fillRect(560, 230, 220, 260);
      ctx.fillStyle = '#23262A'; ctx.beginPath(); ctx.moveTo(560, 440); ctx.quadraticCurveTo(620, 418, 680, 432); ctx.quadraticCurveTo(730, 444, 780, 426); ctx.lineTo(780, 490); ctx.lineTo(560, 490); ctx.fill(); }
    const emberGlow = () => { if (ember <= 0) return; ctx.save(); ctx.beginPath(); ctx.rect(560, 230, 220, 260); ctx.clip(); ctx.globalCompositeOperation = 'lighter';
      ctx.translate(670, 436); ctx.scale(1, .3); for (const [dx, r, a] of [[-40, 60, .28], [10, 80, .34], [60, 50, .24]]) glow(ctx, dx, 0, r + 6 * Math.sin(t * 3 + dx), `rgba(220,100,40,${(a * ember).toFixed(3)})`); ctx.restore(); };
    emberGlow();
    SEN.brushRect(ctx, 540, 488, 260, 18, F.creamD, 612, { strokes: false }); SEN.frameLines(ctx, 560, 230, 220, 260, 0, F.ochreD, 8, 611);
    // zemin ve havuz (taş kenarlı, gri-mavi su)
    O.floor(ctx, 790, 12);
    ctx.fillStyle = '#B9A888'; ctx.fillRect(300, 860, 1320, 150); ctx.fillStyle = '#7C8C8E'; ctx.fillRect(330, 880, 1260, 110);
    ctx.strokeStyle = 'rgba(220,226,222,.35)'; ctx.lineWidth = 3; for (let i = 0; i < 6; i++) { const y = 900 + i * 15, ph = t * .8 + i; ctx.beginPath(); for (let x = 340; x < 1580; x += 30) { const yy = y + Math.sin(x * .02 + ph) * 2; x === 340 ? ctx.moveTo(x, yy) : ctx.lineTo(x, yy); } ctx.stroke(); }
    // kandil (duvar dibinde, solda) ve oturan gölge (sağda); kandil 'ölüyor'da söner, gölge ışıkla gider
    const k = 1 - ramp(t, tO - .1, tO + .9, E.io2), smoke = ramp(t, tO + .4, tO + 1.2, E.lin) * (1 - ramp(t, tO + 3, tO + 5, E.lin));
    const f = { x: 1060, y: 470, s: 6.2, dir: 1, lk: SEN.LK_SEN, seed: 72, still: true, extra: SEN.drape(SEN.LK_SEN.himCol), p: O.flat({ torso: .1, neck: .2, head: .18, hipN: 1.5, knN: 1.5, hipF: 1.45, knF: 1.45 }) };
    { const { J, M } = joints(ctx, f), th = jointPt(ctx, M, lerp2(J.hip, J.LN.knee, .6)); f.ik = { hN: [th[0] + 4, th[1] - 10], hF: [th[0] - 14, th[1] - 6] }; }
    if (k > .01) O.shadow(ctx, f, { a: .42 * k, blur: 5, col: '#2E140A' });
    O.lamp(ctx, 760, 780, 1.8, t, k, { smoke, gR: 1.6 });
    // genel karanlık kandil sönünce (pencerenin koru dışında)
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = `rgba(24,20,22,${(.34 * (1 - k)).toFixed(3)})`; ctx.fillRect(0, 0, CW, CH); ctx.restore();
    // buhar: 'buharına'da yükselir, her şeyi kaplar
    const sd = lerp(.35, 1.1, ramp(t, tB - .2, tB + 2.2, E.io2));
    steam(ctx, t, -200, 2100, 120, 1080, sd, 61); steam(ctx, t * .8 + 3, 0, 1900, 300, 1100, sd * .8, 62);
    emberGlow();
  });
})();
