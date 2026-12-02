// ATINA seti, SAHİP-1: P006, P015, P017, P029. Bu dosyayı yalnız bu sahip değiştirir.
// Atina dışı ve gece: Akropolis silueti, hapishane, evler, uzun surlar, Pnyx, kent kapıları. Kırmızı figür, soğuk lacivert alacakaranlık.
'use strict';
(() => {
  // uzak kent: Akropolis kayası ve tapınak, alçak damlar (A sahnesiyle aynı dil)
  function farCity(ctx, gy, o = {}) {
    crag(ctx, [[o.ax ?? 120, gy], [(o.ax ?? 120) + 120, gy - 150], [(o.ax ?? 120) + 240, gy - 185], [(o.ax ?? 120) + 580, gy - 192], [(o.ax ?? 120) + 700, gy - 160], [(o.ax ?? 120) + 800, gy]], { fill: '#3E1E10', seed: 21, wob: 6, strata: 2, lobes: 2, lw: 3 });
    temple(ctx, (o.ax ?? 120) + 420, gy - 190, .5, 8, '#8E4826', SK.ink);
    const r = rng(o.seed || 5);
    for (let i = 0; i < 30; i++) { const hx = -200 + i * 80 + r() * 30, hw = 44 + r() * 34, hh = 18 + r() * 26; ctx.fillStyle = r() < .5 ? '#2A150C' : '#341A0E'; ctx.fillRect(hx, gy - hh, hw, hh + 4); }
  }
  // ev: düz damlı, kil duvar, kapı ve pencere (kapı karanlık)
  function house(ctx, x, gy, w, h, o = {}) {
    ctx.fillStyle = o.col || '#6E331B'; ctx.fillRect(x - w / 2, gy - h, w, h);
    ctx.fillStyle = '#4A2414'; ctx.beginPath(); ctx.moveTo(x - w / 2 - 12, gy - h); ctx.lineTo(x, gy - h - 26); ctx.lineTo(x + w / 2 + 12, gy - h); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.strokeRect(x - w / 2, gy - h, w, h);
    for (let k = 1; k < 4; k++) { ctx.strokeStyle = 'rgba(14,9,7,.35)'; ctx.beginPath(); ctx.moveTo(x - w / 2, gy - h * k / 4); ctx.lineTo(x + w / 2, gy - h * k / 4); ctx.stroke(); }
    if (o.door !== false) { ctx.fillStyle = SK.ink; ctx.fillRect(x + (o.dx ?? -w * .25) - 18, gy - 72, 36, 72); }
  }

  // P006 · orta-yakın · A05 · Gece Atina: hapishane bir yanda; kamera uzaktaki bir evin yanan penceresine (Platon) kayar (işaretli canlandırma)
  //   'Ben': kamera hapishaneden başlar · 'değil': kayma başlar · A05@öğrenciye: kamera pencerede durur, lamba titrer; içeride yazan bir siluet
  plan('P006', (ctx, st) => {
    const t = st.t, tD = Wd('A05', 'değil'), tO = S1.ev('P006', 0);
    const pan = ramp(t, tD - .4, tO, E.io3), push = ramp(t, tO, st.end, E.sine);
    S1.cam(ctx, lerp(520, 1480, pan), lerp(640, 600, pan), lerp(1.45, 2.15, pan) + .12 * push + .05 * ramp(t, st.at, tD));
    S1.night(ctx, { x: 1100, y: 220, r: 1400, cool: 'rgba(40,54,80,.4)' });
    vaseStars(ctx, t, 60, 7, [0, 0, 1920, 420], [], .35);
    farCity(ctx, 700, { ax: -60 });
    ctx.fillStyle = '#120A07'; ctx.fillRect(-1000, 760, 4000, 600); ctx.strokeStyle = SK.clay; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-1000, 762); ctx.lineTo(3000, 762); ctx.stroke();
    prison(ctx, 520, 790, 1.1, t, 0);
    for (const [cx, ch] of [[860, 130], [900, 100], [1840, 120]]) cypress(ctx, cx, 766, ch);
    // evler; ortadaki evin penceresi yanar
    house(ctx, 1180, 772, 200, 120, { col: '#5A2A16' });
    house(ctx, 1500, 772, 240, 170, { col: '#6E331B', dx: -70 });
    house(ctx, 1760, 772, 170, 110, { col: '#5A2A16' });
    const wx = 1548, wy = 662, ww = 84, wh = 66, fl = .85 + .1 * Math.sin(t * 9.3) + .06 * Math.sin(t * 5.7) + .08 * ramp(t, tO, tO + .3) * Math.sin(t * 17);
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, wx, wy, 170, `rgba(255,170,90,${(.22 * fl).toFixed(3)})`); ctx.restore();
    ctx.fillStyle = `rgba(255,${Math.round(190 + 20 * fl)},120,${(.85 * fl).toFixed(3)})`; ctx.fillRect(wx - ww / 2, wy - wh / 2, ww, wh);
    // pencerede (tur 2): taburede DİK oturan genç, profil, rulo dizlerinde iki elle tutulur (koyu siluet, işaretli canlandırma); eli satır boyunca kıpırdar
    ctx.save(); ctx.beginPath(); ctx.rect(wx - ww / 2, wy - wh / 2, ww, wh); ctx.clip();
    const sF = .9, fy = wy + wh / 2 + 3, px = wx - 18, pY = fy - 27.8 * sF, wr = Math.sin(t * 2.2) * 2.5;
    const fS = { x: px, y: pY, s: sF, dir: 1, sty: STY.red, lk: S1.PLA, seed: 23, idle: .3,
      p: { torso: .06, neck: .08, head: .32, hipN: 1.45, knN: 1.42, hipF: 1.32, knF: 1.3, handN: 'fist', handF: 'fist', mouthFlat: true },
      ik: { hN: [px + 17 * sF + wr, pY - 9 * sF], hF: [px + 11 * sF, pY - 8 * sF] } };
    S1.fig(ctx, fS, 'rgba(36,16,8,.85)');
    ctx.fillStyle = '#C89A62'; ctx.fillRect(px + 7 * sF, pY - 12 * sF, 15 * sF, 4 * sF); ctx.fillStyle = 'rgba(30,14,8,.95)'; ctx.fillRect(px + 5.5 * sF, pY - 13 * sF, 2.4 * sF, 6 * sF); ctx.fillRect(px + 21 * sF, pY - 13 * sF, 2.4 * sF, 6 * sF); // rulo (açık yaprak, iki sarılı uç)
    ctx.fillStyle = 'rgba(30,14,8,.9)'; ctx.fillRect(px - 9 * sF, pY + 3 * sF, 16 * sF, 2 * sF); // tabure
    ctx.restore();
    ctx.strokeStyle = SK.ink; ctx.lineWidth = 3; ctx.strokeRect(wx - ww / 2, wy - wh / 2, ww, wh);
  }, { over: () => {} });

  // P015 · geniş · B08 · Savaşın sonu: uzun surların taşları sökülür; kent sönük
  //   (ara) B08@kaybetti: surun tepesinden taşlar düşmeye başlar · 'Yönetimi': kamera aşağı, basamaklara iner
  //   B08@otuz: basamakta oturan otuz kişilik kurul belirir (yarım daire, sırasız) · B08@akrabaları: kuruldan iki figür hafifçe aydınlanır
  // kurul: üç basamakta yarım halka (önden bakışta yay: ortadaki uzakta ve yüksekte, kenarlar önde ve alçakta); yerleşim düzensiz
  const P15Y = (ring, x) => 690 + ring * 62 + 70 * Math.pow((x - 960) / 900, 2); // basamağın üst kenarı
  const P15 = (() => { const r = rng(15), out = [];
    for (let ring = 0; ring < 3; ring++) { let x = 260 + r() * 60; const n = [9, 10, 11][ring];
      for (let i = 0; i < n; i++) { const xx = x + (r() - .5) * 40; out.push({ x: xx, y: P15Y(ring, xx), s: 1.75 + ring * .18 + r() * .14, v: Math.floor(r() * 14), pose: Math.floor(r() * 4), dir: xx < 960 ? (r() < .8 ? 1 : -1) : (r() < .8 ? -1 : 1), ph: r() * 10, k: Math.floor(r() * 30), ring });
        x += 1400 / n * (.7 + r() * .6); } }
    return out.sort((a, b) => a.ring - b.ring); })();
  plan('P015', (ctx, st) => {
    const t = st.t, tK = Wd('B08', 'kaybetti'), tY = Wd('B08', 'Yönetimi'), tO = S1.ev('P015', 0), tA = S1.ev('P015', 1), tKu = Wd('B08', 'kurul');
    const down = ramp(t, tY - .3, tO + .4, E.io3);
    const cz = lerp(1.0, 1.08, down) + .03 * ramp(t, tA, st.end, E.sine);
    S1.cam(ctx, 960, lerp(470, 600, down), cz);
    S1.night(ctx, { x: 960, y: 300, r: 1300, cool: 'rgba(36,46,66,.36)' });
    // uzak kent (sönük) ve deniz yönüne uzanan uzun sur (iki duvar yan yana; mazgallı)
    ctx.save(); ctx.globalAlpha = .7; farCity(ctx, 470, { ax: 150, seed: 9 }); ctx.restore();
    ctx.fillStyle = '#0F0806'; ctx.fillRect(-600, 470, 3200, 900);
    const wallY = 430, r = rng(3);
    for (const [y0, h, sh] of [[wallY + 40, 60, .75], [wallY, 90, 1]]) {
      ctx.fillStyle = sh < 1 ? '#4A2414' : '#6E331B'; ctx.fillRect(-600, y0, 3200, h);
      ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; for (let k = 1; k < 4; k++) { ctx.beginPath(); ctx.moveTo(-600, y0 + h * k / 4); ctx.lineTo(2600, y0 + h * k / 4); ctx.stroke(); }
      for (let x = -600; x < 2600; x += 46) { ctx.fillStyle = sh < 1 ? '#4A2414' : '#6E331B'; ctx.fillRect(x, y0 - 18, 26, 18); }
    }
    // söküm: önceden açılmış gedikler ve 'kaybetti'den sonra düşen bloklar
    const gaps = [[300, 0], [760, .4], [1240, .9], [1600, 1.4]];
    for (const [gx, d] of gaps) {
      const g = ramp(t, tK + d - .6, tK + d + 1.2, E.io2);
      ctx.fillStyle = '#0F0806'; ctx.fillRect(gx - 50, wallY - 20, 100, 30 + 70 * (.4 + .6 * g));
      for (let b = 0; b < 3; b++) { const tb = tK + d + b * .35, u = clamp((t - tb) / .9); if (u <= 0 || u >= 1) continue;
        const bx = gx - 30 + b * 26, by = wallY + E.in2(u) * 300; ctx.save(); ctx.translate(bx, by); ctx.rotate(u * (b - 1) * 1.2); ctx.fillStyle = '#6E331B'; ctx.fillRect(-14, -10, 28, 20); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.strokeRect(-14, -10, 28, 20); ctx.restore(); }
      // yerde yığılmış taşlar
      for (let b = 0; b < 4; b++) { ctx.fillStyle = '#5A2A16'; ctx.fillRect(gx - 60 + b * 30 + r() * 10, wallY + 96 + (b % 2) * 8, 26, 16); }
    }
    // basamaklar: üç taş sıra (yay)
    for (let ring = 0; ring < 4; ring++) { ctx.fillStyle = ring % 2 ? '#2A150C' : '#33190E'; ctx.beginPath();
      for (let x = -400; x <= 2400; x += 40) ctx.lineTo(x, P15Y(ring, x)); ctx.lineTo(2400, 1500); ctx.lineTo(-400, 1500); ctx.closePath(); ctx.fill();
      ctx.strokeStyle = 'rgba(201,112,63,.55)'; ctx.lineWidth = 2.4; ctx.beginPath(); for (let x = -400; x <= 2400; x += 40) ctx.lineTo(x, P15Y(ring, x)); ctx.stroke(); }
    // kurul: 'otuz'dan itibaren birer birer belirir (karışık sırayla); 'akrabaları'nda ikisi ışık alır
    const q = S1.q(cz);
    P15.forEach(c => {
      const a = ramp(t, tO + c.k * .03, tO + c.k * .03 + .35, E.lin); if (a <= 0) return;
      const { sp } = S1.crowdFig(c, 0, q, 'rgba(10,12,20,.45)');
      S1.stamp(ctx, sp, c.x, c.y - 4 * c.s + Math.sin(t * 1.3 + c.ph) * .6, a);
    });
    const L = ramp(t, tA - .1, tA + .9, E.sine);
    if (L > 0) for (const c of [P15[13], P15[20]]) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, c.x, c.y + 6 * c.s, 30 * c.s, `rgba(255,170,90,${(.3 * L).toFixed(3)})`); ctx.restore();
      const { sp } = S1.crowdFig(c, 0, q, null); S1.stamp(ctx, sp, c.x, c.y - 4 * c.s + Math.sin(t * 1.3 + c.ph) * .6, L * .8); }
  }, { over: () => {} });

  // P017 · orta-yakın · B10 · Pnyx: halk yeniden toplanır; gökyüzü açılır
  //   (ara) 'demokrasi': kürsünün önünde kalabalık belirir, ufuk ağarır · 'birkaç': kamera sağa, Sokrates'in kapısına kayar; görevli yürür
  //   B10@mahkemeye: görevli kapıya varır, elinde çağrı (sarılı rulo, yazısız)
  plan('P017', (ctx, st) => {
    const t = st.t, tDv = Wd('B10', 'devrildi'), tDm = Wd('B10', 'demokrasi'), tB = Wd('B10', 'birkaç'), tM = S1.ev('P017', 0);
    const pan = ramp(t, tB - .3, tM + .3, E.io3);
    const cz = lerp(1.25, 1.5, pan);
    S1.cam(ctx, lerp(800, 1540, pan), lerp(560, 600, pan), cz);
    const dawn = ramp(t, tDv, tDm + 1.2, E.sine);
    S1.night(ctx, { x: 900, y: 120, r: 1500, cool: `rgba(${Math.round(40 + 40 * dawn)},${Math.round(54 + 40 * dawn)},${Math.round(80 + 30 * dawn)},${(.36 + .14 * dawn).toFixed(3)})` });
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, 300, 520, 900, `rgba(200,120,70,${(.2 * dawn).toFixed(3)})`); ctx.restore();
    // Pnyx tepesi: kaya, kayaya oyulmuş basamaklı kürsü (bema)
    crag(ctx, [[-400, 820], [-100, 560], [300, 500], [900, 520], [1250, 640], [1400, 820]], { fill: '#4A2414', seed: 33, wob: 7, strata: 3, lobes: 2 });
    ctx.fillStyle = SK.clayD; ctx.fillRect(560, 470, 150, 60); ctx.fillRect(590, 440, 90, 30); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.4; ctx.strokeRect(560, 470, 150, 60); ctx.strokeRect(590, 440, 90, 30);
    // toplanan halk (sprite, ayakta; boy ve aralık düzensiz)
    const r = rng(17), q = S1.q(cz);
    for (let i = 0; i < 24; i++) { const x = 100 + (i % 12) * 95 + r() * 70 + (i >= 12 ? 40 : 0), y = 545 + (i >= 12 ? 70 : 0) + r() * 45, s = 1.5 + r() * .3, v = Math.floor(r() * 14), dir = x < 635 ? 1 : -1, k = r();
      const a = ramp(t, tDm - .3 + k * 1.6, tDm + k * 1.6 + .3, E.lin); if (a <= 0) continue;
      const lk = v % 5 === 4 ? S1.youth(v) : S1.man(v), f = S1.F(0, 0, s, dir, lk, { shN: .1, elN: .3 + (v % 3) * .2 }, { seed: v }); f.tint = 'rgba(10,12,20,.45)';
      S1.stamp(ctx, S1.spr(`p17_${v}_${dir}_${s.toFixed(2)}`, f, q), x, y - 48 * s, a); }
    // ön plan sağ: Sokrates'in evi ve kapısı (yolun kenarında)
    ctx.fillStyle = '#140B07'; ctx.fillRect(-400, 800, 3000, 600); ctx.strokeStyle = SK.clay; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(1000, 802); ctx.lineTo(2600, 802); ctx.stroke();
    ctx.fillStyle = '#6E331B'; ctx.fillRect(1640, 430, 520, 372); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.4; ctx.strokeRect(1640, 430, 520, 372);
    ctx.fillStyle = '#4A2414'; ctx.fillRect(1620, 410, 560, 24);
    for (let k = 1; k < 6; k++) { ctx.strokeStyle = 'rgba(14,9,7,.35)'; ctx.beginPath(); ctx.moveTo(1640, 430 + k * 62); ctx.lineTo(2160, 430 + k * 62); ctx.stroke(); }
    // K4 (Fable izleyici okuması): 'mahkemeye'de kapı açılır, eşikte Sokrates (kel, sakallı) çağrıyı karşılar; yürüyen görevli Sokrates sanılıyordu
    const opn = ramp(t, tM - .25, tM + .55, E.io2);
    ctx.fillStyle = '#2A150C'; ctx.fillRect(1690, 470, 150, 332);
    if (opn > 0) { ctx.fillStyle = '#0B0605'; ctx.fillRect(1690, 470, 150, 332);
      ctx.save(); ctx.beginPath(); ctx.rect(1690, 470, 150, 332); ctx.clip(); ctx.globalAlpha *= opn;
      S1.fig(ctx, S1.F(1772, 800, 3.3, -1, LK_SOK, { neck: .06, head: .04, shN: .1, elN: .35, handN: 'flat' }, { seed: 3 }), 'rgba(10,12,20,.25)'); ctx.restore();
      ctx.fillStyle = '#2A150C'; const lw = 75 * (1 - .82 * opn); ctx.fillRect(1690, 470, lw, 332); ctx.fillRect(1840 - lw, 470, lw, 332); }
    ctx.strokeStyle = SK.clay; ctx.lineWidth = 4; ctx.strokeRect(1690, 470, 150, 332);
    if (opn < .02) { ctx.strokeStyle = 'rgba(201,112,63,.4)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(1765, 476); ctx.lineTo(1765, 798); ctx.stroke(); }
    // görevli: 'birkaç'ta soldan girer, kapıya yürür, 'mahkemeye'de durur; elinde sarılı çağrı (yazısız)
    const s = 3.4, x0 = 1180, x1 = 1600, wT0 = tB - .2, d = (x1 - x0) * ramp(t, wT0, tM, E.lin), stand = t < wT0 ? 1 - ramp(t, wT0 - .3, wT0) : ramp(t, tM - .35, tM + .2, E.io2); // yürümeden önce bekler (adım ortasında donmaz)
    const lift = ramp(t, tM, tM + .6, E.outBack);
    S1.walk(ctx, x0, 800, s, 1, d, S1.man(5, { himation: false }), { stand, seed: 61,
      p: t < wT0 ? { shN: .05, elN: .3, handN: 'fist' } : { shN: lerp(Math.sin(d / (34 * s) * TAU - .35) * .36, .25 + .1 * lift, stand), elN: lerp(.3, 1.5, stand), handN: 'fist' },
      hold: { N: G => { G.part(c => c.roundRect(-1.4, 1.2, 2.8, 9, 1.2), { fill: SK.clayL, cutW: .3 }); G.paint(c => { c.moveTo(-1.4, 5.6); c.lineTo(1.4, 5.6); }, '#7A3A22', .5, false); } } });
  }, { over: () => {} });

  // P029 · geniş · C10 · Simgesel: kent kapıları; yolda yaşlı bir adam (canlandırma)
  //   (ara) C10@Sürgünü: adam yola düşer · C10@Önermedi: adam durur · C10@gençler: her kapının ışığında küçük gençler belirir
  //   C10@kovulurum: kapılar birer birer kapanır (yakından uzağa)
  const GATES = [[1450, 760, 1.25], [540, 560, .8], [990, 440, .5]]; // [x, zemin y, ölçek]
  function gate(ctx, x, gy, s, close, t, young) {
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s);
    // kapının ardındaki kent ışığı (kapanınca kesilir)
    const open = 1 - close;
    ctx.fillStyle = '#0F0806'; ctx.fillRect(-90, -230, 180, 230);
    if (open > 0) { ctx.save(); ctx.beginPath(); ctx.rect(-90 * open, -230, 180 * open, 230); ctx.clip();
      ctx.fillStyle = `rgba(232,150,84,${(.75 + .05 * Math.sin(t * 3 + x)).toFixed(3)})`; ctx.fillRect(-90, -230, 180, 230);
      ctx.fillStyle = '#8E4826'; for (let k = 0; k < 4; k++) ctx.fillRect(-80 + k * 45, -60 - (k % 2) * 30, 36, 60 + (k % 2) * 30);
      if (young > 0) for (let k = 0; k < 3; k++) { const f = S1.F(-50 + k * 46, 0, 1.3, k % 2 ? -1 : 1, S1.youth(k), { shN: .1, elN: .3 }, { seed: 70 + k, idle: .8 }); f.alpha = young; f.tint = null; S1.fig(ctx, f, 'rgba(40,16,8,.55)'); }
      ctx.restore();
      ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, 0, -100, 260, `rgba(255,160,80,${(.22 * open).toFixed(3)})`); ctx.restore(); }
    // kapı kanatları: iki yandan ortaya kapanır
    for (const sg of [-1, 1]) { const w = 90 * close; ctx.fillStyle = '#5A2A16'; ctx.fillRect(sg < 0 ? -90 : 90 - w, -230, w, 230);
      ctx.strokeStyle = SK.ink; ctx.lineWidth = 3; ctx.strokeRect(sg < 0 ? -90 : 90 - w, -230, w, 230);
      for (let k = 1; k < 4; k++) { const xx = sg < 0 ? -90 + w * k / 4 : 90 - w * k / 4; if (w > 4) { ctx.beginPath(); ctx.moveTo(xx, -226); ctx.lineTo(xx, -4); ctx.stroke(); } } }
    // kuleler ve üst kemer taşı (düz lento: darağacı ya da ters L okunmasın, iki kule simetrik)
    for (const sg of [-1, 1]) { ctx.fillStyle = '#6E331B'; ctx.fillRect(sg * 90 + (sg < 0 ? -150 : 0), -330, 150, 330); ctx.strokeStyle = SK.ink; ctx.lineWidth = 3; ctx.strokeRect(sg * 90 + (sg < 0 ? -150 : 0), -330, 150, 330);
      for (let k = 0; k < 4; k++) { ctx.fillStyle = '#6E331B'; ctx.fillRect(sg * 90 + (sg < 0 ? -150 : 0) + k * 40, -352, 26, 22); }
      for (let k = 1; k < 6; k++) { ctx.strokeStyle = 'rgba(14,9,7,.4)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(sg * 90 + (sg < 0 ? -150 : 0), -330 + k * 55); ctx.lineTo(sg * 90 + (sg < 0 ? 0 : 150), -330 + k * 55); ctx.stroke(); } }
    ctx.fillStyle = '#7A3A22'; ctx.fillRect(-90, -270, 180, 40); ctx.strokeStyle = SK.ink; ctx.strokeRect(-90, -270, 180, 40);
    ctx.restore();
  }
  plan('P029', (ctx, st) => {
    const t = st.t, tSu = Wd('C10', 'Sürgünü'), tOn = Wd('C10', 'Önermedi'), tGi = Wd('C10', 'Gittiğim'), tGe = Wd('C10', 'gençler'), tKo = S1.ev('P029', 0);
    const cz = lerp(1.0, 1.08, E.sine(st.p));
    S1.cam(ctx, lerp(940, 980, E.sine(st.p)), lerp(560, 540, E.sine(st.p)), cz);
    S1.night(ctx, { x: 1100, y: 220, r: 1400, cool: 'rgba(40,54,80,.38)' });
    vaseStars(ctx, t, 50, 12, [0, 0, 1920, 360], [], .3);
    // ufuk tepeleri ve yol (kıvrılarak uzaklaşır)
    ctx.fillStyle = '#2A150C'; ctx.beginPath(); spline(ctx, [[-400, 460], [200, 400], [700, 430], [1200, 380], [1700, 420], [2400, 440], [2400, 1400], [-400, 1400]], true, .7); ctx.fill();
    ctx.fillStyle = '#140B07'; ctx.fillRect(-400, 470, 2800, 1000);
    ctx.fillStyle = '#2E170D'; ctx.beginPath(); spline(ctx, [[1170, 432], [1200, 432], [700, 560], [600, 580], [1500, 780], [1700, 1100], [900, 1100], [1200, 790], [480, 600], [560, 545], [1120, 440]], true, .6); ctx.fill();
    // kapılar (uzaktan yakına çizilir); 'Gittiğim'de ışıkları belirginleşir, 'gençler'de gençler, 'kovulurum'da yakından uzağa kapanır
    const yng = ramp(t, tGe, tGe + .6, E.lin);
    [2, 1, 0].forEach(i => { const [x, gy, s] = GATES[i], c = ramp(t, tKo + i * .32, tKo + i * .32 + .45, E.io2), lit = .6 + .4 * ramp(t, tGi, tGi + .5);
      ctx.save(); ctx.globalAlpha *= lit; gate(ctx, x, gy, s, c, t, yng); ctx.restore(); });
    // yaşlı adam (canlandırma: Sokrates, sırtı kameraya değil, profil): 'Sürgünü'de yürür, 'Önermedi'de durur
    const s = 2.6, d = 230 * ramp(t, tSu, tOn, E.lin) + 10 * ramp(t, st.at, tSu, E.lin), stand = ramp(t, tOn - .3, tOn + .2, E.io2) + (t < tSu - .2 ? 1 - ramp(t, st.at, st.at + .1) : 0);
    S1.walk(ctx, 820, 900, s, 1, d, LK_SOK, { stand: clamp(stand), seed: 3, lean: .12, p: { head: .05 + .12 * ramp(t, tKo, tKo + .8) } });
  }, { over: () => {} });
})();
