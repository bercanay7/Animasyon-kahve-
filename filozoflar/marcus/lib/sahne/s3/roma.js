// ROMA seti, SAHİP-3: P056, P057. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. SAHİP-3 ortakları: window.s3m (atina.js).
// "Sekiz" kalabalığı: kalkık kollar selam okunmasın: dirsekler bükük, avuçlar açık, el omuzdan yukarı ama öne uzanmaz, her elin yüksekliği farklı; düz kol yok.
'use strict';
(() => {
  const O = new Proxy({}, { get: (_, k) => window.s3m[k] });
  const F = MAR.FR;
  const GY = 900, RO = { x0: 1240, x1: 1700, top: 640 }; // meydan zemini, kürsü (rostra)
  // meydan: gök, arkada tapınak cephesi ve revak, sağda kürsü
  const forum = (ctx, t) => {
    const g = ctx.createLinearGradient(0, -300, 0, GY); g.addColorStop(0, '#B9C6C6'); g.addColorStop(1, '#E6DABC'); ctx.fillStyle = g; ctx.fillRect(-600, -600, 3200, GY + 600);
    const r = rng(56); ctx.fillStyle = 'rgba(246,240,226,.6)';
    for (let i = 0; i < 5; i++) { const cx = ((r() * 2400 + t * 6) % 2600) - 300, cy = 40 + r() * 160; ctx.beginPath(); ctx.ellipse(cx, cy, 140, 12, 0, 0, TAU); ctx.fill(); }
    // tapınak cephesi (solda, uzak): basamaklar, sütunlar, alınlık (sütunlar arası gölge; tek yatay + tek dikey artısı yok)
    const tx = -60, tw = 760, ty = 760;
    ctx.fillStyle = '#E3D6B8'; for (let i = 0; i < 4; i++) ctx.fillRect(tx - 20 - i * 14, ty + i * 14, tw + 40 + i * 28, 14);
    ctx.fillStyle = 'rgba(120,90,60,.3)'; ctx.fillRect(tx, ty - 330, tw, 330);
    ctx.fillStyle = '#E9DEC4'; for (let i = 0; i < 7; i++) { const cx = tx + 30 + i * (tw - 60) / 6; ctx.fillRect(cx - 18, ty - 330, 36, 330); }
    ctx.fillRect(tx - 20, ty - 372, tw + 40, 44);
    ctx.beginPath(); ctx.moveTo(tx - 30, ty - 372); ctx.lineTo(tx + tw / 2, ty - 470); ctx.lineTo(tx + tw + 30, ty - 372); ctx.closePath(); ctx.fill();
    ctx.fillStyle = F.redD; ctx.beginPath(); ctx.moveTo(tx + 30, ty - 380); ctx.lineTo(tx + tw / 2, ty - 450); ctx.lineTo(tx + tw - 30, ty - 380); ctx.closePath(); ctx.fill();
    // arka revak (orta, alçak) ve servi
    ctx.fillStyle = '#D9C8A4'; ctx.fillRect(700, 560, 1500, 200); ctx.fillStyle = F.red; ctx.fillRect(700, 540, 1500, 26);
    ctx.fillStyle = 'rgba(120,90,60,.35)'; for (let i = 0; i < 16; i++) ctx.fillRect(730 + i * 95, 580, 50, 180);
    MAR.cypressF(ctx, 1000, 770, 330, '#46523A'); MAR.cypressF(ctx, 1880, 770, 300, '#55603F');
    // meydan taşı
    MAR.brushRect(ctx, -600, 760, 3200, 900, F.floor, 561, { dens: .4 });
    ctx.strokeStyle = 'rgba(120,96,64,.22)'; ctx.lineWidth = 3; for (let y = 800; y < 1200; y += 46) { ctx.beginPath(); ctx.moveTo(-600, y); ctx.lineTo(2600, y); ctx.stroke(); }
    // kürsü (rostra): taş kaide, önde okra şerit; basamak arkada
    MAR.brushRect(ctx, RO.x0, RO.top, RO.x1 - RO.x0, GY - RO.top + 20, '#CDBB95', 562, { dens: .5 });
    MAR.brushRect(ctx, RO.x0 - 20, RO.top - 22, RO.x1 - RO.x0 + 40, 26, '#E3D6B8', 563, { strokes: false });
    MAR.brushLine(ctx, [RO.x0 + 20, RO.top + 60], [RO.x1 - 20, RO.top + 60], F.ochreD, 5, 564);
    MAR.brushLine(ctx, [RO.x0 + 20, RO.top + 78], [RO.x1 - 20, RO.top + 78], F.redD, 3, 565);
  };
  // Marcus kürsüde (ayakta, sola bakar, halka): o.talk 0..1 el işareti (dirsek bükük, avuç aşağı, göğüs hizasının altında)
  const marcusRostra = (ctx, t, o = {}) => {
    const s = o.s || 4.6, x = 1470;
    const f = O.stand(x, RO.top - 4, s, -1, MAR.LK_MAR, 571, { torso: .03, neck: .02, head: (o.head || 0), smile: o.smile || 0, mouthFlat: !(o.smile > 0), handN: 'flat' }, { idle: .5, extra: MAR.drape ? undefined : undefined });
    const tk = o.talk || 0, wv = Math.sin(t * 2.2) * .8 * tk;
    O.hands(ctx, f, [lerp(3, 10, tk), lerp(10, 2 + wv, tk)], [-2, 10]);
    O.fig(ctx, f);
  };
  // kalabalık: dağınık, iki derinlik, farklı yön ve boy; hands 0..1 kollar kalkar (her figür kendi gecikmesi ve yüksekliğiyle)
  const CROWD = (() => { const r = rng(57), out = [];
    const back = [60, 210, 380, 520, 690, 860, 1010, 1160], front = [130, 320, 480, 640, 830, 990, 1150];
    back.forEach((x, i) => out.push({ x: x + (r() - .5) * 30, y: 880 + r() * 14, s: 3.4 + r() * .3, dir: r() < .8 ? 1 : -1, k: i, row: 0 }));
    front.forEach((x, i) => out.push({ x: x + (r() - .5) * 30, y: 990 + r() * 18, s: 4.6 + r() * .4, dir: r() < .85 ? 1 : -1, k: i + 8, row: 1 }));
    out.forEach(c => { c.lag = r() * .5; c.hy = 17 + r() * 5; c.hx = 8 + r() * 3; c.two = r() < .45; c.seed = 580 + c.k; c.lk = c.k % 3 === 0 ? O.LK_Y(c.k) : { ...O.LK_T[c.k % 4], himCol: ['#4A3A2C', '#55603F', '#5A3A2A', '#3E3A30'][c.k % 4] }; });
    return out.sort((a, b) => a.y - b.y); })();
  const crowd = (ctx, t, o = {}) => {
    for (const c of CROWD) {
      const up = clamp((o.hands || 0) * 1.3 - c.lag), up2 = clamp((o.hands2 || 0) * 1.3 - c.lag) * (c.two ? 1 : 0), go = o.leave || 0;
      const x = c.x + (o.away ? -go * (260 + c.k * 17) * (c.k % 2 ? 1 : .6) : 0), dir = go > .2 ? -1 : c.dir;
      const f = O.stand(x, c.y, c.s, dir, c.lk, c.seed, { neck: -.05 * up, head: -.08 * up + .04 * Math.sin(t * 1.1 + c.k), handN: up > .2 ? 'open' : 'flat', handF: up2 > .2 ? 'open' : 'flat' }, { idle: .8 });
      const sway = Math.sin(t * 2.6 + c.k) * .8 * up;
      // tek eklem hesabı: el hedefleri leğen (inik) ve omuz (kalkık, dirsek bükük) göreli
      { const { J, M } = joints(ctx, f), sh = jointPt(ctx, M, J.shoulder), hp = jointPt(ctx, M, J.hip), s = c.s;
        const dN = [hp[0] + 2 * s * dir, hp[1] + 9 * s], dF = [hp[0] - 1 * s * dir, hp[1] + 10 * s];
        f.ik.hN = up > 0 ? lerp2(dN, [sh[0] + c.hx * s * dir, sh[1] - c.hy * s + sway * s], E.io2(up)) : dN;
        f.ik.hF = up2 > 0 ? lerp2(dF, [sh[0] + (c.hx + 4) * s * dir, sh[1] - (c.hy - 5) * s - sway * s], E.io2(up2)) : dF; }
      O.fig(ctx, f);
    }
  };

  // P056 · geniş · F03 · Roma, meydan: kalabalık (sırasız); Marcus kürsüde
  //   (ara) 'halka'da Marcus elini açar (bükük). F03@Sekiz: kalabalıktan eller kalkar (açık avuç, dirsek bükük, farklı yükseklik).
  //   (ara) 'elleriyle'de ikinci eller de kalkar. F03@altın: kamera Marcus'a döner.
  plan('P056', (ctx, st) => {
    const t = st.t, tS = PE('P056', 0), tAl = PE('P056', 1), tH = Wd('F03', 'halka'), tE = Wd('F03', 'elleriyle');
    const k = ramp(t, tAl - .6, tAl + 1.2, E.io2);
    baseT(ctx); camAt(ctx, lerp(lerp(860, 900, E.sine(st.p)), 1420, k), lerp(560, 520, k), lerp(1.0, 1.75, k));
    forum(ctx, t);
    marcusRostra(ctx, t, { talk: ramp(t, tH - .2, tH + .6, E.io2) * (1 - .6 * ramp(t, tS - .2, tS + .6, E.io2)), head: .04 * ramp(t, tS, tS + .5) });
    crowd(ctx, t, { hands: ramp(t, tS - .15, tS + .9, E.io2) * (1 - .35 * ramp(t, tAl, tAl + 1.2, E.io2)), hands2: ramp(t, tE - .2, tE + .8, E.io2) * (1 - ramp(t, tAl, tAl + 1.2, E.io2)) });
  }, { over: (ctx, st) => kunye(ctx, 'Cassius Dio 72.32', st.lt, st.d) });

  // P057 · yakın · F04 · Marcus gülümser (tek gülümseme yeri: kaynakta var)
  //   F04@gülümsüyor: ağız hafif kıvrılır. (ara) 'sekiz'de başını hafifçe eğer. F04@veriyor: arkada kalabalık dağılır.
  plan('P057', (ctx, st) => {
    const t = st.t, tG = PE('P057', 0), tV = PE('P057', 1), tS = Wd('F04', 'sekiz');
    baseT(ctx); camAt(ctx, lerp(1430, 1400, E.sine(st.p)), lerp(300, 310, E.sine(st.p)), lerp(2.8, 2.95, E.sine(st.p)));
    forum(ctx, t);
    // önde, kürsünün altında dinleyenlerin başları (sağa, Marcus'a bakar); 'veriyor'da dönüp sola yürürler (dağılır)
    const lv = ramp(t, tV - .2, tV + 2.4, E.lin);
    [[1150, 4.3, 0, .0], [1235, 4.0, 1, .25], [1320, 4.4, 2, .1], [1060, 4.2, 3, .4]].forEach(([x, s, k, lag]) => {
      const u = clamp((lv - lag) / (1 - lag)), y = 560 + s * 48;
      if (u <= 0) { const f = O.stand(x, y, s, 1, k % 2 ? O.LK_Y(k) : O.LK_T[k], 590 + k, { neck: -.12, head: -.1 }, { idle: .9 }); O.hands(ctx, f, [2, 9], [-1, 10]); O.fig(ctx, f); }
      else O.walk(ctx, x - 520 * E.in2(u), y, s, t + k * .3, -1, { lk: k % 2 ? O.LK_Y(k) : O.LK_T[k], seed: 590 + k, stand: 1 - clamp(u * 4) });
    });
    marcusRostra(ctx, t, { smile: 1.05 * ramp(t, tG - .1, tG + .7, E.io2), head: .06 * ramp(t, tS - .2, tS + .5, E.io2) - .04 * ramp(t, tV - .2, tV + .6, E.io2), talk: .35 });
  });
})();
