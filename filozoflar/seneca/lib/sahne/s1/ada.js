// ADA seti, SAHİP-1: P010, P012. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Fresk yardımcıları: SEN.* (lib/sen.js). Adanın adı yazılmaz.
// Üslup: manzara bir duvar panosu (kırmızı çerçeve, SEN.landscape ile aynı dil); kaya motorun crag'i (lib/fresk/world.js), deniz kendi fırça bantlarımız.
'use strict';
(() => {
  const FR = SEN.FR, STY_FR = SEN.STY_FR;
  const FRAME = { x0: 70, y0: 50, x1: 1850, y1: 1000 };
  function panelFrame(ctx) {
    const { x0, y0, x1, y1 } = FRAME;
    ctx.save(); ctx.fillStyle = FR.red; ctx.beginPath(); ctx.rect(-600, -600, 3200, 2400); ctx.rect(x1, y0, -(x1 - x0), y1 - y0); ctx.fill('evenodd'); ctx.restore();
    SEN.frameLines(ctx, x0 - 40, y0 - 40, x1 - x0 + 80, y1 - y0 + 80, 14, FR.cream, 3, 1301);
    SEN.frameLines(ctx, x0, y0, x1 - x0, y1 - y0, 0, FR.blackL, 5, 1305);
    SEN.frameLines(ctx, x0, y0, x1 - x0, y1 - y0, 10, FR.ochre, 3, 1309);
  }
  // deniz: soluk mavi-yeşil, yatay fırça bantları ve kayan dalga çizgileri
  function seaBands(ctx, t, yH, y1, seed = 1) {
    const g = ctx.createLinearGradient(0, yH, 0, y1); g.addColorStop(0, '#9FB2AE'); g.addColorStop(1, '#6F8A86');
    ctx.fillStyle = g; ctx.fillRect(-400, yH, 2800, y1 - yH);
    const r = rng(seed); ctx.lineCap = 'round';
    for (let i = 0; i < 46; i++) { const y = yH + 8 + Math.pow(r(), 1.4) * (y1 - yH), d = (y - yH) / (y1 - yH), L = 30 + d * 120, x = ((r() * 2600 + t * (6 + d * 18) * (r() < .5 ? 1 : -1)) % 2600 + 2600) % 2600 - 400;
      ctx.strokeStyle = `rgba(236,232,216,${(.25 + .3 * d).toFixed(3)})`; ctx.lineWidth = 2 + d * 4; ctx.beginPath(); ctx.moveTo(x, y); ctx.quadraticCurveTo(x + L / 2, y - 3 - d * 4, x + L, y); ctx.stroke(); }
  }
  function sky(ctx, yH) {
    const g = ctx.createLinearGradient(0, 0, 0, yH); g.addColorStop(0, '#B7C2BD'); g.addColorStop(1, '#E6DCC2');
    ctx.fillStyle = g; ctx.fillRect(-400, -400, 2800, yH + 400);
  }
  function gulls(ctx, t, x0, y0, n = 4) {
    ctx.strokeStyle = '#3A3026'; ctx.lineWidth = 2.6; ctx.lineCap = 'round';
    for (let i = 0; i < n; i++) { const bx = x0 + i * 90 + Math.sin(t * .3 + i) * 40 + t * 12, by = y0 + i * 26 + Math.sin(t * .7 + i * 2) * 12, f = Math.sin(t * 6 + i * 1.7) * 6;
      ctx.beginPath(); ctx.moveTo(bx - 12, by - f); ctx.quadraticCurveTo(bx - 4, by - 3, bx, by); ctx.quadraticCurveTo(bx + 4, by - 3, bx + 12, by - f); ctx.stroke(); }
  }
  function hut(ctx, x, y, s) {
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    SEN.brushRect(ctx, -60, -60, 120, 60, '#A89678', 1311, { dens: .3, strokes: false });
    ctx.strokeStyle = 'rgba(60,46,34,.6)'; ctx.lineWidth = 2; for (let i = 0; i < 4; i++) { ctx.beginPath(); ctx.moveTo(-60, -12 - i * 14); ctx.lineTo(60, -12 - i * 14); ctx.stroke(); }
    ctx.fillStyle = '#6E5A3A'; ctx.beginPath(); ctx.moveTo(-74, -58); ctx.lineTo(0, -98); ctx.lineTo(74, -58); ctx.closePath(); ctx.fill();
    ctx.fillStyle = '#3A2E22'; ctx.fillRect(14, -40, 22, 40);
    ctx.restore();
  }
  // P010 · geniş · B01 · Sürgün adası: çıplak kaya, deniz; Seneca kıyıda tek başına (denize bakar)
  //   'sarayda'da martılar kayar · B01@suçlama: büyük dalga kıyıyı döver (köpük) · 'ceza'da Seneca başını eğer · B01@sürgün: kamera yavaşça yaklaşır
  plan('P010', (ctx, st) => {
    const t = st.t, u = st.p, tS = PE('P010', 0), tG = PE('P010', 1), tC = Wd('B01', 'ceza');
    const push = ramp(t, tG - .2, tG + 1.4, E.io2);
    baseT(ctx); ctx.fillStyle = FR.red; ctx.fillRect(0, 0, W, H);
    camAt(ctx, lerp(950, 1000, E.sine(u)) + 120 * push, lerp(530, 545, E.sine(u)) + 60 * push, lerp(1.0, 1.06, E.sine(u)) + .22 * push);
    const { x0, y0, x1, y1 } = FRAME;
    ctx.save(); ctx.beginPath(); ctx.rect(x0, y0, x1 - x0, y1 - y0); ctx.clip();
    const yH = 520; sky(ctx, yH);
    const r = rng(77); ctx.fillStyle = 'rgba(246,238,222,.5)'; for (let i = 0; i < 6; i++) { const cx = ((r() * 2200 + t * (6 + r() * 5)) % 2200) - 140, cy = 140 + r() * 220; ctx.beginPath(); ctx.ellipse(cx, cy, 110 + r() * 120, 12 + r() * 10, 0, 0, TAU); ctx.fill(); }
    seaBands(ctx, t, yH, 1100, 3);
    // ada: çıplak kaya kütlesi (sol ve orta), tepede kulübe
    crag(ctx, [[-100, 1100], [-100, 520], [150, 420], [330, 330], [470, 360], [620, 300], [800, 410], [980, 470], [1120, 610], [1260, 760], [1340, 1100]], { fill: '#A08B6A', line: '#3A2E22', strataCol: 'rgba(58,44,30,.45)', seed: 9, wob: 12, lobes: 5 });
    hut(ctx, 560, 318, 1.1);
    // kıyı kayalığı: deniz seviyesinde alçak düz taş (Seneca uçurum kenarında değil, suyun yanında durur)
    crag(ctx, [[1060, 1100], [1080, 860], [1140, 806], [1250, 796], [1350, 812], [1420, 900], [1440, 1100]], { fill: '#8E7A5C', line: '#3A2E22', strataCol: 'rgba(58,44,30,.45)', seed: 21, wob: 6, lobes: 2, flat: [2, 3] });
    // kıyı: dalga çarpması ('suçlama'da büyük; köpük beyaz fırça lekeleri)
    const hit = ramp(t, tS - .1, tS + .5, E.out2) * (1 - ramp(t, tS + .6, tS + 2.2, E.io2)), base = .25 + .2 * Math.sin(t * 1.7);
    const foam = Math.max(hit, base * .5), rr = rng(5);
    ctx.fillStyle = `rgba(244,240,228,${(.85).toFixed(2)})`;
    for (let i = 0; i < 40; i++) { const a = rr(), x = 1360 + a * 200 + (rr() - .5) * 30, y = 820 + a * 120 - foam * (60 + rr() * 140) * Math.sin(a * PI + .3); ctx.globalAlpha = .4 + .5 * foam; ctx.beginPath(); ctx.ellipse(x, y, 8 + rr() * 16 * (1 + foam), 5 + rr() * 8, 0, 0, TAU); ctx.fill(); }
    ctx.globalAlpha = 1;
    // Seneca: kıyıda, tek başına, sağa (denize) bakar
    const nod = ramp(t, tC - .1, tC + .8, E.io2);
    figure(ctx, { x: 1230, y: 798 - 48 * 3.4 + 4, s: 3.4, dir: 1, sty: STY_FR, lk: SEN.LK_SEN, seed: 7, idle: .6, p: { torso: .02 + .05 * nod, neck: .05 + .2 * nod, head: .05 + .15 * nod, shN: .05, elN: .2, shF: .03, elF: .15, handN: 'flat', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true }, ik: { fN: [1244, 795, 0], fF: [1218, 795, 0] } });
    gulls(ctx, t, 1250, 230, 4);
    ctx.restore();
    panelFrame(ctx);
  });

  // P012 · ters açı · B03 · Adadan denize: kıyıya yanaşmış gemi; haberci Seneca'ya tablet getirir
  //   B03@Sekiz…: haberci kıyıdan yürür (walkScene) · 'karısı'nda tableti uzatır (dirsek bükük, omuz altında) · B03@geri: Seneca tableti açar, başını kaldırır
  //   'tahta'da Seneca gemiye döner bakar · B03@hoca: gemi yelken açar
  const LK_MES = { hairPts: HAIR_MOD, bfHair: '#17100C', noBand: true, noCurls: true, eyeS: .82, garment: 'short', khiton: { col: '#4A3A2A', edge: 1.1 }, noBelt: true };
  plan('P012', (ctx, st) => {
    const t = st.t, u = st.p, tG = PE('P012', 0), tH = PE('P012', 1), tK = Wd('B03', 'karısı'), tT = Wd('B03', 'tahta');
    baseT(ctx); ctx.fillStyle = FR.red; ctx.fillRect(0, 0, W, H);
    camAt(ctx, lerp(900, 960, E.sine(u)), lerp(560, 540, E.sine(u)), lerp(1.08, 1.14, E.sine(u)));
    const { x0, y0, x1, y1 } = FRAME;
    ctx.save(); ctx.beginPath(); ctx.rect(x0, y0, x1 - x0, y1 - y0); ctx.clip();
    const yH = 470; sky(ctx, yH); seaBands(ctx, t, yH, 1100, 8);
    // gemi: orta uzakta; yelken 'hoca'da iner (açılır)
    const sail = ramp(t, tH - .1, tH + 1.2, E.io2), sx = 520 + 40 * ramp(t, tH, st.end + 1, E.lin), sy = 600 + Math.sin(t * 1.4) * 3;
    ctx.save(); ctx.translate(sx, sy); ctx.rotate(Math.sin(t * 1.1) * .015);
    ctx.fillStyle = '#2C2520'; ctx.beginPath(); ctx.moveTo(-160, -20); ctx.quadraticCurveTo(-170, -46, -150, -60); ctx.lineTo(-140, -50); ctx.quadraticCurveTo(-140, -30, -120, -26); ctx.lineTo(120, -26); ctx.quadraticCurveTo(150, -30, 166, -54); ctx.lineTo(176, -50); ctx.quadraticCurveTo(168, -10, 140, 6); ctx.lineTo(-130, 6); ctx.closePath(); ctx.fill();
    ctx.fillRect(-4, -230, 8, 206); ctx.fillRect(-110, -228, 220, 7);
    // halatlar (direk + seren tek başına haç okunmasın): baş ve kıç ıstralyaları, seren uçlarından güverteye
    ctx.strokeStyle = '#2C2520'; ctx.lineWidth = 2.2; ctx.beginPath(); ctx.moveTo(0, -230); ctx.lineTo(-158, -56); ctx.moveTo(0, -230); ctx.lineTo(168, -50); ctx.moveTo(-110, -224); ctx.lineTo(-70, -26); ctx.moveTo(110, -224); ctx.lineTo(70, -26); ctx.stroke();
    ctx.fillStyle = '#E9DCC0'; const shH = lerp(10, 170, sail); ctx.beginPath(); ctx.moveTo(-104, -222); ctx.lineTo(104, -222); ctx.quadraticCurveTo(112 + 8 * sail, -222 + shH * .5, 98, -222 + shH); ctx.lineTo(-98, -222 + shH); ctx.quadraticCurveTo(-110 + 8 * sail, -222 + shH * .5, -104, -222); ctx.fill(); ctx.strokeStyle = '#2C2520'; ctx.lineWidth = 2.5; ctx.stroke();
    ctx.restore();
    // kıyı (kum ve taş) ve sağda ön plan kaya
    SEN.brushRect(ctx, -400, 760, 2800, 400, '#D6C49A', 1201, { dens: .4 });
    ctx.fillStyle = 'rgba(236,232,216,.7)'; ctx.beginPath(); for (let x = -400; x <= 2400; x += 20) { const y = 762 + Math.sin(x * .02 + t * 1.6) * 6; x === -400 ? ctx.moveTo(x, y) : ctx.lineTo(x, y); } ctx.lineTo(2400, 748); ctx.lineTo(-400, 748); ctx.fill();
    crag(ctx, [[1420, 1100], [1440, 860], [1560, 760], [1720, 720], [1900, 690], [2100, 700], [2100, 1100]], { fill: '#9A8466', line: '#3A2E22', strataCol: 'rgba(58,44,30,.45)', seed: 4, wob: 10, lobes: 3 });
    // haberci: yürür, durur, tableti uzatır
    const go = ramp(t, st.at, tK - .3, E.lin), mx = lerp(620, 980, go), stand = ramp(t, tK - .7, tK - .2, E.io2), give = ramp(t, tK - .2, tK + .6, E.io2) * (1 - ramp(t, tG - .1, tG + .5, E.io2));
    let mHand = null;
    walkScene(ctx, null, mx, 5.2, t, 1, { ground: { y: () => 860, a: () => 0 }, noCam: true, sty: STY_FR, lk: LK_MES, stand, lean: .04,
      p: { shN: lerp(.5, .9, give), elN: lerp(1.3, .75, give), handN: t > tG ? 'flat' : 'fist', mouthFlat: true }, onJoints: (J, M) => { mHand = jointPt(ctx, M, J.AN.wr); } });
    // Seneca: sağda, sola (habere) bakar; tableti alır, açar, başını kaldırır
    const take = ramp(t, tG - .6, tG - .1, E.io2), open = ramp(t, tG - .1, tG + .6, E.io2), up = ramp(t, tG + .2, tG + 1.0, E.io2), look = ramp(t, tT - .2, tT + .8, E.io2);
    const sS = 6.0, fS = { x: 1260, y: 860 - 48 * sS + 4, s: sS, dir: -1, sty: STY_FR, lk: SEN.LK_SEN, seed: 7, idle: .5,
      p: { torso: .06 * (1 - up), neck: .2 * (1 - up) - .12 * look, head: .15 * (1 - up) - .08 * look, handN: 'flat', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true }, ik: { fN: [1240, 857, 0], fF: [1275, 857, 0] } };
    const { J, M } = joints(ctx, fS), sh = jointPt(ctx, M, J.shoulder), hip = jointPt(ctx, M, J.hip);
    const tabS = [sh[0] - 70, sh[1] + 80], tabM = mHand ? [mHand[0] + 14, mHand[1] - 4] : tabS;
    const tab = lerp2(tabM, tabS, take);
    fS.ik.hN = lerp2([hip[0] - 14, hip[1] - 30], [tab[0] + 4, tab[1] + 6], ramp(t, tG - 1.0, tG - .4, E.io2));
    fS.ik.hF = lerp2([hip[0] + 6, hip[1] - 26], [tab[0] + 34, tab[1] + 4], ramp(t, tG - .8, tG - .2, E.io2));
    figure(ctx, fS);
    // tablet: kapalı diptik (köşeli); açılınca üst kanat menteşeden kalkar (yazı okunmaz)
    ctx.save(); ctx.translate(tab[0], tab[1]); ctx.fillStyle = '#9C7A52'; ctx.strokeStyle = FR.black; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.rect(-30, -8, 60, 10); ctx.fill(); ctx.stroke();
    ctx.save(); ctx.translate(-30, -8); ctx.rotate(-1.7 * open); ctx.beginPath(); ctx.rect(0, -10, 60, 10); ctx.fill(); ctx.stroke(); ctx.restore();
    if (open > .3) { ctx.fillStyle = '#8E5E1E'; ctx.fillRect(-26, -7, 52, 3); }
    ctx.restore();
    ctx.restore();
    panelFrame(ctx);
  });
})();
