// CADIR seti, SAHİP-1: P001, P003, P021, P027. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Fresk yardımcıları: MAR.* (lib/marcus.js).
// Bu dosya s1 setlerinin ORTAK yardımcılarını da taşır (film.html'de s1 dosyalarından ilk yüklenen): window.s1ortak.
//   Görünümler (LK_*): bütün figürlerde göz küçük ve sıcak (eyeLine + eyeS .72–.78, beyaz akı yok), saç kısa bukle ya da düz, ağız düz.
//   desk(): MAR.marcusDesk kopyası (görünüm, konum, el hedefleri ve kucak örtüsü değiştirilebilir); stand(): ayakta duran figür (kollar bükük).
'use strict';
window.s1ortak = (() => {
  const FR = MAR.FR, STY = MAR.STY_FR;
  const EYE = '#B8833F';
  // düz kısa saç, alna düşen kâkül (Seneca HAIR_NER kopyası; kıvırcık yuvarlak baş okunmasın)
  const HAIR_STR = [[4.3, -9.9], [4.9, -11.2], [3.6, -13.1], [.8, -14.3], [-2.6, -14.1], [-5.4, -12.4], [-6.9, -9.6], [-7.1, -6.4], [-6.6, -3.6], [-5.4, -3.1], [-4.4, -4.8], [-3.4, -7.0], [-1.6, -8.6], [.6, -8.9], [1.8, -9.5], [3.2, -9.3]];
  const base = { bfHair: '#17100C', noBand: true, noCurls: true, eyeS: .74, eyeLine: EYE };
  const robe = (robeCol, himCol) => ({ garment: 'robe', himation: true, robeCol, himCol, noHemBand: true });
  const LK = {
    // on bir yaşında çocuk Marcus: sakalsız, düz kısa saç, kısa tunik
    CHILD: { ...base, efeb: false, hairPts: HAIR_STR, headS: 1.16, thin: .9, eyeS: .78, garment: 'short', khiton: { col: '#3C2B22', edge: 1.1 }, noBelt: true },
    // genç Marcus (17–25): ince kısa sakal, kısa bukle
    YOUNG: { ...base, beard: 'short', efeb: true, hairPts: HAIR_EF, curlJit: .55, eyeS: .72, ...robe('#3A2A22', '#4E2A22') },
    // anne (Domitia Lucilla): sıcak tenli kadın
    MOTHER: { fem: true, eyeS: .74, eyeLine: '#7A4A2A', ...robe('#3F4434', '#5A3A2A') },
    // yaşlı hoca (adsız): uzun sakal, kel tepe
    HOCA: { ...base, old: true, beard: 'long', hairPts: HAIR_BALD, eyeS: .72, ...robe('#33302A', '#5A4A36') },
    // imparator (adsız, Hadrianus): yaşlı, kısa sakal, koyu şarap pelerin
    EMP: { ...base, old: true, beard: 'short', hairPts: HAIR_RF_N, eyeS: .72, ...robe('#3A2C26', '#4A2A30') },
    // Dio: yaşlı tarihçi, sivri sakal, yeşil-gri şal (Marcus'tan ayrışır)
    DIO: { ...base, old: true, beard: 'pointed', hairPts: HAIR_MOD, eyeS: .72, ...robe('#33302A', '#3E4A3A') },
    // genç Commodus: sakalsız, kısa düz saç
    COMM: { ...base, efeb: false, hairPts: HAIR_STR, eyeS: .74, ...robe('#3A2A22', '#5A3424') },
    // alıcılar, davacılar, katip (sıradan Romalılar): düz saç ya da kısa bukle, kısa tunik
    MAN1: { ...base, hairPts: HAIR_MOD, garment: 'short', khiton: { col: '#3A3026', edge: 1.1 }, noBelt: true },
    MAN2: { ...base, hair: 'nape', hairPts: HAIR_RF_N, beard: 'short', garment: 'short', khiton: { col: '#33302A', edge: 1.1 }, noBelt: true },
    MAN3: { ...base, efeb: true, hairPts: HAIR_EF, curlJit: .55, ...robe('#3A2C26', '#4A4030') },
    WOMAN: { fem: true, eyeS: .74, eyeLine: '#7A4A2A', ...robe('#4A3A2A', '#3E4434') },
  };
  const MAR_LK = MAR.LK_MAR;
  // ayakta figür: ayaklar zeminde (fl), kollar bükük (el hedefleri omza göre, birim × s)
  function stand(ctx, x, fl, s, dir, lk, o = {}) {
    const f = { x, y: fl - 3 - 44.6 * s, s, dir, sty: o.sty || STY, lk, seed: o.seed ?? 3, idle: o.idle ?? .6, alpha: o.alpha, still: o.still,
      extra: o.extra, hold: o.hold, preArm: o.preArm,
      p: { torso: o.torso ?? .04, neck: o.neck ?? 0, head: o.head ?? 0, handN: o.handN || 'flat', handF: o.handF || 'flat', ankN: 0, ankF: 0, mouthFlat: true, ...(o.p || {}) },
      ik: { fN: [x + (o.fN ?? 5) * s * dir, fl - 3, 0], fF: [x - (o.fF ?? 5) * s * dir, fl - 3, 0] } };
    const { J, M } = joints(ctx, f), sh = jointPt(ctx, M, J.shoulder);
    const hN = o.hN || [3, 25], hF = o.hF || [-2, 25];
    f.ik.hN = [sh[0] + hN[0] * s * dir, sh[1] + hN[1] * s]; f.ik.hF = [sh[0] + hF[0] * s * dir, sh[1] + hF[1] * s];
    f._sh = sh;
    return f;
  }
  // omuz noktası (el hedefi hesapları için)
  function shoulderOf(ctx, f) { const { J, M } = joints(ctx, f); return jointPt(ctx, M, J.shoulder); }
  function headOf(ctx, f) { const { J, M } = joints(ctx, f); return jointPt(ctx, M, J.neckT); }
  // ---- oturan yazıcı (MAR.marcusDesk kopyası; görünüm, konum, el hedefi değişir) ----
  function desk(ctx, t, o) {
    const fl = o.fl ?? MAR.C_FL, x = o.x ?? 700, sS = o.s ?? 7.2, w = o.write || 0, up = o.up || 0, lk = o.lk || MAR_LK;
    MAR.stool(ctx, x + 10, fl, 170, 176);
    const fM = { x, y: fl - 196, s: sS, dir: 1, sty: STY, lk, seed: o.seed ?? 17, idle: .55, extra: o.noDrape ? o.extra : (G, J) => { MAR.drape(lk.himCol)(G, J); if (o.extra) o.extra(G, J); }, preArm: o.preArm,
      p: { torso: lerp(.3, .08, up), neck: lerp(.22, -.02, up), head: lerp(.26, -.06, up) + (o.nod || 0), handN: o.handN || 'fist', handF: o.handF || 'fist', ankN: 0, ankF: 0, mouthFlat: true },
      ik: { fN: [x + 170, fl - 3, 0], fF: [x + 130, fl - 3, 0] } };
    const D0 = x + 120, D1 = x + 500, DY = fl - 236;
    const wob = w * (Math.sin(t * 9.0) * 4 + Math.sin(t * 3.1) * 6), pen = o.hN || [lerp(x + 150, x + 205 + wob, w) - 40 * up, lerp(DY - 60, DY - 22 + Math.abs(Math.sin(t * 9)) * 3 * w, w) + 6 * up];
    fM.ik.hN = pen; fM.ik.hF = o.hF || [x + 140 - 10 * up, DY - 20];
    MAR.deskSide(ctx, D0, D1, DY, 236);
    if (o.onDesk) o.onDesk(ctx, D0, D1, DY);
    if (o.scroll !== false) MAR.scrollOnDesk(ctx, x + 145, x + 345, DY - 2, clamp(o.lines ?? .5));
    const J = figure(ctx, fM);
    if (o.pen !== false) { const tipY = pen[1] + lerp(10, 26, w); ctx.strokeStyle = '#3B2A1E'; ctx.lineWidth = 4; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(pen[0] - 20, pen[1] - 34); ctx.lineTo(pen[0] + 10, tipY); ctx.stroke(); }
    if (o.ink !== false) { ctx.fillStyle = '#3A2A20'; ctx.beginPath(); ctx.ellipse(D1 - 92, DY - 16, 16, 7, 0, 0, TAU); ctx.fill(); ctx.fillRect(D1 - 108, DY - 30, 32, 16); ctx.beginPath(); ctx.ellipse(D1 - 92, DY - 30, 16, 6, 0, 0, TAU); ctx.fillStyle = '#5A4434'; ctx.fill(); }
    return { D0, D1, DY, pen, f: fM };
  }
  // ---- çerçeveli fresk panosu: içi draw(ctx) ile çizilir; kırmızı duvar + üç çerçeve çizgisi (MAR.campLandscape düzeni) ----
  function panel(ctx, x0, y0, x1, y1, draw, seed = 301) {
    ctx.save(); ctx.beginPath(); ctx.rect(x0, y0, x1 - x0, y1 - y0); ctx.clip(); draw(ctx); ctx.restore();
    ctx.save(); ctx.fillStyle = FR.red; ctx.beginPath(); ctx.rect(-1600, -1600, 5200, 4400); ctx.rect(x1, y0, -(x1 - x0), y1 - y0); ctx.fill('evenodd'); ctx.restore();
    MAR.frameLines(ctx, x0 - 40, y0 - 40, x1 - x0 + 80, y1 - y0 + 80, 14, FR.cream, 3, seed);
    MAR.frameLines(ctx, x0, y0, x1 - x0, y1 - y0, 0, FR.blackL, 5, seed + 4);
    MAR.frameLines(ctx, x0, y0, x1 - x0, y1 - y0, 10, FR.ochre, 3, seed + 8);
  }
  // ---- papirüs (MAR.papyrus kopyası; satırlar ve eski sütunlar parametre). M: papirüs düzlemi (DOMMatrix). lines: [{s, x, y, h, p, col}] ----
  function papyrusN(ctx, M, o = {}) {
    const M0 = ctx.getTransform(); ctx.save(); ctx.setTransform(M0.multiply(M));
    if (!o.noTable) { ctx.fillStyle = '#B48E62'; ctx.fillRect(-700, -500, 2800, 1500);
    { const r = rng(4); ctx.strokeStyle = 'rgba(120,84,46,.22)'; ctx.lineWidth = 3; for (let i = 0; i < 34; i++) { const y = -480 + i * 42 + r() * 10; ctx.beginPath(); ctx.moveTo(-700, y); ctx.bezierCurveTo(200, y + 18, 800, y - 14, 2100, y + 6); ctx.stroke(); } } }
    const PW = o.w ?? 1100, PH = o.h ?? 400;
    ctx.fillStyle = 'rgba(90,60,30,.25)'; ctx.fillRect(-60, 24, PW + 160, PH + 20);
    ctx.fillStyle = o.col || '#EFE0B4'; ctx.fillRect(0, 0, PW, PH);
    { const r = rng(12); ctx.lineWidth = 2; for (let i = 0; i < 70 * PH / 400; i++) { const y = r() * PH; ctx.strokeStyle = `rgba(150,120,70,${.10 + r() * .1})`; ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(PW, y + (r() - .5) * 4); ctx.stroke(); }
      ctx.lineWidth = 1.2; for (let i = 0; i < 40; i++) { const x = r() * PW; ctx.strokeStyle = `rgba(150,120,70,${.025 + r() * .03})`; ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x + (r() - .5) * 4, PH); ctx.stroke(); }
      ctx.fillStyle = 'rgba(255,248,220,.25)'; ctx.fillRect(560, 0, 14, PH); }
    if (o.rollL !== false) { const g = ctx.createLinearGradient(0, 0, -70, 0); g.addColorStop(0, '#C9AF78'); g.addColorStop(.5, '#EAD8A8'); g.addColorStop(1, '#A88C5A'); ctx.fillStyle = g; ctx.fillRect(-70, -14, 70, PH + 28); }
    const rx = o.rollX ?? PW; // sağ rulo (sarılınca sola kayar; ötesi masa)
    if (rx < PW && !o.noTable) { ctx.fillStyle = '#B48E62'; ctx.fillRect(rx, -20, PW - rx + 200, PH + 60); const r = rng(4); ctx.strokeStyle = 'rgba(120,84,46,.22)'; ctx.lineWidth = 3; for (let i = 0; i < 34; i++) { const y = -480 + i * 42 + r() * 10; if (y < -20 || y > PH + 40) continue; ctx.beginPath(); ctx.moveTo(rx, y); ctx.lineTo(PW + 200, y + 4); ctx.stroke(); } }
    (o.old || []).forEach(([s, x, y, h]) => { if (x < rx - 20) dipinto(ctx, s, x, y, h, { col: 'rgba(70,46,24,.45)', align: 'left', w: .1, ls: .22, seed: 31 + Math.round(x + y) }); });
    (o.lines || []).forEach((L, i) => { if (L.p > 0 && L.x < rx - 20) dipinto(ctx, L.s, L.x, L.y, L.h, { col: L.col || '#2A1A10', align: 'left', p: L.p, w: .075, ls: .26, seed: 5 + i }); });
    { const k = (o.rollR ?? 70) * (1 + .5 * clamp((PW - rx) / PW)); const g = ctx.createLinearGradient(rx, 0, rx + k, 0); g.addColorStop(0, '#C9AF78'); g.addColorStop(.5, '#EAD8A8'); g.addColorStop(1, '#A88C5A'); ctx.fillStyle = g; ctx.fillRect(rx, -14 - (k - 70) * .2, k, PH + 28 + (k - 70) * .4); }
    if (o.after) o.after(ctx);
    ctx.restore();
  }
  // yazan elin uç noktası: satır L'nin p ilerlemesinde (papirüs düzleminde)
  const tipOn = (L, p, ls = .26) => { const n = [...L.s].length; return [L.x + MAR.dipX(L.s, L.h, p, ls), L.y + L.h * .5 + Math.sin(p * n * PI * 2) * L.h * .22]; };
  const toW = (M, q) => { const r = M.transformPoint(new DOMPoint(q[0], q[1])); return [r.x, r.y]; };
  // ---- bağlı tomar demeti (MAR.sealedBundle kopyası): kırmızı mühür yok, yalnız koyu kordon düğümü (P005 hassasiyeti). knot: düğümün kararması 0..1 ----
  function bundle(ctx, x, y, k, o = {}) {
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.rotate(-.05);
    ctx.fillStyle = '#8A6640'; ctx.fillRect(-170, 14, 330, 34); ctx.fillStyle = '#6E4E2E'; ctx.fillRect(-170, 30, 330, 4); ctx.strokeStyle = '#4A3018'; ctx.lineWidth = 2; ctx.strokeRect(-170, 14, 330, 34);
    MAR.rollSide(ctx, -10, 2, 360, 20, .02, '#D6BC86'); MAR.rollSide(ctx, 10, -30, 340, 18, -.03, '#DDC390'); MAR.rollSide(ctx, -4, -60, 310, 16, .015, '#D2B47C');
    const cord = mixCol('#5A3A26', '#1E120C', o.knot || 0);
    ctx.strokeStyle = cord; ctx.lineWidth = 5; ctx.lineCap = 'round';
    for (const cx of [-90, 80]) { ctx.beginPath(); ctx.moveTo(cx - 6, -80); ctx.bezierCurveTo(cx + 4, -40, cx - 4, 10, cx + 6, 50); ctx.stroke(); }
    // düğüm: iki küçük ilmek ve sarkan iki uç (yuvarlak leke değil; kırmızı yok)
    ctx.lineWidth = 4.5; ctx.beginPath(); ctx.moveTo(80, -24); ctx.bezierCurveTo(100, -40, 112, -18, 86, -14); ctx.moveTo(80, -24); ctx.bezierCurveTo(58, -42, 50, -16, 76, -14); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(82, -16); ctx.quadraticCurveTo(96, 6, 92, 30); ctx.moveTo(80, -16); ctx.quadraticCurveTo(70, 4, 74, 24); ctx.stroke();
    if (o.char > 0) { ctx.globalAlpha = clamp(o.char); ctx.fillStyle = 'rgba(40,22,12,.85)'; ctx.beginPath(); ctx.ellipse(-150, 20, 60 * o.char + 10, 26 * o.char + 6, 0, 0, TAU); ctx.fill();
      ctx.beginPath(); ctx.ellipse(-120, -40, 40 * o.char, 20 * o.char, -.2, 0, TAU); ctx.fill(); ctx.globalAlpha = 1; }
    ctx.restore();
  }
  // mangal (MAR.mangal kopyası, demet bundle ile)
  function mangal(ctx, t, o) {
    MAR.tentInterior(ctx, t, { FL: 820, eave: -60 });
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 1000, 640, 900, `rgba(255,180,110,${(.35 + .35 * (o.heat ?? .5)).toFixed(3)})`); ctx.restore();
    MAR.brazier(ctx, 1000, 640, 1.25, t, { heat: o.heat });
    MAR.smoke(ctx, 860, 560, t, o.smoke || 0, 2);
    bundle(ctx, 1010, 590, 1.1, { char: o.char || 0, knot: o.knot || 0 });
    MAR.flame(ctx, 860, 600, 300, t, o.fire || 0, 3);
    if (o.fire > .3) MAR.flame(ctx, 940, 585, 200, t + .7, (o.fire - .3) / .7 * .8, 7);
    if (o.fire2 > 0) MAR.flame(ctx, 1110, 560, 220, t + 1.3, o.fire2, 11);
  }
  // ---- at (yandan, profil; fresk siluet). phase: yürüyüş evresi (adım), go: 0 durur, 1 yürür. Baş öne bakar (dir) ----
  function horse(ctx, x, y, s, dir, phase, go = 1, o = {}) {
    // y: toynak hizası (zemin); s: ölçek (gövde ≈ 120·s)
    ctx.save(); ctx.translate(x, y); ctx.scale(dir * s, s);
    const col = o.col || '#3A2A22', lc = o.lc || STY.cut;
    const bob = Math.sin(phase * TAU * 2) * 1.2 * go;
    const legs = [[38, 0], [30, .5], [-34, .25], [-42, .75]]; // ön yakın, ön uzak, arka yakın, arka uzak (faz)
    const leg = (hx, ph, far) => {
      const a = Math.sin((phase + ph) * TAU) * .38 * go, lift = Math.max(0, Math.sin((phase + ph) * TAU + 1.2)) * 7 * go;
      const hip = [hx, -62 + bob], knee = [hx + Math.sin(a) * 26, -36 + bob - lift * .4], hoof = [knee[0] + Math.sin(a * .5 - lift * .03) * 30 - (hx > 0 ? 0 : 2), -2 - lift];
      ctx.strokeStyle = far ? mixCol(col, '#000', .25) : col; ctx.lineCap = 'round';
      ctx.lineWidth = 11; ctx.beginPath(); ctx.moveTo(hip[0], hip[1]); ctx.lineTo(knee[0], knee[1]); ctx.stroke();
      ctx.lineWidth = 6.5; ctx.beginPath(); ctx.moveTo(knee[0], knee[1]); ctx.lineTo(hoof[0], hoof[1]); ctx.stroke();
      ctx.fillStyle = ctx.strokeStyle; ctx.beginPath(); ctx.ellipse(hoof[0] + 2, hoof[1] + 1, 5.5, 3.2, 0, 0, TAU); ctx.fill();
    };
    leg(legs[1][0], legs[1][1], true); leg(legs[3][0], legs[3][1], true);
    // kuyruk
    ctx.strokeStyle = '#1E1510'; ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(-56, -78 + bob); ctx.quadraticCurveTo(-74, -60 + Math.sin(phase * TAU) * 3, -70, -30 + Math.sin(phase * TAU + 1) * 4); ctx.stroke();
    // gövde + boyun + baş (tek siluet)
    ctx.fillStyle = col; ctx.beginPath();
    spline(ctx, [[-58, -70 + bob], [-40, -84 + bob], [0, -82 + bob], [30, -86 + bob], [48, -98 + bob], [62, -114 + bob], [72, -124 + bob], [82, -122 + bob], [100, -102 + bob], [100, -94 + bob], [92, -93 + bob], [76, -104 + bob], [60, -84 + bob], [50, -64 + bob], [20, -54 + bob], [-30, -54 + bob], [-56, -58 + bob]], true, .8);
    ctx.fill();
    // kulak
    ctx.beginPath(); ctx.moveTo(74, -122 + bob); ctx.lineTo(72, -134 + bob); ctx.lineTo(80, -123 + bob); ctx.fill();
    // yele (koyu) ve iç çizgiler (sıva rengi)
    ctx.strokeStyle = '#1E1510'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(72, -122 + bob); ctx.quadraticCurveTo(54, -112 + bob, 42, -90 + bob); ctx.stroke();
    ctx.strokeStyle = lc; ctx.lineWidth = 1.6; ctx.globalAlpha = .7;
    ctx.beginPath(); ctx.moveTo(36, -70 + bob); ctx.quadraticCurveTo(44, -62 + bob, 40, -56 + bob); ctx.moveTo(-40, -76 + bob); ctx.quadraticCurveTo(-30, -64 + bob, -36, -58 + bob); ctx.stroke();
    ctx.globalAlpha = 1;
    ctx.fillStyle = '#C08A4A'; ctx.beginPath(); ctx.arc(86, -112 + bob, 1.6, 0, TAU); ctx.fill(); // göz: küçük, sıcak
    // eyer örtüsü (koyu kırmızı-kahve) ve dizgin
    ctx.fillStyle = o.saddle || '#5A2A22'; ctx.beginPath(); ctx.moveTo(-16, -84 + bob); ctx.lineTo(22, -86 + bob); ctx.lineTo(18, -62 + bob); ctx.lineTo(-14, -62 + bob); ctx.closePath(); ctx.fill();
    leg(legs[0][0], legs[0][1], false); leg(legs[2][0], legs[2][1], false);
    ctx.restore();
    // eyerin üst noktası ve ağız (dünya koordinatı)
    return { seat: [x + dir * 2 * s, y + (-86 + bob) * s], mouth: [x + dir * 96 * s, y + (-98 + bob) * s] };
  }
  // atlı: oturan figür (kalça bükük, diz aşağı), eller dizginde (kol aşağı-öne bükük; öne düz uzanmaz)
  function rider(ctx, hr, s, dir, lk, o = {}) {
    const seat = hr.seat, f = { x: seat[0], y: seat[1] - 2 * s, s, dir, sty: STY, lk, seed: o.seed ?? 21, idle: .4,
      p: { torso: o.torso ?? .04, neck: o.neck ?? 0, head: o.head ?? 0, handN: 'fist', handF: 'fist', ankN: .3, ankF: .3, mouthFlat: true },
      ik: { fN: [seat[0] + 6 * s * dir, seat[1] + 38 * s, .3], fF: [seat[0] + 3 * s * dir, seat[1] + 36 * s, .3] }, extra: o.extra };
    const sh = shoulderOf(ctx, f);
    f.ik.hN = [sh[0] + 11 * s * dir, sh[1] + 21 * s]; f.ik.hF = [sh[0] + 9 * s * dir, sh[1] + 22 * s];
    figure(ctx, f);
    // dizgin: elden atın ağzına ince kayış (gevşek kavis)
    ctx.strokeStyle = '#2A1C14'; ctx.lineWidth = 2.2; ctx.beginPath(); ctx.moveTo(f.ik.hN[0], f.ik.hN[1]); ctx.quadraticCurveTo(lerp(f.ik.hN[0], hr.mouth[0], .5), Math.max(f.ik.hN[1], hr.mouth[1]) + 14 * s, hr.mouth[0], hr.mouth[1]); ctx.stroke();
    return f;
  }
  // kucak/omuz pelerini (oturan figürün arkasında ve omzunda kalın yün): figürden ÖNCE arka kütle, sonra önde yaka bandı
  function cloakBack(ctx, f, col = '#4A3226') {
    const { J, M } = joints(ctx, f), P = q => jointPt(ctx, M, q);
    const nb = P(J.neckB), hip = P(J.hip), sh = P(J.shoulder), s = f.s, d = f.dir;
    ctx.fillStyle = col; ctx.beginPath();
    spline(ctx, [[nb[0] + 3 * s * d, nb[1] - 2 * s], [nb[0] - 6 * s * d, nb[1] - 1 * s], [sh[0] - 11 * s * d, sh[1] + 8 * s], [hip[0] - 12 * s * d, hip[1] - 4 * s], [hip[0] - 9 * s * d, hip[1] + 6 * s], [hip[0] + 4 * s * d, hip[1] + 4 * s], [sh[0] + 2 * s * d, sh[1] + 6 * s]], true, .8);
    ctx.fill();
  }
  return { LK, HAIR_STR, EYE, stand, shoulderOf, headOf, desk, panel, papyrusN, tipOn, toW, bundle, mangal, horse, rider, cloakBack };
})();

(() => {
  const O = window.s1ortak, FR = MAR.FR;
  // P001 · orta · A01-0.3 · İlk kare (kapı C1): A01@Kandil kandil parlar; A01@yazıyor kalem iner, satır başlar; A01@kendine baş hafifçe eğilir
  // (MAR.sceneC1 ile aynı, yalnız satır ilerlemesi plan sonuna bağlandı: kapıdaki P.t1 tanımsızdı)
  plan('P001', (ctx, st) => {
    const t = st.t, u = st.p, tK = PE('P001', 0), tY = PE('P001', 1), tKe = Wd('A01', 'kendine');
    baseT(ctx); camAt(ctx, lerp(1000, 1010, E.sine(u)), lerp(560, 600, E.sine(u)), lerp(1.06, 1.14, E.sine(u)));
    MAR.cadir(ctx, t, { br: lerp(.25, 1, ramp(t, tK - .1, tK + .9, E.io2)), write: ramp(t, tY - .2, tY + .5, E.io2), nod: .06 * ramp(t, tKe - .2, tKe + .6, E.io2), lines: .35 + .25 * ramp(t, tY, st.end, E.lin) });
  });
  // P003 · geniş · A03 · Çadır geri çekilmiş (kapı C2): A03@Marcus baş kalkar; A03@ihanet kapı kanatları şişer, alev eğilir. Kamera C1'den geniş (geri çekilir)
  plan('P003', (ctx, st) => {
    const t = st.t, u = st.p, tM = PE('P003', 0), tI = PE('P003', 1);
    baseT(ctx); camAt(ctx, lerp(1010, 990, E.sine(u)), lerp(575, 560, E.sine(u)), lerp(.96, .9, E.sine(u)));
    const gust = ramp(t, tI - .2, tI + .5, E.io2) * (1 - .6 * ramp(t, tI + .8, tI + 2.2, E.io2));
    MAR.cadir(ctx, t, { br: 1, write: 1 - ramp(t, st.at, st.at + .6, E.io2), up: ramp(t, tM - .3, tM + .8, E.io2), gust, lines: 1 });
  });
  // P021 · yakın · C06@soğuğa · Marcus pelerine sarınmış, masada az ekmek, kandil.
  //   C06@yiyor: ekmekten küçük parça koparır (yakın el ekmekten ağza doğru, bükük); C06@geceleri: kapı aralığında gece mavisi koyulaşır (zemin açık)
  plan('P021', (ctx, st) => {
    const t = st.t, u = st.p, tY = PE('P021', 0), tG = PE('P021', 1), fl = MAR.C_FL;
    baseT(ctx); camAt(ctx, lerp(900, 915, E.sine(u)), lerp(560, 548, E.sine(u)), lerp(1.62, 1.68, E.sine(u)));
    const door = [1250, 1640];
    MAR.tentInterior(ctx, t, { FL: fl, eave: 360, door, mat: [520, 1300] });
    // gece: kapı aralığı lacivert-krem koyulaşır (çarpma; siyah değil)
    const night = .25 + .6 * ramp(t, tG - .2, tG + 1.6, E.io2);
    ctx.save(); ctx.beginPath(); ctx.moveTo(door[0], fl); ctx.lineTo(door[0] + 40, 350); ctx.lineTo(door[1] - 40, 350); ctx.lineTo(door[1], fl); ctx.closePath(); ctx.clip();
    ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = `rgba(92,100,150,${night.toFixed(3)})`; ctx.fillRect(door[0], 340, door[1] - door[0], fl - 340); ctx.restore();
    const lampX = 1150, lampY = fl - 266;
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, lampX + 60, lampY - 40, 760, 'rgba(255,214,150,.5)'); ctx.restore();
    // koparma: yakın el ekmekte → küçük parçayla göğüs önüne (ağız hizasının altında); öteki el pelerinin içinde (kucakta)
    const br = ramp(t, tY - .3, tY + .5, E.io2), lift = ramp(t, tY + .5, tY + 1.4, E.io2) * (1 - ramp(t, tY + 3.2, tY + 4.2, E.io2));
    const DY = fl - 236, loaf = [880, DY - 34];
    const hN = lerp2(lerp2([828, DY - 40], [loaf[0] - 20, loaf[1] - 4], br), [812, DY - 112], lift);
    let fRef = null;
    const R = O.desk(ctx, t, { write: 0, up: .7, lk: MAR.LK_MAR, hN, hF: [790, DY + 30], handN: 'fist', handF: 'fist', pen: false, scroll: false, ink: false,
      onDesk: (c) => {
        // ekmek: yuvarlak somun (yarım), koparılan yerde açık iç; tabla üstünde
        c.fillStyle = '#9A6A3A'; c.beginPath(); c.ellipse(loaf[0] + 20, loaf[1] + 6, 46, 26, 0, PI, TAU); c.lineTo(loaf[0] + 66, loaf[1] + 8); c.fill();
        c.fillStyle = '#B88450'; c.beginPath(); c.ellipse(loaf[0] + 20, loaf[1] - 2, 34, 14, 0, PI, TAU); c.fill();
        if (br > .6) { c.fillStyle = '#E2C890'; c.beginPath(); c.ellipse(loaf[0] - 22, loaf[1] + 2, 6, 12, .2, 0, TAU); c.fill(); }
        // tas (su): pişmiş toprak, iç yüzü görünür (kâse okunur, kupa değil)
        c.fillStyle = '#8A5634'; c.beginPath(); c.ellipse(1110, DY - 22, 26, 9, 0, 0, TAU); c.fill(); c.fillStyle = '#5A3A24'; c.beginPath(); c.ellipse(1110, DY - 24, 20, 6, 0, 0, TAU); c.fill();
        MAR.scrollOnDesk(c, 990, 1060, DY - 2, 1);
      },
      // pelerin: gövdeyi ve omzu saran kalın yün (yakın koldan önce çizilir: el pelerinin içinden çıkar; uzak kol altında kalır)
      preArm: (G, J) => G.at([0, 0], J.T, () => {
        G.part(c => spline(c, [[3.4, -33.4], [-3.6, -34.2], [-9.6, -28.6], [-11.4, -16], [-10.6, -3], [-5, 2.6], [3.6, 1], [7.4, -8], [8.6, -20], [7.6, -28.4]], true, .85), { fill: '#4A2E24' });
        G.cut(c => { c.moveTo(-6.5, -28); c.quadraticCurveTo(-8.6, -16, -6.5, -2); }, .3); G.cut(c => { c.moveTo(1.5, -31); c.quadraticCurveTo(-2.4, -18, 2, -3); }, .26);
        G.cut(c => { c.moveTo(4.6, -29.6); c.quadraticCurveTo(6.4, -22, 5.2, -14); }, .24);
      }) });
    // koparılan parça elde
    if (br > .6) { const h = hN; ctx.fillStyle = '#B88450'; ctx.beginPath(); ctx.ellipse(h[0] + 10, h[1] - 4, 9, 7, .3, 0, TAU); ctx.fill(); }
    MAR.oilLamp(ctx, lampX, lampY, 1.25, t, { br: 1, R: 200 });
  });
  // P027 · yakın · C12 · Marcus kalemi kaldırır, başı hafif eğik. C12@soyguncu: kalem durur, kandil kıpırdar. Ağız düz.
  plan('P027', (ctx, st) => {
    const t = st.t, u = st.p, tS = PE('P027', 0);
    baseT(ctx); camAt(ctx, lerp(905, 895, E.sine(u)), lerp(520, 530, E.sine(u)), lerp(1.75, 1.85, E.sine(u)));
    // kalem kalkar (yazmadan havaya), 'soyguncu'da donar; öncesinde küçük duraksamalı kıpırtı
    const lift = ramp(t, st.at, st.at + 1.2, E.io2), stop = ramp(t, tS - .1, tS + .2, E.io2);
    const tt = lerp(t, tS, stop); // durduktan sonra kalemin kıpırtısı donar
    const gust = ramp(t, tS - .05, tS + .35, E.io2) * (1 - ramp(t, tS + .6, tS + 1.8, E.io2));
    MAR.cadir(ctx, t, { br: 1, write: (1 - lift) * .9 + .08 * Math.sin(tt * 2.1) * (1 - stop), up: .25 * lift, nod: .1 * lift, gust: gust * .8, lines: 1 });
  });
})();
