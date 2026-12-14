// Odysseia üslup denemesi (seri-2/USLUP.md): 15 sn, fırtına → ada. Kredisiz, sessiz.
// ?v=a : yalnız vazo dili (tek düzlem, bütün kareye aynı yavaş itme, geçiş kil rengine kısa daralma)
// ?v=c : B'nin vazo diline çekilmiş hâli: keskin konturlu iç kıvrımlı ön plan dalgası, dev friz dalgası geçişi, düz disk + çizgisel ışın, kırık ostrakon üstünde dipinto
// ?v=d : C + çizgi yoğunluğu: figür siyah figür (kazımalı), friz çerçevesi
// ?v=e : D + C okumasının düzeltmeleri (açık kil kazıma ve kontur, ışınsız güneş, zemine dipinto, tek kalas)
// ?v=b : vazo + sahneleme katmanı (3 katman paralaks, ön plan dalga silmesi, tek ışık vurgusu, ostrakon kaynak kartı)
// Plan listesi: 0–7 sn fırtına (geniş) · 7–8,2 geçiş · 8,2–15 ada kıyısı (geniş → yakınlaşan). Figürler kırmızı figür (seri motoru).
'use strict';
const V = (new URLSearchParams(location.search).get('v') || 'a').toLowerCase();
const KAT = V === 'b' || V === 'c' || V === 'd' || V === 'e';
const KESKIN = V === 'c' || V === 'd' || V === 'e';
const ZENGIN = V === 'd' || V === 'e';
const DUZ = V === 'e'; // E (Neon + Carbon C okuması, 14 Aralık): siyah kütlelere açık kil kazıma + ince açık kontur; ışınsız disk; ostrakon yok, dipinto zemine; tek kalas enkaz; adada ön kaya yok // D (kullanıcının vazo referansları, 14 Aralık): siyah figür + kil rengi kazıma, üstte meander altta dil frizi // C (merkezin notu, 14 Aralık): bulanıklık yok, hale yok; ön plan ve geçiş dalgası keskin konturlu vazo motifi
const DUR = 15, T_GEC0 = 7.0, T_GEC1 = 8.2;
const STY_OD = { ...STY.red, eye: '#3A1E10', contourPx: 2.2 };
const LK_OD = { rf: true, smooth: true, noBand: true, noInner: true, hairPts: HAIR_MOD, noCurls: true, garment: 'short', khiton: { col: '#7A3A22', edge: 1.1 }, noBelt: true, noHemBand: true, jaw: true };

// Geniş zemin: paralaks kayınca kenarda siyah açılmasın diye kadrajın dışına taşar
function genisZemin(c, top, bot) { if (DUZ) bot = top; const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, top); g.addColorStop(1, bot); c.fillStyle = g; c.fillRect(-800, -400, W + 1600, H + 800); }
// Katman çizimi: KAT ise her katman kendi hızında kayar ve itilir; değilse hepsi tek düzlem (aynı dönüşüm).
function katman(ctx, t, derinlik, push, fn) {
  ctx.save();
  const k = KAT ? derinlik : 1;
  const sc = 1 + push * (KAT ? k : 1);
  const dx = KAT ? -(t - 7.5) * 6 * (k - 1) * 4 : 0; // ortadan iki yana kayar: kenarda boşluk açılmaz
  ctx.translate(W / 2, H / 2); ctx.scale(sc, sc); ctx.translate(-W / 2 + dx, -H / 2);
  fn(ctx);
  ctx.restore();
}


// Keskin vazo dalgası: waveBand dolgusu + koyu kontur + içte kil rengi kazıma çizgisi (vazodaki dalga frizinin büyütülmüşü)
let DALGA_CV = null;
function keskinDalga(c0, x0, x1, y, h, ph, col, kaz) {
  // ayrı tuvalde çizilir: kazıma yalnız dalganın içine düşer (source-atop), sonra çağıranın dönüşümüyle basılır
  if (!DALGA_CV) DALGA_CV = makeCanvas(W, H);
  const c = DALGA_CV.getContext('2d'); c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, W, H);
  if (DUZ) waveBand(c, x0, x1, y - Math.max(3, h * .012), h, ph, '#E2B080'); // ince açık kontur: gövdeyi zeminden ayırır
  waveBand(c, x0, x1, y, h, ph, col);
  c.save(); c.globalCompositeOperation = 'source-atop';
  c.translate(0, h * .16); c.globalAlpha = .9;
  // kazıma: aynı motif biraz aşağıda, yalnız kenar çizgisi olarak (dolgu yok)
  const w = h * 1.6, off = ((ph * w) % w + w) % w;
  c.strokeStyle = DUZ ? 'rgba(226,176,128,.95)' : kaz; c.lineWidth = Math.max(DUZ ? 3 : 2.4, h * .018); c.lineCap = 'round';
  for (let x = x0 - w * 2 + off; x < x1 + w; x += w) {
    c.beginPath(); c.moveTo(x + w * .1, y + h * .9);
    c.bezierCurveTo(x + w * .2, y + h * .35, x + w * .55, y + h * .1, x + w * .56, y + h * .42);
    c.bezierCurveTo(x + w * .56, y + h * .62, x + w * .42, y + h * .62, x + w * .44, y + h * .5);
    c.stroke();
  }
  c.restore();
  if (DUZ && h >= 300) { // dev dalganın gövdesi: büyük açık kil sarmallar (friz dalgasının dev hâli); çizgi kalınlığı ölçekle büyür, küçük boyda kaybolmaz
    c.save(); c.globalCompositeOperation = 'source-atop'; c.strokeStyle = 'rgba(226,176,128,.9)'; c.lineWidth = h * .045; c.lineCap = 'round';
    const R = h * .42, sx = h * 1.6, sy = h * 1.05, off2 = ((ph * sx) % sx + sx) % sx;
    for (let row = 0, yy = y + h * 1.25; yy < H + 2400 && row < 12; yy += sy, row++)
      for (let xx = x0 - sx * 2 + off2 + (row % 2) * sx * .5; xx < x1 + sx; xx += sx) {
        c.beginPath();
        for (let a = 0; a <= TAU * 1.75; a += .12) { const rr = R * (1 - a / (TAU * 2.05)); const px = xx + Math.cos(a + PI) * rr, py = yy + Math.sin(a + PI) * rr; a ? c.lineTo(px, py) : c.moveTo(px, py); }
        c.stroke();
      }
    c.restore();
  }
  c0.drawImage(DALGA_CV, 0, 0);
}

// İnce açık kontur: siyah kütleyi dört yönde 2 px kaydırılmış açık gölgeyle çerçeveler (bulanıklık yok)
function konturlu(c, fn, col = '#E2B080', d = 2.2) {
  if (!DUZ) { fn(c); return; }
  for (const [dx, dy] of [[d, 0], [-d, 0], [0, d], [0, -d]]) { c.save(); c.shadowColor = col; c.shadowBlur = 0; c.shadowOffsetX = dx; c.shadowOffsetY = dy; fn(c); c.restore(); }
  fn(c);
}

// ---------- 1. plan: fırtına ----------
function firtina(ctx, t) {
  const push = .06 * smooth(clamp(t / T_GEC1));
  // gök: koyu kil gece; şimşek anında açılır
  const sim = [2.1, 5.3].map(s => Math.max(0, 1 - Math.abs(t - s) / .18)).reduce((a, b) => Math.max(a, b), 0);
  katman(ctx, t, .4, push, c => {
    genisZemin(c, mixCol('#4A2117', '#7A3A22', sim), '#1E0D09');
    for (let i = 0; i < 6; i++) cloud(c, -200 + i * 420 + Math.sin(t * .3 + i) * 30, 170 + (i % 2) * 90, 2.2 + (i % 3) * .4, '#2A140E', 'rgba(150,78,46,.35)', i + 3);
    if (sim > .02) {
      const s = t < 3.5 ? 2.1 : 5.3;
      if (DUZ) bolt(c, 1230 + (s > 3 ? -510 : 0), 300, 2.6, .18, '#E7B85E', 'rgba(0,0,0,0)'); // stilize Zeus şimşeği, çift uçlu, halesiz
      else lightning(c, 1300 + (s > 3 ? -500 : 0), 60, 1150 + (s > 3 ? -520 : 0), 560, Math.round(s * 10), 6 * sim + 1);
    }
  });
  // orta katman: deniz + gemi
  katman(ctx, t, 1, push, c => {
    const roll = Math.sin(t * 1.7) * .16 + Math.sin(t * 2.9) * .05, bob = Math.sin(t * 1.7 + .6) * 26;
    sea(c, -300, W + 300, 640, 3, 70, t * 2.2, '#3B1B12', '#2A140E');
    c.save(); c.translate(980, 700 + bob); c.rotate(roll);
    konturlu(c, cc => ship(cc, 0, 0, 2.3, t * 2, C.ink, DUZ ? '#E2B080' : C.clay, '#C9A27A'));
    c.restore();
    sea(c, -300, W + 300, 760, 3, 90, t * 2.6 + .5, '#2A140E', '#1E0D09');
  });
  // ön katman (yalnız B): kameranın önünden geçen bulanık koyu dalga
  if (KESKIN) katman(ctx, t, 1.9, push, c => { keskinDalga(c, -400, W + 400, 960 - Math.sin(t * 1.3) * 30, 150, t * 1.4, C.ink, 'rgba(201,112,63,.55)'); });
  else if (KAT) katman(ctx, t, 1.9, push, c => {
    c.save(); c.filter = 'blur(10px)';
    waveBand(c, -400, W + 400, 900 - Math.sin(t * 1.3) * 40, 150, t * 1.4, 'rgba(14,9,7,.92)');
    c.restore();
  });
  // tek ışık vurgusu (B): şimşeğin düştüğü yerde sıcak hale, yalnız denizde (baş arkasında değil)
  if (KAT && !KESKIN && sim > .02) { ctx.save(); ctx.globalCompositeOperation = 'screen'; glow(ctx, t < 3.5 ? 1150 : 630, 600, 420, `rgba(255,214,140,${.35 * sim})`); ctx.restore(); }
}

// ---------- 2. plan: ada kıyısı ----------
function kiyi(ctx, t) {
  const u = t - T_GEC1;
  const push = .02 + .08 * smooth(clamp(u / (DUR - T_GEC1)));
  // gök + tek ışık: alçak güneş
  katman(ctx, t, .35, push, c => {
    genisZemin(c, '#F1E0C0', '#DDB07E'); // açık zemin (seri kararı: açık zeminde kırmızı figür)
    if (KAT && !KESKIN) { glow(c, 1460, 420, 380, 'rgba(255,226,170,.55)'); }
    if (KESKIN && !DUZ) { // çizgisel ışın: vazodaki ışın frizi gibi, diskten çıkan kısa düz çizgiler (hale yok)
      c.save(); c.strokeStyle = 'rgba(126,57,32,.7)'; c.lineWidth = 3; c.lineCap = 'round';
      for (let i = 0; i < 16; i++) { const a = i / 16 * TAU + t * .05; c.beginPath(); c.moveTo(1460 + Math.cos(a) * 92, 420 + Math.sin(a) * 92); c.lineTo(1460 + Math.cos(a) * 128, 420 + Math.sin(a) * 128); c.stroke(); }
      c.restore(); }
    if (DUZ) { c.fillStyle = '#C9703F'; c.strokeStyle = C.ink; c.lineWidth = 3; c.beginPath(); c.arc(1460, 420, 70, 0, TAU); c.fill(); c.stroke(); } // keskin kenarlı düz disk, açık zeminde kil rengi
    else disk(c, 1460, 420, 70, '#F6E2B8', null);
    cloud(c, 380, 220, 1.6, DUZ ? '#C98A62' : 'rgba(176,96,58,.55)', DUZ ? 'rgba(126,57,32,.6)' : 'rgba(150,78,46,.25)', 5);
  });
  // orta: sakin deniz + ada (kaya) + kıyı
  katman(ctx, t, 1, push, c => {
    sea(c, -300, W + 300, 560, 2, 40, u * .5, '#B0643A', '#A24E2B');
    crag(c, [[-200, 560], [120, 470], [420, 430], [640, 470], [760, 560]], DUZ ? { seed: 7, fill: C.ink, strataCol: C.clay, line: C.ink } : { seed: 7, fill: '#8E4826' }); // E: siyah figür kaya, kil kazıma
    // kum: açık kil kıyı şeridi
    c.fillStyle = '#C99A6E'; c.beginPath(); c.moveTo(-200, 760); c.bezierCurveTo(500, 700, 1200, 720, W + 200, 690); c.lineTo(W + 200, H + 200); c.lineTo(-200, H + 200); c.fill();
    c.strokeStyle = C.ink; c.lineWidth = 3; c.beginPath(); c.moveTo(-200, 760); c.bezierCurveTo(500, 700, 1200, 720, W + 200, 690); c.stroke();
    if (DUZ) { // tek kısa kalas + kürek (palası sağ üstte, sapı sol altta), Odysseus'tan açık tonda, açık kil kazımalı
      c.save(); c.translate(1260, 850);
      c.fillStyle = '#8E4826'; c.strokeStyle = C.ink; c.lineWidth = 2.4;
      c.beginPath(); c.moveTo(-150, -6); c.lineTo(140, -16); c.lineTo(146, 10); c.lineTo(-146, 20); c.closePath(); c.fill(); c.stroke();
      c.strokeStyle = 'rgba(236,190,140,.85)'; c.lineWidth = 2; c.beginPath(); c.moveTo(-120, 6); c.lineTo(120, -3); c.stroke();
      // kürek yok (küçük boyda tüfek ya da tava okunuyordu): yalnız kazımalı kalas
      c.restore();
    } else {
    // enkaz: kırık gövde tahtası, iki kalas ve kürek; parçalar kesişmez (haç okunmasın), kürek tek başına kalmaz (mızrak/kaşık okunmasın)
    c.save(); c.translate(1180, 840); c.scale(1.9, 1.9); c.fillStyle = C.ink; c.strokeStyle = 'rgba(201,112,63,.6)'; c.lineWidth = 2;
    c.beginPath(); c.moveTo(-170, 6); c.quadraticCurveTo(-60, 34, 90, 10); c.lineTo(96, 24); c.quadraticCurveTo(-60, 52, -176, 18); c.closePath(); c.fill(); // eğri gövde tahtası
    c.beginPath(); c.moveTo(-150, 20); c.quadraticCurveTo(-60, 40, 80, 18); c.stroke();
    c.fillRect(-120, -22, 190, 12); c.fillRect(-60, 48, 200, 11); // iki kalas, paralel
    c.save(); c.translate(150, 6); c.rotate(.12); c.fillRect(-10, -4, 150, 8); c.beginPath(); c.ellipse(150, 0, 30, 11, 0, 0, TAU); c.fill(); c.restore(); // kürek, gövdeye yaslı
    c.restore();
    }
    // yalnız adam: kıyıda ayakta, denize bakar (sola); ¾ değil profil, geniş plan
    window.FIG_T = t;
    // E: motorun hazır kazımaları açık (merkez + Neon/Carbon kod önerisi): anat, iç çizgi, etek bandı, hipwrap; smooth ve noCurls kalır
    const FIGQ = new URLSearchParams(location.search).get('fig');
    const YAKIN = FIGQ === 'yakin', figS = DUZ ? (YAKIN ? 16 : 5.5) : 3.4, figSty = DUZ ? (FIGQ === 'kirmizi' ? STY_OD : STY.black) : ZENGIN ? STY.black : STY_OD;
    const figLk = DUZ ? { ...LK_OD, beard: 'pointed', headgear: FIGQ === 'baspilsiz' ? undefined : 'pilos', eyeS: .8, sadeSakal: true, pilosYuvarlak: true, jaw: false, rf: FIGQ === 'kirmizi', smooth: true, noInner: false, anat: true, noBand: false, noHemBand: false, noCurls: true, garment: FIGQ === 'hip' ? 'hipwrap' : 'short', khiton: FIGQ === 'hip' ? null : { col: '#7A3A22', edge: 1.1 } }
      : ZENGIN ? { ...LK_OD, rf: false, noInner: false } : LK_OD;
    if (DUZ && !YAKIN) dipinto(c, 'ΟΔΥΣΣΕΥΣ', 820 + 170, 742 - 48 * figS - 10, 38, { col: C.red, align: 'left', vertical: true, w: .12 }); // iri, figürden ~100 px boşlukla // vazo ressamının ad yazıtı, figürün yanında
    if (YAKIN) { c.fillStyle = '#F1E0C0'; c.fillRect(-800, -400, W + 1600, H + 800); } // yakın plan sınaması: düz zemin, yalnız figür
    figure(c, { x: YAKIN ? 1000 : 820, y: YAKIN ? 1080 + 170 - 48 * figS + 30 * figS : 742 - 48 * figS + 2, s: figS, dir: -1, sty: figSty, lk: figLk, seed: 21, idle: .6, ...(DUZ ? { lineK: 1.3, cutCol: '#C9703F', faceW: .7 } : {}),
      p: { torso: .08, neck: .15, head: .22, hipN: .05, knN: .02, hipF: -.06, knF: .03, handN: 'flat', handF: 'flat', mouthFlat: true } });
  });
  if (KESKIN && !DUZ) katman(ctx, t, 2.0, push, c => {
    crag(c, [[-200, H + 60], [-120, 930], [80, 900], [260, 960], [330, H + 60]], { seed: 13, fill: '#3B1B12', strata: 3, lobes: 3 });
    crag(c, [[W - 320, H + 60], [W - 240, 950], [W - 40, 910], [W + 200, 940], [W + 200, H + 60]], { seed: 17, fill: '#3B1B12', strata: 3, lobes: 3 });
  });
  // ön katman (B): bulanık ön plan kayaları köşelerde, hızlı kayar (ince dikey çubuk yok: kazık okunmasın)
  if (KAT && !KESKIN) katman(ctx, t, 2.0, push, c => {
    c.save(); c.filter = 'blur(9px)'; c.fillStyle = 'rgba(42,25,18,.9)';
    for (const [x, y, rx, ry] of [[-60, H + 40, 380, 200], [260, H + 90, 260, 150], [W + 40, H + 30, 420, 230], [W - 330, H + 110, 240, 140]]) { c.beginPath(); c.ellipse(x, y, rx, ry, 0, 0, TAU); c.fill(); }
    c.restore();
  });
}

// ---------- ostrakon kaynak kartı (B): kırık çömlek parçası üstünde kaynak ----------
// Dipinto: yazı doğrudan zemine boyanır, nesne yok; harfler aralıklı (vazo yazıtı gibi), bütün olarak belirir
function zemineYaz(ctx, t, t0, t1, yazi, col) {
  const a = ramp(t, t0, t0 + .6) * (1 - ramp(t, t1 - .6, t1)); if (a <= 0) return;
  ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = col; ctx.font = '400 40px "Bebas Neue"'; ctx.textBaseline = 'middle';
  let x = 150; for (const ch of yazi) { ctx.fillText(ch, x, 118); x += ctx.measureText(ch).width + (ch === ' ' ? 10 : 9); }
  ctx.restore();
}
function ostrakonC(ctx, t, t0, t1, yazi, seed) {
  const a = ramp(t, t0, t0 + .6) * (1 - ramp(t, t1 - .6, t1));
  if (a <= 0) return;
  const r = rng(seed);
  ctx.save(); ctx.globalAlpha = a; ctx.translate(170, 120); ctx.rotate(-.07);
  // düzensiz kırık kenar: çokgen değil, kısa kırık kenarlar ve bir köşede yontuk
  const pts = []; const n = 15;
  for (let i = 0; i < n; i++) { const u = i / n * TAU, rx = 150 + (r() - .5) * 40, ry = 58 + (r() - .5) * 22; pts.push([Math.cos(u) * rx + 140, Math.sin(u) * ry + 46]); }
  ctx.fillStyle = '#C9703F'; ctx.strokeStyle = C.ink; ctx.lineWidth = 2.6; ctx.lineJoin = 'miter';
  ctx.beginPath(); poly(ctx, pts); ctx.fill(); ctx.stroke();
  // kırık yüzeyin kalınlığı: alt kenarda koyu şerit
  ctx.save(); ctx.beginPath(); poly(ctx, pts); ctx.clip(); ctx.fillStyle = 'rgba(126,57,32,.5)'; ctx.fillRect(-20, 88, 340, 30); ctx.restore();
  // dipinto: zemine fırçayla boyanmış yazı (siyah sır, hafif eğik, kenarı yumuşak değil); daktilo açılışı yok
  ctx.fillStyle = 'rgba(14,9,7,.88)'; ctx.font = '400 40px "Bebas Neue"'; ctx.textBaseline = 'middle'; ctx.rotate(.02);
  ctx.fillText(yazi, 52, 48);
  ctx.restore();
}
function ostrakon(ctx, t, t0, t1, yazi) {
  const a = ramp(t, t0, t0 + .5) * (1 - ramp(t, t1 - .5, t1));
  if (a <= 0) return;
  ctx.save(); ctx.globalAlpha = a; ctx.translate(150, 110); ctx.rotate(-.05);
  ctx.fillStyle = '#C9703F'; ctx.strokeStyle = C.ink; ctx.lineWidth = 3;
  ctx.beginPath(); poly(ctx, [[0, 8], [40, -6], [250, 0], [292, 22], [280, 70], [230, 92], [30, 86], [-8, 50]]); ctx.fill(); ctx.stroke();
  ctx.fillStyle = C.ink; ctx.font = '400 44px "Bebas Neue"'; ctx.textBaseline = 'middle';
  const n = Math.floor(yazi.length * clamp((t - t0 - .2) / .8)); // soldan sağa yazılarak açılır
  ctx.fillText(yazi.slice(0, n), 28, 46);
  ctx.restore();
}

// ---------- geçiş ----------
function drawScene(ctx, t) {
  if (t < T_GEC0) { firtina(ctx, t); }
  else if (t >= T_GEC1) { kiyi(ctx, t); }
  else {
    const p = (t - T_GEC0) / (T_GEC1 - T_GEC0);
    if (KAT) {
      // ön plan dalga silmesi: koyu dev dalga alttan yükselip kadrajı örter (fırtına), sonra üstten çekilir (ada açılır)
      const dark = 'rgba(14,9,7,1)';
      if (p < .5) {
        firtina(ctx, t);
        const y = lerp(H + 120, DUZ ? -40 : -380, E.io3(p * 2)); // E: tam örtme yalnız ortada (~0,1 sn)
        if (KESKIN) keskinDalga(ctx, -500, W + 500, y, 420, p * 1.2, dark, 'rgba(201,112,63,.6)');
        else { ctx.save(); ctx.filter = 'blur(5px)'; waveBand(ctx, -500, W + 500, y, 420, p * 1.2, dark); ctx.restore(); }
      } else {
        kiyi(ctx, t);
        const y = lerp(DUZ ? -40 : -380, H + 140, E.io3((p - .5) * 2)); // ters çevrilmiş dalga: perde yukarı kalkar
        ctx.save(); ctx.translate(W, H); ctx.rotate(PI);
        if (KESKIN) keskinDalga(ctx, -500, W + 500, y, 420, p * 1.2, dark, 'rgba(201,112,63,.6)');
        else { ctx.filter = 'blur(5px)'; waveBand(ctx, -500, W + 500, y, 420, p * 1.2, dark); }
        ctx.restore();
      }
    } else {
      // yalnız vazo: kil rengine kısa daralma, sonra açılma (yumuşak geçiş, sessizlikte)
      if (p < .5) firtina(ctx, t); else kiyi(ctx, t);
      ctx.fillStyle = `rgba(36,16,11,${1 - Math.abs(p - .5) * 2})`; ctx.fillRect(0, 0, W, H);
    }
  }
  if (DUZ) { /* kaynak bilgisi açıklamaya gider (merkez, 14 Aralık); ekranda yalnız Yunanca ad yazıtı */ }
  else if (KESKIN) { ostrakonC(ctx, t, .6, 4.2, 'ODYSSEIA V', 31); ostrakonC(ctx, t, 9.0, 12.6, 'ODYSSEIA VI', 37); }
  else if (KAT) { ostrakon(ctx, t, .6, 4.2, 'ODYSSEIA V'); ostrakon(ctx, t, 9.0, 12.6, 'ODYSSEIA VI'); }
  if (ZENGIN) friezeFrame(ctx, { col: '#C9703F', h: 46, off: t * 12 });
  applyTexture(ctx, .9); applyGrain(ctx, t, .06); if (!DUZ) applyVignette(ctx, .8);
  return {};
}
