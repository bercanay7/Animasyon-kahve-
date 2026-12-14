// Odysseia üslup denemesi (seri-2/USLUP.md): 15 sn, fırtına → ada. Kredisiz, sessiz.
// ?v=a : yalnız vazo dili (tek düzlem, bütün kareye aynı yavaş itme, geçiş kil rengine kısa daralma)
// ?v=b : vazo + sahneleme katmanı (3 katman paralaks, ön plan dalga silmesi, tek ışık vurgusu, ostrakon kaynak kartı)
// Plan listesi: 0–7 sn fırtına (geniş) · 7–8,2 geçiş · 8,2–15 ada kıyısı (geniş → yakınlaşan). Figürler kırmızı figür (seri motoru).
'use strict';
const V = (new URLSearchParams(location.search).get('v') || 'a').toLowerCase();
const KAT = V === 'b';
const DUR = 15, T_GEC0 = 7.0, T_GEC1 = 8.2;
const STY_OD = { ...STY.red, eye: '#3A1E10', contourPx: 2.2 };
const LK_OD = { rf: true, smooth: true, noBand: true, noInner: true, hairPts: HAIR_MOD, noCurls: true, garment: 'short', khiton: { col: '#7A3A22', edge: 1.1 }, noBelt: true, noHemBand: true, jaw: true };

// Geniş zemin: paralaks kayınca kenarda siyah açılmasın diye kadrajın dışına taşar
function genisZemin(c, top, bot) { const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, top); g.addColorStop(1, bot); c.fillStyle = g; c.fillRect(-800, -400, W + 1600, H + 800); }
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
      lightning(c, 1300 + (s > 3 ? -500 : 0), 60, 1150 + (s > 3 ? -520 : 0), 560, Math.round(s * 10), 6 * sim + 1);
    }
  });
  // orta katman: deniz + gemi
  katman(ctx, t, 1, push, c => {
    const roll = Math.sin(t * 1.7) * .16 + Math.sin(t * 2.9) * .05, bob = Math.sin(t * 1.7 + .6) * 26;
    sea(c, -300, W + 300, 640, 3, 70, t * 2.2, '#3B1B12', '#2A140E');
    c.save(); c.translate(980, 700 + bob); c.rotate(roll);
    ship(c, 0, 0, 2.3, t * 2, C.ink, C.clay, '#C9A27A');
    c.restore();
    sea(c, -300, W + 300, 760, 3, 90, t * 2.6 + .5, '#2A140E', '#1E0D09');
  });
  // ön katman (yalnız B): kameranın önünden geçen bulanık koyu dalga
  if (KAT) katman(ctx, t, 1.9, push, c => {
    c.save(); c.filter = 'blur(10px)';
    waveBand(c, -400, W + 400, 900 - Math.sin(t * 1.3) * 40, 150, t * 1.4, 'rgba(14,9,7,.92)');
    c.restore();
  });
  // tek ışık vurgusu (B): şimşeğin düştüğü yerde sıcak hale, yalnız denizde (baş arkasında değil)
  if (KAT && sim > .02) { ctx.save(); ctx.globalCompositeOperation = 'screen'; glow(ctx, t < 3.5 ? 1150 : 630, 600, 420, `rgba(255,214,140,${.35 * sim})`); ctx.restore(); }
}

// ---------- 2. plan: ada kıyısı ----------
function kiyi(ctx, t) {
  const u = t - T_GEC1;
  const push = .02 + .08 * smooth(clamp(u / (DUR - T_GEC1)));
  // gök + tek ışık: alçak güneş
  katman(ctx, t, .35, push, c => {
    genisZemin(c, '#F1E0C0', '#DDB07E'); // açık zemin (seri kararı: açık zeminde kırmızı figür)
    if (KAT) { glow(c, 1460, 420, 380, 'rgba(255,226,170,.55)'); }
    disk(c, 1460, 420, 70, '#F6E2B8', null);
    cloud(c, 380, 220, 1.6, 'rgba(176,96,58,.55)', 'rgba(150,78,46,.25)', 5);
  });
  // orta: sakin deniz + ada (kaya) + kıyı
  katman(ctx, t, 1, push, c => {
    sea(c, -300, W + 300, 560, 2, 40, u * .5, '#B0643A', '#A24E2B');
    crag(c, [[-200, 560], [120, 470], [420, 430], [640, 470], [760, 560]], { seed: 7, fill: '#8E4826' });
    // kum: açık kil kıyı şeridi
    c.fillStyle = '#C99A6E'; c.beginPath(); c.moveTo(-200, 760); c.bezierCurveTo(500, 700, 1200, 720, W + 200, 690); c.lineTo(W + 200, H + 200); c.lineTo(-200, H + 200); c.fill();
    c.strokeStyle = C.ink; c.lineWidth = 3; c.beginPath(); c.moveTo(-200, 760); c.bezierCurveTo(500, 700, 1200, 720, W + 200, 690); c.stroke();
    // kırık kürek: tayfadan kalan tek iz
    c.save(); c.translate(1260, 800); c.rotate(-.18); c.fillStyle = C.ink; c.fillRect(-150, -4, 260, 8);
    c.beginPath(); c.ellipse(130, 0, 34, 12, 0, 0, TAU); c.fill(); c.restore();
    // yalnız adam: kıyıda ayakta, denize bakar (sola); ¾ değil profil, geniş plan
    window.FIG_T = t;
    figure(c, { x: 820, y: 742 - 48 * 3.4 + 2, s: 3.4, dir: -1, sty: STY_OD, lk: LK_OD, seed: 21, idle: .6,
      p: { torso: .08, neck: .15, head: .22, hipN: .05, knN: .02, hipF: -.06, knF: .03, handN: 'flat', handF: 'flat', mouthFlat: true } });
  });
  // ön katman (B): bulanık ön plan kayaları köşelerde, hızlı kayar (ince dikey çubuk yok: kazık okunmasın)
  if (KAT) katman(ctx, t, 2.0, push, c => {
    c.save(); c.filter = 'blur(9px)'; c.fillStyle = 'rgba(42,25,18,.9)';
    for (const [x, y, rx, ry] of [[-60, H + 40, 380, 200], [260, H + 90, 260, 150], [W + 40, H + 30, 420, 230], [W - 330, H + 110, 240, 140]]) { c.beginPath(); c.ellipse(x, y, rx, ry, 0, 0, TAU); c.fill(); }
    c.restore();
  });
}

// ---------- ostrakon kaynak kartı (B): kırık çömlek parçası üstünde kaynak ----------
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
        const y = lerp(H + 120, -380, E.io3(p * 2));
        ctx.save(); ctx.filter = 'blur(5px)'; waveBand(ctx, -500, W + 500, y, 420, p * 1.2, dark); ctx.restore();
      } else {
        kiyi(ctx, t);
        const y = lerp(-380, H + 140, E.io3((p - .5) * 2)); // ters çevrilmiş dalga: perde yukarı kalkar
        ctx.save(); ctx.translate(W, H); ctx.rotate(PI); ctx.filter = 'blur(5px)'; waveBand(ctx, -500, W + 500, y, 420, p * 1.2, dark); ctx.restore();
      }
    } else {
      // yalnız vazo: kil rengine kısa daralma, sonra açılma (yumuşak geçiş, sessizlikte)
      if (p < .5) firtina(ctx, t); else kiyi(ctx, t);
      ctx.fillStyle = `rgba(36,16,11,${1 - Math.abs(p - .5) * 2})`; ctx.fillRect(0, 0, W, H);
    }
  }
  if (KAT) { ostrakon(ctx, t, .6, 4.2, 'ODYSSEIA V'); ostrakon(ctx, t, 9.0, 12.6, 'ODYSSEIA VI'); }
  applyTexture(ctx, .9); applyGrain(ctx, t, .06); applyVignette(ctx, .8);
  return {};
}
