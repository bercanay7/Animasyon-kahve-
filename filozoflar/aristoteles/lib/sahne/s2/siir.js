// SIIR seti, SAHİP-2: P023, P024, P025, P026, P027. Bu dosyayı yalnız bu sahip değiştirir.
// Şiirin dünyası: AÇIK ZEMİNDE friz (karanlık zemin yok; Sokrates dersi). Meander bantları ve figür dış konturu altın-okra (STY_SIIR).
// Erdem bakire olarak kişileştirilir: tanrıça değil (taç, taht, hale, kanat yok), ışık kenardan (sağdan) gelir, arkadan değil.
// Dinî karşılaştırma yok. Kurallar: lib/sahne/KILAVUZ.md. Ortak takım S2K (s2/atina.js). Her olay PE()/Wd() çapasına bağlı.
'use strict';
(() => {
  const K = () => S2K;
  const OK = 'rgba(176,120,40,.8)', OKL = '#B07828';
  const STY_SIIR = { ...STY_ARI, cut: '#6E4614' };
  // Tur 4: savaşçıların sorgucu koyu (kırmızı sorguç + kalkan 'ay' okunuyordu)
  const STY_WAR = { ...STY_SIIR, red: '#3A2418' };
  // Erdem (Tur 4: P020'deki gelinden ayrışsın): açık uzun saç (topuz yok), açık okra-krem peplos, görünür altın-okra kontur, figürlerden biraz uzun
  const STY_ERD = { ...STY_SIIR, white: SK.clay, red: '#2A1A12', cut: '#B07828', contourPx: 3.6 };
  // rahip: P014 (s1/atina.js LK_RAH) ile aynı görünüş
  const LK_RAH = { rf: true, smooth: true, noBand: true, noInner: true, beard: 'short', beardPts: BEARD_ARI, old: true, hairCol: '#6A5C52', hair: 'nape', hairPts: HAIR_RF_N, noCurls: true,
    garment: 'robe', himation: true, robeCol: '#D9B48A', himCol: '#EADBB8', noHemBand: true, noBelt: true };
  // Erdem'in açık, uzun, çözük saçı: başın topuzunu örter, sırta iner (başın çevresinde halka değil; yalnız arkada ve ensede)
  // Tur 5 (koordinatör: önceki saç başörtüsü okunuyordu): koyu kestane saç; alın ve alındaki saç çizgisi açık, tepede ayrık çizgi, kulak açık;
  // saç yüzü çerçevelemez, tepeden arkaya ve sırta akar (omuzun önüne düşmez); kenar dalgalı; örtü gibi dış kenar çizgisi yok
  const erdHair = (G, J) => G.at(J.neckT, J.headA, () => {
    const CH = '#4A2818', CHL = '#8A5A36';
    G.part(c => spline(c, HAIR_F, true, .9), { fill: CH, cut: false }); // motorun saç kütlesi (topuz dahil) kestaneye boyanır
    const P = [[-1.0, -14.5], [-5.0, -14.2], [-8.6, -12.2], [-10.4, -8.6], [-10.9, -4.2], [-10.4, .6], [-11.0, 4.6], [-9.8, 8.6], [-8.6, 6.8], [-7.6, 9.4], [-6.4, 5.8], [-5.8, 1.4], [-5.2, -2.4], [-4.4, -5.6], [-3.2, -8.2], [-1.8, -10.8]];
    G.part(c => spline(c, P, true, .8), { fill: CH, cut: false });
    for (let k = 0; k < 5; k++) G.paint(c => { const x = -9.4 + k * .9; c.moveTo(x + 2.2, -12.6 + k * .5); c.bezierCurveTo(x - .4, -7, x + .7, -1.5, x - .2, 5 - k * .6); }, CHL, .18, false);
    G.paint(c => { c.moveTo(.6, -14.4); c.quadraticCurveTo(.2, -12.6, 1.6, -11.0); }, CHL, .22, false); // ortadan ayrık
    G.part(c => c.ellipse(-1.2, -5.6, .95, 1.6, -.15, 0, TAU), { fill: SK.clay, outline: SK.ink, olW: .22, cut: false }); // kulak açık
    G.paint(c => { c.moveTo(-.9, -6.6); c.quadraticCurveTo(-1.6, -5.6, -1.0, -4.6); }, SK.ink, .14, false);
  });
  const LK_ERD = { fem: true, rf: true, smooth: true, garment: 'robe', robeCol: '#E6CC98', himation: true, himCol: '#D2AE6E', noHemBand: true, noBelt: true };
  // friz zemini: krem, üstte ve altta meander, ince altın-okra çerçeve çizgileri
  function friz(ctx, o = {}) {
    ctx.fillStyle = '#EADBBE'; ctx.fillRect(-1000, -1000, 4000, 3200);
    const g = ctx.createRadialGradient(o.x ?? 960, 500, 0, o.x ?? 960, 500, 1300); g.addColorStop(0, 'rgba(255,248,232,.55)'); g.addColorStop(1, 'rgba(190,150,100,.25)'); ctx.fillStyle = g; ctx.fillRect(-1000, -1000, 4000, 3200);
    meander(ctx, -1000, 3000, o.top ?? 70, 44, OK); meander(ctx, -1000, 3000, o.bot ?? 900, 44, OK);
    ctx.strokeStyle = OK; ctx.lineWidth = 3; for (const y of [(o.top ?? 70) + 56, (o.bot ?? 900) - 12]) { ctx.beginPath(); ctx.moveTo(-1000, y); ctx.lineTo(3000, y); ctx.stroke(); }
  }
  // kenardan ışık (sağdan): yalnız kenar şeridi aydınlanır; başın arkasında ışık halkası yok
  function sideLight(ctx, a, x0 = 1200, x1 = 2100) { if (a <= 0) return; ctx.save(); ctx.globalCompositeOperation = 'screen'; const g = ctx.createLinearGradient(x1, 0, x0, 0); g.addColorStop(0, `rgba(255,236,196,${(.55 * a).toFixed(3)})`); g.addColorStop(1, 'rgba(255,236,196,0)'); ctx.fillStyle = g; ctx.fillRect(x0, -500, x1 - x0 + 400, 2200); ctx.restore(); }

  // P023 · orta · C07 · Friz dünyası: Aristoteles yazar; frizde kişileştirilmiş Erdem belirir (ışık kenardan)
  //   C07@erdemin: Erdem figürü tam belirir. Ara eylem: C07@şiir'de kalem tablette yürümeye başlar, Erdem'in çizgisi belirmeye başlar.
  plan('P023', (ctx, st) => {
    const t = st.t, tE = PE('P023', 0), tS = Wd('C07', 'şiir');
    baseT(ctx); K().cam(ctx, st, [960, 520, 1.0], [1010, 520, 1.06]);
    friz(ctx);
    const FL = 860;
    ctx.strokeStyle = OK; ctx.lineWidth = 2.6; ctx.beginPath(); ctx.moveTo(-400, FL); ctx.lineTo(2400, FL); ctx.stroke();
    // Aristoteles: solda tabureye oturur, dizindeki tablete yazar (sağa bakar)
    const s = 7.0, x = 520, wr = t > tS ? Math.sin(t * 9) * 8 : 0, ap = ramp(t, tS - .3, tE + .2, E.io2);
    ctx.fillStyle = '#9A5A34'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.6; ctx.fillRect(x - 70, FL - 150, 150, 16); ctx.strokeRect(x - 70, FL - 150, 150, 16); for (const lx of [x - 60, x + 58]) { ctx.fillRect(lx, FL - 134, 12, 134); ctx.strokeRect(lx, FL - 134, 12, 134); }
    const tc = [x + 150, FL - 225];
    const fA = { x, y: FL - 152, s, dir: 1, sty: STY_SIIR, lk: K().LK_GAR, seed: 23, idle: .3,
      p: { torso: .2, neck: .25, head: .28 - .3 * ap, hipN: 1.55, knN: 1.62, hipF: 1.45, knF: 1.55, handN: 'fist', handF: 'flat', mouthFlat: true },
      ik: { fN: [x + 21 * s, FL - 3, 0], fF: [x + 17 * s, FL - 3, 0], hN: [tc[0] + 10 + wr, tc[1] - 12], hF: [tc[0] - 40, tc[1] + 6] } };
    fA.preArm = (G, J) => { K().skirt('#A85A33')(G, J); };
    figure(ctx, fA);
    ctx.save(); ctx.translate(...tc); ctx.rotate(.1); ctx.fillStyle = '#8A5A34'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.4; ctx.fillRect(-70, -22, 140, 44); ctx.strokeRect(-70, -22, 140, 44); ctx.fillStyle = '#4A2E1C'; ctx.fillRect(-62, -16, 124, 32);
    ctx.strokeStyle = 'rgba(214,170,120,.8)'; ctx.lineWidth = 1.6; const n = Math.max(0, Math.min(4, Math.floor((t - tS) * 1.3))); for (let i = 0; i <= n; i++) { ctx.beginPath(); ctx.moveTo(-54, -10 + i * 6); ctx.lineTo(-54 + (i < n ? 100 : 100 * (((t - tS) * 1.3) % 1)), -10 + i * 6); ctx.stroke(); } ctx.restore();
    ctx.save(); ctx.strokeStyle = SK.ink; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(tc[0] + 10 + wr, tc[1] - 4); ctx.lineTo(tc[0] + 30 + wr, tc[1] - 62); ctx.stroke(); ctx.restore();
    // frizin içinde Erdem: çerçeveli pano (altın-okra), içinde bakire figür sola bakar; çizgisi 'şiir'den 'erdemin'e belirir
    const P = { x0: 940, x1: 1700, y0: 170, y1: FL };
    ctx.strokeStyle = OK; ctx.lineWidth = 3; ctx.strokeRect(P.x0, P.y0, P.x1 - P.x0, P.y1 - P.y0);
    sideLight(ctx, ap, P.x0 + 200, P.x1 + 300);
    const sE = 7.3, fE = K().standing(1360, FL, sE, -1, { sty: STY_ERD, lk: LK_ERD, seed: 41, idle: .3 }, { shN: .25, elN: .35, shF: .1, elF: .3, handN: 'flat', handF: 'flat', head: .02 });
    fE.alpha = ap; fE.extra = erdHair;
    figure(ctx, fE);
  });

  // P024 · yakın · C08 · Dize ekranda değil; Erdem'in elinde av: zor bir yol (dağ yolu)
  //   C08@avı: dağ yolu tepeye varır ve frizin üst bandına uzanır. Ara eylemler: C08@erdem'de yol çizilmeye başlar, C08@emek'te yamaçtan bir taş yuvarlanır.
  plan('P024', (ctx, st) => {
    const t = st.t, tA = PE('P024', 0), tE = Wd('C08', 'erdem'), tM = Wd('C08', 'emek');
    baseT(ctx); K().cam(ctx, st, [960, 520, 1.0], [985, 515, 1.05]);
    friz(ctx, { top: 40, bot: 930 });
    sideLight(ctx, 1, 1100, 2200);
    // dağ (frizin içinde, sağda): krem taş, altın-okra kontur
    const M = [[900, 920], [1120, 760], [1250, 640], [1380, 520], [1480, 380], [1560, 250], [1640, 120], [1720, 230], [1840, 420], [2000, 640], [2200, 920]];
    ctx.fillStyle = '#E2CDA4'; ctx.strokeStyle = OKL; ctx.lineWidth = 3; ctx.beginPath(); spline(ctx, M, false, .7); ctx.closePath(); ctx.fill(); ctx.stroke();
    // yol: zikzak, 'erdem'den 'avı'na kadar tepeye; 'avı'da üst banda uzanır
    const Y = [[1000, 900], [1300, 840], [1150, 760], [1420, 690], [1300, 600], [1500, 530], [1420, 440], [1580, 360], [1520, 280], [1640, 200], [1640, 120], [1640, 40]];
    const pr = ramp(t, tE, tA, E.lin) * (Y.length - 2) + ramp(t, tA, tA + .6, E.io2);
    ctx.save(); ctx.strokeStyle = '#8A5A2A'; ctx.lineWidth = 9; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.setLineDash([22, 14]); ctx.beginPath(); ctx.moveTo(...Y[0]);
    for (let i = 1; i < Y.length; i++) { const u = clamp(pr - (i - 1)); if (u <= 0) break; ctx.lineTo(...lerp2(Y[i - 1], Y[i], u)); } ctx.stroke(); ctx.restore();
    // 'emek'te yamaçtan taş yuvarlanır
    const ur = (t - tM) / 1.4; if (ur > 0 && ur < 1) { const q = [lerp(1560, 1900, ur), lerp(300, 880, E.in2(ur))]; ctx.save(); ctx.translate(...q); ctx.rotate(ur * 12); ctx.fillStyle = '#B49470'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.beginPath(); ctx.ellipse(0, 0, 18, 13, 0, 0, TAU); ctx.fill(); ctx.stroke(); ctx.restore(); }
    // Erdem: yakın, solda; yakın eli göğüs altında açık, avuç aşağı, yolu gösterir (işaret parmağı yok)
    const s = 13.5, x = 520, g = ramp(t, tE - .2, tE + .6, E.io2);
    const f = K().standing(x, 1515, s, 1, { sty: STY_ERD, lk: LK_ERD, seed: 42, idle: .3 }, { shN: .2 + .55 * g, elN: .3 + .25 * g, handN: 'flat', shF: .05, elF: .25, head: .06 - .05 * g, neck: .04 });
    f.extra = erdHair;
    figure(ctx, f);
  });

  // P025 · geniş · C09 · Friz: Herakles, Akhilleus, Aias ve aralarına konan Hermias
  //   C09@Hermias: Hermias frize yerleşir (yukarıdan yavaşça iner, belirir). C09@kahramanların: soldan sağa ışık geçer, friz tamamlanır.
  //   Tanınma: Herakles aslan postu (sopa yok), Akhilleus Attika miğferi + yuvarlak kalkan (oturur, düşünceli), Aias Boiotia kalkanı. Saf yok: yönler, duruşlar ve aralıklar ayrı.
  plan('P025', (ctx, st) => {
    const t = st.t, tH = PE('P025', 0), tK = PE('P025', 1);
    baseT(ctx); K().cam(ctx, st, [960, 520, 1.0], [960, 525, 1.04]);
    friz(ctx);
    const FL = 860, s = 5.6;
    ctx.strokeStyle = OK; ctx.lineWidth = 2.6; ctx.beginPath(); ctx.moveTo(-400, FL); ctx.lineTo(2400, FL); ctx.stroke();
    // Herakles (sağa bakar): kısa khiton, aslan postu başta ve sırtta, ön ayaklar göğüste düğümlü
    const fHe = K().standing(330, FL, s * 1.04, 1, { sty: STY_SIIR, lk: { rf: true, smooth: true, noBand: true, noInner: true, beard: 'short', beardPts: BEARD_ARI, beardJut: .8, hairPts: HAIR_RF, hairCol: '#2A1A12', noCurls: true, garment: 'short', khiton: { col: '#8A4628', edge: 1.1 }, noBelt: true }, seed: 51, idle: .3 }, { shN: .15, elN: .4, shF: .2, elF: .5, handN: 'fist', handF: 'flat' });
    fHe.extra = pelt;
    figure(ctx, fHe);
    // Akhilleus: kayaya oturur, sola bakar, başı hafif eğik (düşünceli); kalkan dizinin yanında yere dayalı
    ctx.fillStyle = '#D9C098'; ctx.strokeStyle = OKL; ctx.lineWidth = 2.6; ctx.beginPath(); ctx.moveTo(700, FL); ctx.quadraticCurveTo(700, FL - 120, 790, FL - 128); ctx.quadraticCurveTo(900, FL - 130, 910, FL); ctx.closePath(); ctx.fill(); ctx.stroke();
    const fAk = K().seated(820, FL - 3, s, -1, { sty: STY_WAR, lk: { rf: true, smooth: true, noBand: true, noInner: true, beard: 'short', beardPts: BEARD_ARI, hairPts: HAIR_RF_N, hair: 'nape', hairCol: '#3A2418', noCurls: true, headgear: 'attic', garment: 'short', khiton: { col: '#7A3A22', edge: 1.1 }, noBelt: true }, seed: 52, idle: .3 }, { torso: .22, neck: .2, head: .22, handN: 'flat', handF: 'flat', shN: .6, elN: 1.4 });
    fAk.y = FL - 128 - 2;
    fAk.preArm = (G, J) => { G.drapeCol = '#7A3A22'; lapDrapeY(G, J); };
    figure(ctx, fAk);
    shield(ctx, 640, FL - 92, 92, 76, -.12);
    // Aias: sağda, sola bakar; önünde büyük Boiotia kalkanı (yan oyuklu)
    const fAi = K().standing(1560, FL, s * 1.06, -1, { sty: STY_WAR, lk: { rf: true, smooth: true, noBand: true, noInner: true, beard: 'short', beardPts: BEARD_ARI, beardJut: .5, hairPts: HAIR_RF_N, hair: 'nape', hairCol: '#2A1A12', noCurls: true, headgear: 'attic', garment: 'short', khiton: { col: '#6A3018', edge: 1.1 }, noBelt: true }, seed: 53, idle: .3 }, { shN: .3, elN: .9, handN: 'fist', shF: .1, elF: .3 });
    figure(ctx, fAi);
    boeotian(ctx, 1475, FL - 250, s * 1.06);
    // Hermias: Akhilleus ile Aias arasına iner, belirir (sağa, Herakles'e ve Akhilleus'a bakar)
    const h = ramp(t, tH - .2, tH + 1.0, E.out3);
    if (h > 0) { const fH = K().standing(1160, FL - 60 * (1 - h), s, 1, { sty: STY_SIIR, lk: K().LK_HER, seed: 54, idle: .3 }, { shN: .1, elN: .35, shF: .05, elF: .3, handN: 'flat', head: .04 });
      fH.dir = -1; fH.ik = { fN: [1160 - 3.4 * s, FL - 3 - 60 * (1 - h), 0], fF: [1160 + 3.2 * s, FL - 3 - 60 * (1 - h), 0] }; fH.alpha = h; figure(ctx, fH); }
    // 'kahramanların'da ışık soldan sağa geçer ve friz bandı tamamlanır (üst bantta parlayan şerit)
    const L = ramp(t, tK - .1, tK + 1.4, E.io2);
    if (L > 0) { ctx.save(); ctx.globalCompositeOperation = 'screen'; const cx = lerp(-200, 2200, L); const g = ctx.createLinearGradient(cx - 500, 0, cx + 120, 0); g.addColorStop(0, 'rgba(255,236,196,.0)'); g.addColorStop(.8, 'rgba(255,236,196,.35)'); g.addColorStop(1, 'rgba(255,236,196,0)'); ctx.fillStyle = g; ctx.fillRect(-400, 126, 2800, FL - 126); ctx.restore();
      ctx.fillStyle = OK; ctx.fillRect(-400, 116, lerp(0, 2800, L), 8); }
  });
  // aslan postu (figür yereli): başta aslan başı başlık (kulaklar, alında yele kenarı), sırtta post, göğüste iki ön ayak düğümü
  function pelt(G, J) {
    const T = J.T, R = q => rot(q, T), col = '#C8963E';
    G.part(c => spline(c, [R([-4, -30]), R([-9.6, -24]), R([-10.4, -8]), R([-11, 4]), R([-8, 10]), R([-6.6, 0]), R([-6.4, -14]), R([-3, -28])], true, .8), { fill: col, cutW: .3 });
    for (let i = 0; i < 4; i++) G.paint(c => { const a = R([-9.4, -20 + i * 6]), b = R([-7.4, -17 + i * 6]); c.moveTo(...a); c.lineTo(...b); }, '#6E4614', .3, false);
    G.at(J.neckT, J.headA, () => {
      G.part(c => spline(c, [[6.6, -9.4], [5.6, -12.8], [2.6, -15.6], [-1.4, -16.4], [-5.6, -15.2], [-8.4, -11.6], [-8.8, -6.4], [-8.2, -1.2], [-6.4, 1.2], [-6.0, -4], [-4.8, -9.6], [-1.6, -12.2], [2.4, -11.6], [5.2, -9.2]], true, .8), { fill: col, cutW: .3 });
      G.part(c => spline(c, [[-1.6, -15.8], [-2.6, -18.0], [-.4, -17.6], [.2, -15.8]], true, .8), { fill: col, cutW: .25 }); // kulak
      G.paint(c => { c.moveTo(6.2, -9.6); c.quadraticCurveTo(3.6, -10.6, 1.4, -11.6); }, '#6E4614', .35, false); // alın kenarı (dişsiz)
      G.paint(c => c.arc(2.2, -13.6, .45, 0, TAU), '#2A1A12'); // postun gözü (küçük, koyu)
      for (let i = 0; i < 5; i++) G.paint(c => { const u = i / 4; c.moveTo(lerp(-3, -8.2, u), lerp(-14.6, -3, u)); c.lineTo(lerp(-4.6, -9.4, u), lerp(-13.4, -2.2, u)); }, '#6E4614', .28, false);
    });
    G.part(c => { const p = R([3.2, -27.4]); c.ellipse(p[0], p[1], 2.4, 1.5, T, 0, TAU); }, { fill: col, cutW: .25 }); // ön ayak düğümü
  }
  // yuvarlak kalkan (aspis) ¾: içi koyu sır, tek kenar bandı (eş merkezli halka yok)
  // yuvarlak kalkan (aspis) ¾: düz kil yüz, tek koyu kenar çizgisi. Tur 4: arma yok (hilal/ay okunuyordu; bayrak çağrışımı), iç halka yok
  function shield(ctx, x, y, rx, ry, a) { ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.fillStyle = '#C9703F'; ctx.strokeStyle = '#6E4614'; ctx.lineWidth = 3; ctx.beginPath(); ctx.ellipse(0, 0, rx, ry, 0, 0, TAU); ctx.fill(); ctx.stroke(); ctx.restore(); }
  // Boiotia kalkanı: uzun oval, iki yanında oyuk; içi koyu sır
  function boeotian(ctx, x, y, s) { const w = 26 * s, h = 34 * s; ctx.save(); ctx.translate(x, y); ctx.fillStyle = '#C9703F'; ctx.strokeStyle = '#6E4614'; ctx.lineWidth = 3;
    const path = k => { ctx.beginPath(); ctx.moveTo(0, -h * k / 2); ctx.bezierCurveTo(w * k * .7, -h * k / 2, w * k * .62, -h * k * .12, w * k * .36, -h * k * .04); ctx.quadraticCurveTo(w * k * .26, 0, w * k * .36, h * k * .06); ctx.bezierCurveTo(w * k * .62, h * k * .14, w * k * .7, h * k / 2, 0, h * k / 2);
      ctx.bezierCurveTo(-w * k * .7, h * k / 2, -w * k * .62, h * k * .14, -w * k * .36, h * k * .06); ctx.quadraticCurveTo(-w * k * .26, 0, -w * k * .36, -h * k * .04); ctx.bezierCurveTo(-w * k * .62, -h * k * .12, -w * k * .7, -h * k / 2, 0, -h * k / 2); ctx.closePath(); };
    path(1); ctx.fill(); ctx.stroke(); ctx.fillStyle = '#2A1A12'; path(.86); ctx.fill(); ctx.restore(); }

  // P026 · ayrıntı · C10 · Delfi'de heykel kaidesine yazıt kazınır
  //   C10@yazıt: son harf. Harfler plan başından 'yazıt'a dek tek tek kazınır; keskinin ucunda taş tozu.
  // Yazı: DL V.6 yazıtının ilk dizesi (kaynak/diogenes_laertios_V_1-35_grc.txt satır 25; aksansız büyük harf, programla kesildi): τόνδε ποτʼ οὐχ ὁσίως παραβὰς μακάρων θέμιν ἁγνὴν
  const EP = ['ΤΟΝΔΕΠΟΤΟΥΧΟΣΙΩΣ', 'ΠΑΡΑΒΑΣΜΑΚΑΡΩΝ', 'ΘΕΜΙΝΑΓΝΗΝ'];
  plan('P026', (ctx, st) => {
    const t = st.t, tY = PE('P026', 0);
    baseT(ctx); K().cam(ctx, st, [960, 520, 1.0], [990, 535, 1.07]);
    friz(ctx, { top: -200, bot: 1200 });
    // kaide: açık taş blok, üstünde heykelin bronz ayağı ve himation eteği (kadraj üstünde kesilir)
    const B = { x0: 260, x1: 1660, y0: 250, y1: 860 };
    ctx.fillStyle = ST.stone; ctx.strokeStyle = ST.line; ctx.lineWidth = 3; ctx.fillRect(B.x0, B.y0, B.x1 - B.x0, B.y1 - B.y0); ctx.strokeRect(B.x0, B.y0, B.x1 - B.x0, B.y1 - B.y0);
    ctx.fillStyle = ST.stoneD; ctx.fillRect(B.x0 - 40, B.y0 - 50, B.x1 - B.x0 + 80, 50); ctx.strokeRect(B.x0 - 40, B.y0 - 50, B.x1 - B.x0 + 80, 50);
    ctx.fillStyle = '#8E6A3A'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.6; ctx.beginPath(); ctx.moveTo(760, B.y0 - 50); ctx.lineTo(770, -40); ctx.lineTo(1150, -40); ctx.lineTo(1160, B.y0 - 50); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.strokeStyle = 'rgba(14,9,7,.35)'; for (let i = 1; i < 8; i++) { const x = lerp(780, 1140, i / 8); ctx.beginPath(); ctx.moveTo(x, -40); ctx.lineTo(x + 4, B.y0 - 52); ctx.stroke(); }
    // kazınan harfler: toplam ilerleme plan başından 'yazıt'a
    const tot = EP.reduce((a, s) => a + s.length, 0), q = ramp(t, st.at, tY + .1, E.lin) * tot;
    let acc = 0, tip = null;
    EP.forEach((s, i) => { const n = clamp((q - acc) / s.length); acc += s.length; if (n <= 0) return; const y = 420 + i * 150;
      dipinto(ctx, s, B.x0 + 90 + 1, y + 3, 92, { col: 'rgba(255,248,232,.8)', align: 'left', w: .1, seed: 61 + i, p: n }); // kazımanın ışık kenarı
      dipinto(ctx, s, B.x0 + 90, y, 92, { col: 'rgba(74,48,32,.9)', align: 'left', w: .11, seed: 61 + i, p: n });
      if (n < 1 || i === EP.length - 1) { let wsum = 0; const k = Math.ceil(n * s.length); for (let j = 0; j < k; j++) wsum += ((DIP[s[j]] || DIP[' '])[0] + .22) * 92; tip = [B.x0 + 90 + wsum, y]; } });
    if (tip && t < tY + .6) {
      // taş tozu
      const r = rng(Math.floor(t * 24)); ctx.fillStyle = 'rgba(230,214,184,.9)'; for (let i = 0; i < 6; i++) { ctx.beginPath(); ctx.arc(tip[0] + r() * 40, tip[1] - r() * 40, 2 + r() * 3, 0, TAU); ctx.fill(); }
      // keskin (metal) + onu tutan el (sağ alttan)
      const kk = Math.sin(t * 18) * 6, a = Math.atan2(-520, -640), ux = Math.cos(a), uy = Math.sin(a);
      const c0 = [tip[0] + 6 - ux * 150 + kk, tip[1] - uy * 150];
      ctx.save(); ctx.strokeStyle = SK.ink; ctx.lineWidth = 14; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(...c0); ctx.lineTo(tip[0] + 4 + kk * .3, tip[1] + 4); ctx.stroke(); ctx.strokeStyle = '#8E8A80'; ctx.lineWidth = 8; ctx.stroke(); ctx.restore();
      K().hand(ctx, c0[0] - ux * 40, c0[1] - uy * 40 + 30, null);
    }
  });

  // P027 · orta · C11 · Ortak sofra: Aristoteles ve dostları şarkı söyler; arkada gölgede suçlayan rahip
  //   C11@ilahi: rahibin gölgesi duvarda sofraya doğru uzar. C11@söylüyordu: kamera sofradan rahibe kayar.
  //   Ara eylemler: C11@değildi'de şarkı başlar (ağızlar, lir telleri); C11@ölümlüye'de rahip gölgeden öne çıkar.
  //   Sofra sıra değil: dört kişi masanın çevresinde, ikisi arkada (küçük, yukarıda), ikisi önde; kupa/kâse yok (kâse Sokrates'in simgesi): masada ekmek ve meyve.
  //   Rahip: P014 diliyle başı açık, strophionlu, kısa düz asa; tanrı ya da dinî simge yok.
  plan('P027', (ctx, st) => {
    const t = st.t, tI = PE('P027', 0), tS = PE('P027', 1), tD = Wd('C11', 'değildi'), tO = Wd('C11', 'ölümlüye');
    const pan = ramp(t, tS - .3, st.end, E.io2);
    baseT(ctx); camAt(ctx, lerp(880, 1260, pan), lerp(560, 520, pan), lerp(1.0, 1.12, pan) * lerp(1, 1.03, clamp(st.p)));
    friz(ctx, { x: 800 });
    const FL = 880;
    ctx.strokeStyle = OK; ctx.lineWidth = 2.6; ctx.beginPath(); ctx.moveTo(-400, FL); ctx.lineTo(2600, FL); ctx.stroke();
    const pr = ramp(t, tO - .3, tO + 1.0, E.io2), sh = ramp(t, tI - .2, tI + 1.4, E.io2);
    const sing = t > tD ? 1 : 0;
    const mo = sd => sing * Math.max(0, Math.sin(t * 6.3 + sd) * Math.sin(t * 2.2 + sd)) * .5;
    // arkadaki iki kişi (küçük, %90; masanın arkasında oturur)
    const s = 5.6;
    const back = [[680, s * .9, 1, lkOgr(1), 71], [1075, s * .88, -1, lkOgr(0), 72]];
    // arkadaki iki kişi bir kez önbelleğe çizilir (hız: fade sırasında iki plan birden çizilir); hareketsiz değil: ön plandakiler şarkı söyler, kamera kayar
    const BX = [450, 360, 900, 540];
    const cache = K().memo('P027back' + RS, () => { const c = makeCanvas(Math.ceil(BX[2] * RS), Math.ceil(BX[3] * RS)), x2 = c.getContext('2d');
      x2.setTransform(RS, 0, 0, RS, -BX[0] * RS, -BX[1] * RS);
      for (const [x, sk, dir, lk, sd] of back) figure(x2, K().seated(x, FL - 70, sk, dir, { sty: STY_SIIR, lk, seed: sd, still: true }, { torso: .05, neck: .1, head: -.06, mouthFlat: false, mouthOpen: .25, handN: 'flat', handF: 'flat', shN: .5, elN: 1.0 }));
      return c; });
    ctx.drawImage(cache, BX[0], BX[1], BX[2], BX[3]);
    // alçak masa: ekmek ve meyve (kupa yok)
    ctx.fillStyle = '#9A5A34'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.6; ctx.fillRect(680, FL - 150, 400, 18); ctx.strokeRect(680, FL - 150, 400, 18); for (const lx of [700, 1050]) { ctx.fillRect(lx, FL - 132, 14, 132); ctx.strokeRect(lx, FL - 132, 14, 132); }
    for (const [x, r] of [[760, 24], [830, 20], [950, 26]]) { ctx.fillStyle = '#C89A5A'; ctx.beginPath(); ctx.ellipse(x, FL - 160, r, r * .5, 0, PI, TAU); ctx.fill(); ctx.stroke(); }
    for (const [x, y] of [[1000, 162], [1020, 162], [1010, 178], [1030, 178], [990, 178]]) { ctx.fillStyle = '#A0562E'; ctx.beginPath(); ctx.arc(x, FL - y + 10, 9, 0, TAU); ctx.fill(); ctx.stroke(); } // üzüm salkımı
    // öndeki iki kişi: solda Aristoteles (sağa bakar), sağda lir çalan dost (sola bakar)
    const fA = K().seated(520, FL, s, 1, { sty: STY_SIIR, lk: K().LK_GAR, seed: 73, idle: .4 }, { torso: .04, neck: .04, head: -.1, mouthFlat: false, mouthOpen: mo(73), handN: 'flat', handF: 'flat', shN: .35, elN: .9 });
    fA.preArm = K().skirt('#A85A33'); figure(ctx, fA);
    const str = sing * Math.sin(t * 9) * 10;
    const fL = K().seated(1240, FL, s, -1, { sty: STY_SIIR, lk: lkOgr(2), seed: 74, idle: .4, ik: { hN: [1150 + str, FL - 160], hF: [1150, FL - 228] } }, { torso: .06, neck: .08, head: -.04, mouthFlat: false, mouthOpen: mo(74), handN: 'flat', handF: 'fist' });
    fL.preArm = K().skirt('#B0643A'); figure(ctx, fL);
    lyre(ctx, 1150, FL - 205, -.55, sing ? Math.sin(t * 9) : 0);
    // rahip (koordinatör kararı, durdurucu simge düzeltmesi; P014 ile aynı dil): kukuleta yok, başı açık, kır kısa saç ve kısa sakal, alında krem strophion,
    // açık renkli uzun giysi; asa kısa ve düz (baston boyu, topuzsuz, sırtın gerisinde). 'ölümlüye'de gölgeden öne çıkar (belirir).
    // Gölgesi duvarda rahibin kendi şekli, asasız; 'ilahi'de sofraya doğru eğilir, boyu figürün 1,3 katını geçmez.
    if (pr > 0) { const sp = 6.0, xP = 1720 - 40 * pr, hipY = FL - 45.2 * sp, staffX = xP + 12 * sp, hN = [xP - 38, FL - 250]; // yakın el gövdeye yakın, aşağıda (sofraya uzanan yumruk okunmasın)
      const fP = K().standing(xP, FL, sp, -1, { sty: STY_SIIR, lk: LK_RAH, seed: 75, idle: .3, ik: { hN, hF: [staffX - 4, hipY - 6 * sp] } }, { handN: 'fist', handF: 'fist', head: .06, mouthFlat: true });
      fP.extra = (G, J) => { G.at(J.neckT, J.headA, () => G.paint(c => { c.moveTo(4.8, -9.4); c.quadraticCurveTo(-.6, -11.0, -6.6, -8.2); }, '#EADBB8', .9, false));
        G.at(J.neckT, J.headA, () => G.paint(c => { c.moveTo(4.8, -9.4); c.quadraticCurveTo(-.6, -11.0, -6.6, -8.2); }, '#7A5A40', .18, false)); };
      const staff = c => { c.save(); c.globalAlpha *= pr; c.strokeStyle = SK.ink; c.lineWidth = 10; c.lineCap = 'round'; c.beginPath(); c.moveTo(staffX - 4, hipY - 9 * sp); c.lineTo(staffX - 4, FL - 2); c.stroke(); c.strokeStyle = '#8A6A44'; c.lineWidth = 5; c.stroke(); c.restore(); };
      const lx = layer('s2rahip'); lx.setTransform(ctx.getTransform()); figure(lx, fP);
      // gölge: aynı katman kahveye boyanıp ayaktan sola uzatılır. Katman işlemleri yalnız rahibin kutusunda (hız)
      const T = ctx.getTransform(), foot = T.transformPoint(new DOMPoint(xP, FL)), q0 = T.transformPoint(new DOMPoint(xP - 200, FL - 700)), q1 = T.transformPoint(new DOMPoint(xP + 160, FL + 20));
      const rx = Math.max(0, Math.floor(q0.x)), ry = Math.max(0, Math.floor(q0.y)), rw = Math.min(DW, Math.ceil(q1.x)) - rx, rh = Math.min(DH, Math.ceil(q1.y)) - ry;
      if (rw > 0 && rh > 0) {
        const shC = layer('s2golge'); shC.drawImage(LY.s2rahip, rx, ry, rw, rh, rx, ry, rw, rh); shC.globalCompositeOperation = 'source-in'; shC.fillStyle = 'rgb(110,74,50)'; shC.fillRect(rx, ry, rw, rh);
        ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = .26 * pr; ctx.translate(foot.x - 30, foot.y); ctx.transform(1, 0, .2 + .6 * sh, 1, 0, 0); /* eğim ≤ .8: gölge boyu ≤ 1,3 × figür */ ctx.translate(-foot.x, -foot.y); ctx.drawImage(LY.s2golge, rx, ry, rw, rh, rx, ry, rw, rh); ctx.restore();
        lx.globalCompositeOperation = 'source-atop'; lx.setTransform(1, 0, 0, 1, 0, 0); lx.fillStyle = 'rgba(60,40,30,.12)'; lx.fillRect(rx, ry, rw, rh); lx.globalCompositeOperation = 'source-over';
        staff(ctx);
        ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = pr; ctx.drawImage(LY.s2rahip, rx, ry, rw, rh, rx, ry, rw, rh); ctx.restore();
      }
    }
  });
  // lir (barbiton): kaplumbağa kabuğu gövde, iki kavisli kol, boyunduruk, teller; eğik tutulur (dik haç okunmasın)
  function lyre(ctx, x, y, a, v) { ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.lineCap = 'round'; ctx.strokeStyle = SK.ink;
    ctx.fillStyle = '#B08A5A'; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.ellipse(0, 70, 46, 34, 0, 0, TAU); ctx.fill(); ctx.stroke();
    ctx.lineWidth = 7; for (const sg of [-1, 1]) { ctx.beginPath(); ctx.moveTo(sg * 30, 50); ctx.bezierCurveTo(sg * 70, 0, sg * 20, -60, sg * 56, -120); ctx.stroke(); }
    ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(-62, -104); ctx.lineTo(62, -104); ctx.stroke();
    ctx.strokeStyle = 'rgba(240,226,200,.9)'; ctx.lineWidth = 1.6; for (let i = 0; i < 5; i++) { const xx = -16 + i * 8; ctx.beginPath(); ctx.moveTo(xx, 80); ctx.quadraticCurveTo(xx + v * 3 * (i % 2 ? 1 : -1), -10, xx, -102); ctx.stroke(); }
    ctx.restore(); }
})();
