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
  // kalabalık (başkan bulgusu sonrası): seyrek, birbirine değmez, sıra/saf yok; çoğu kolları inik BAĞIRIR (baş geriye, ağız açık, omuz kalkık).
  // Yalnız 3–4 kişi sekizi sayar: iki el yan yana, göğüs/yüz hizasında, kendi önünde (birinde beş, ötekinde üç açık parmak); dirsek bükük,
  // kol kürsüye uzanmaz, avuç kürsüye dönmez (sayanlar kürsüye sırtını ya da yanını döner, birbirine bakar). Yükseklik ve zaman farklı.
  const CROWD = (() => { const r = rng(57), out = [];
    // (x, y, ölçek, yön); yön: -1 sola (kürsüden öteye), 1 sağa (kürsüye). Arka ve ön figürlerin x'i birbirinin arasına düşer (değmez)
    const P = [[70, 862, 3.3, 1], [300, 884, 3.5, 1], [520, 856, 3.2, -1], [745, 892, 3.6, 1], [975, 868, 3.3, 1], [1160, 880, 3.4, -1],
      [185, 1000, 4.5, -1], [415, 968, 4.3, 1], [640, 1012, 4.7, -1], [870, 978, 4.4, 1], [1090, 1004, 4.6, 1]];
    const COUNT = { 2: [.0, 5, 11], 6: [.35, 7.5, 12], 8: [.7, 4.5, 11.5], 9: [1.0, 6.5, 12.5] }; // sayan: [gecikme, el yüksekliği (omuzdan yukarı, birim), ileri]
    P.forEach(([x, y, s, dir], k) => { const c = { x, y, s, dir, k, seed: 580 + k, lag: r() * .35, cnt: COUNT[k] || null };
      if (c.cnt && k === 9) c.dir = -1; // 9 sağdaki komşusuna değil, soldakine döner
      c.lk = k % 3 === 0 ? O.LK_Y(k) : { ...O.LK_T[k % 4], himCol: ['#4A3A2C', '#55603F', '#5A3A2A', '#3E3A30'][k % 4] }; out.push(c); });
    return out.sort((a, b) => a.y - b.y); })();
  // açık el (parmaklar yukarı, avuç kişinin kendine dönük): n açık parmak, kalanı kıvrık
  // iki el simetrik değil: beşli el yüz hizasında, üçlü el belirgin biçimde aşağıda ve önde, parmaklar öne yatık (dua/yakarış okunmasın)
  const fingerHand = (ctx, w, s, n, tilt) => {
    ctx.save(); ctx.translate(...w); ctx.rotate(tilt); ctx.fillStyle = MAR.STY_FR.fill; ctx.strokeStyle = MAR.STY_FR.cut; ctx.lineWidth = Math.max(1, .18 * s); ctx.lineCap = 'round';
    ctx.beginPath(); ctx.ellipse(0, -1.4 * s, 1.35 * s, 1.5 * s, 0, 0, TAU); ctx.fill();
    for (let i = 0; i < 5; i++) { const a = (i - 2) * .22, open = i < n, L = open ? 2.3 * s : .8 * s, bx = (i - 2) * .55 * s, by = -2.4 * s;
      ctx.strokeStyle = MAR.STY_FR.fill; ctx.lineWidth = .62 * s; ctx.beginPath(); ctx.moveTo(bx, by + .6 * s); ctx.lineTo(bx + Math.sin(a) * L, by - Math.cos(a) * L); ctx.stroke(); }
    ctx.restore();
  };
  const crowd = (ctx, t, o = {}) => {
    const sh0 = o.shout || 0;
    for (const c of CROWD) {
      const s = c.s, dir = c.dir, sh = c.cnt ? 0 : clamp(sh0 * 1.25 - c.lag) * (1 - .5 * clamp(o.calm || 0)), cu = c.cnt ? ramp(o.t || t, (o.tS || 0) + c.cnt[0] - .2, (o.tS || 0) + c.cnt[0] + .5, E.io2) * (1 - clamp(o.calm || 0)) : 0;
      const f = O.stand(c.x, c.y, s, dir, c.lk, c.seed, { torso: -.05 * sh, neck: -.12 * sh + .04 * cu, head: -.22 * sh + .08 * cu + .03 * Math.sin(t * 1.1 + c.k), mouthFlat: sh < .15, mouthOpen: sh > .15 ? .5 + .25 * Math.sin(t * 9 + c.k) * sh : 0, handN: cu > .3 ? 'fist' : 'flat', handF: cu > .3 ? 'fist' : 'flat' }, { idle: .8 });
      const { J, M } = joints(ctx, f), shp = jointPt(ctx, M, J.shoulder), hp = jointPt(ctx, M, J.hip);
      const lift = sh * 1.2 * s; // omuz kalkar: kollar biraz yukarı, bele
      const dN = [hp[0] + 3 * s * dir, hp[1] + 8 * s - lift], dF = [hp[0] + 1 * s * dir, hp[1] + 9 * s - lift];
      let wN = dN, wF = dF;
      if (cu > 0) { const [, hgt, fw] = c.cnt; wN = lerp2(dN, [shp[0] + fw * s * dir, shp[1] - hgt * s + 3 * s], E.io2(cu)); wF = lerp2(dF, [shp[0] + (fw + 1.5) * s * dir, shp[1] - hgt * s + 10.5 * s], E.io2(cu)); }
      f.ik.hN = wN; f.ik.hF = wF;
      O.fig(ctx, f);
      if (cu > .3) { const k = clamp((cu - .3) / .4); ctx.save(); ctx.globalAlpha *= k; fingerHand(ctx, wF, s * 1.5, 3, .75 * dir); fingerHand(ctx, wN, s * 1.5, 5, .3 * dir); ctx.restore(); }
    }
  };

  // P056 · geniş · F03 · Roma, meydan: kalabalık (sırasız); Marcus kürsüde
  //   (ara) 'halka'da Marcus elini açar (bükük). F03@Sekiz: kalabalık bağırır (baş geriye, ağız açık; kollar inik); 3–4 kişi
  //   kendi önünde iki elle sekizi sayar (sırayla, farklı yükseklikte; kürsüye dönük değil). (ara) 'elleriyle': sayanlar artar. F03@altın: kamera Marcus'a döner.
  plan('P056', (ctx, st) => {
    const t = st.t, tS = PE('P056', 0), tAl = PE('P056', 1), tH = Wd('F03', 'halka'), tE = Wd('F03', 'elleriyle');
    const k = ramp(t, tAl - .6, tAl + 1.2, E.io2);
    baseT(ctx); camAt(ctx, lerp(lerp(860, 900, E.sine(st.p)), 1420, k), lerp(560, 520, k), lerp(1.0, 1.75, k));
    forum(ctx, t);
    marcusRostra(ctx, t, { talk: ramp(t, tH - .2, tH + .6, E.io2) * (1 - .6 * ramp(t, tS - .2, tS + .6, E.io2)), head: .04 * ramp(t, tS, tS + .5) });
    crowd(ctx, t, { shout: ramp(t, tS - .15, tS + .5, E.io2), tS, calm: ramp(t, tAl + .3, tAl + 1.5, E.io2) });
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
