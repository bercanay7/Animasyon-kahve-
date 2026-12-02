// PLATON seti, SAHİP-1: P003, P005. Bu dosyayı yalnız bu sahip değiştirir.
// Kapı D planının (sceneD/dScene) kırmızı figür hâli; yazma zamanlaması A03/A04 sözcüklerine bağlı (sok.js'teki dWrite F02'ye bağlı olduğu için burada yeniden kuruldu).
// Yazı yalnız Platon'un elinden çıkar (Yunanca büyük harf dipinto). Beyaz zemine geçiş yok (o F02'de, SAHİP-3).
'use strict';
(() => {
  // rulo (kucakta, yakın koldan önce; dScroll'un satır listesi alan hâli)
  function scroll(G, Wm, lines, prog, s) {
    const g = G.g; g.save(); g.setTransform(Wm);
    const RW = 222, RH = 252, P0 = dPl(-14, 0), P1 = dPl(RW, 0), P2 = dPl(RW, RH), P3 = dPl(-14, RH);
    G.part(c => poly(c, [P0, P1, P2, P3]), { fill: SK.clayL, cutW: 2.2 / G.LWK });
    for (const [a, b, sg] of [[P0, P3, -1], [P1, P2, 1]]) {
      const o = sg * 13, r = [[a[0] + o - 13, a[1] - 8], [a[0] + o + 13, a[1] - 8], [b[0] + o + 13, b[1] + 8], [b[0] + o - 13, b[1] + 8]];
      G.part(c => { c.moveTo(...r[0]); c.lineTo(...r[1]); c.lineTo(...r[2]); c.lineTo(...r[3]); c.closePath(); }, { fill: SK.clay, cutW: 2.2 / G.LWK });
    }
    if (G.pass === 'fig') {
      g.setTransform(Wm.multiply(new DOMMatrix([D_PL.sx, 0, D_PL.sh, D_PL.sy, D_PL.ox, D_PL.oy])));
      lines.forEach((L, i) => { if (prog[i] > 0) dipinto(g, L.s, D_X0, L.y - D_H / 2, D_H, { col: SK.ink, align: 'left', p: prog[i], w: .11, ls: D_LS, seed: 5 + i }); });
      g.setTransform(Wm);
    }
    const hp = dPl(-27, 130);
    g.translate(hp[0], hp[1]); g.rotate(-.35); g.scale(s, s);
    G.part(c => spline(c, HAND.fist), { cutW: .5 });
    if (G.pass === 'fig') { g.save(); g.globalCompositeOperation = 'destination-out'; g.lineWidth = .3; g.beginPath(); g.moveTo(1.6, 2.4); g.lineTo(-.6, 2.6); g.moveTo(1.8, 3.6); g.lineTo(-.4, 3.8); g.stroke(); g.restore(); }
    g.restore();
  }
  // kalem ucu: satır li'de oran p (düzlem koordinatı)
  const tipOn = (lines, li, p) => { const L = lines[li], x = D_X0 + dipX(L.s, D_H, p), n = [...L.s].length; return [x, L.y - D_H * .5 + Math.sin(p * n * PI * 2) * D_H * .28]; };
  // Platon taburede, rulo dizlerinde (kırmızı figür, gece sırrı); tip: kalem ucu (düzlem), lift 0..1 kalemin kalkması
  function scene(ctx, t, lines, prog, tip, lift, o = {}) {
    const FL = D_FL;
    nightGlaze(ctx, { x: 820, y: 480, r: 1200, cool: 'rgba(46,60,86,.36)' });
    // duvar: seyrek derz, kandil ışığı (sağda, yerde); oda gece
    ctx.strokeStyle = 'rgba(201,112,63,.1)'; ctx.lineWidth = 2;
    for (let k = 0; k < 6; k++) { const y = 140 + k * 125; ctx.beginPath(); ctx.moveTo(-200, y); ctx.lineTo(2200, y); ctx.stroke(); }
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, 1080, FL - 40, 420, `rgba(255,170,90,${(.16 + .03 * Math.sin(t * 8.3) + .02 * Math.sin(t * 5.1)).toFixed(3)})`); ctx.restore();
    oilLamp(ctx, 1060, FL - 4, 1.5, t);
    ctx.strokeStyle = SK.clay; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-400, FL); ctx.lineTo(2400, FL); ctx.stroke();
    ctx.fillStyle = '#140B07'; ctx.fillRect(-400, FL + 2, 2800, 400);
    const tw = dPl(tip[0], tip[1]), hand = [tw[0] - 26, tw[1] - 54 - 22 * lift];
    const s = 8.4, pel = [600, FL - 192], Wm = ctx.getTransform();
    const f = { x: pel[0], y: pel[1], s, dir: 1, sty: STY.red, lk: S1.PLA, seed: 23, idle: .45,
      preArm: (G, J) => { G.drapeCol = S1.PLA.himCol; lapDrape(G, J); scroll(G, Wm, lines, prog, s); },
      p: { torso: .26 + .04 * Math.sin(t * .6), neck: .22 + (o.neck || 0), head: .55 + (o.head || 0), handN: 'fist', ankN: 0, ankF: 0, mouthFlat: true, blink: o.blink },
      ik: { fN: [800, FL - 3, 0], fF: [760, FL - 3, 0], hN: hand, hF: dPl(-20, 130) } };
    ctx.fillStyle = SK.clay; ctx.fillRect(500, FL - 186, 150, 15); ctx.fillStyle = SK.clayD; ctx.fillRect(514, FL - 171, 13, 171); ctx.fillRect(622, FL - 171, 13, 171);
    figure(ctx, f);
    if (o.arm) S1.arm(ctx, f, { sleeve: false });
    ctx.strokeStyle = '#2A1A10'; ctx.lineWidth = 3.4; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(hand[0] - 4, hand[1] + 10); ctx.lineTo(tw[0], tw[1]); ctx.stroke();
  }

  // P003 · orta · A03 · Genç Platon taburede, rulo dizlerinde; yazar. Yazı onun elinden çıkar
  //   (ara) plan başı: kalem havada, satırın üstünde kıpırdar (düşünür) · A03@yazarken: kalem ruloya değer, satır yazılır
  //   A03@andı: yeni satıra iner · A03@hastaydı: son satır yazılır: ΠΛΑΤΩΝ ΔΕ ΟΙΜΑΙ ΗΣΘΕΝΕΙ (Phaidon 59b; fırça, okunur değil)
  plan('P003', (ctx, st) => {
    const t = st.t, tY = S1.ev('P003', 0), tA = Wd('A03', 'andı'), tP = Wd('A03', 'Platon', 1), tPE = Wd('A03', 'Platon', 1, true), tSE = Wd('A03', 'sanırım', 0, true), tO = Wd('A03', 'öğrencisi');
    const L = D_LINES, NL = D_NL, LW = D_LW;
    const lw = ramp(t, tY, tA, E.lin) * .999;
    const nA = [...L[NL - 2].s].length, nB = [...L[NL - 1].s].length, N = nA + nB, k1 = 6 / N;
    const q = t < tP ? 0 : t < tPE ? k1 * ramp(t, tP, tPE, E.lin) : k1 + (1 - k1) * ramp(t, tPE, tSE + .2, E.lin);
    const pA = clamp(q * N / nA), pB = clamp((q * N - nA) / nB);
    const prog = L.map((_, k) => k < LW ? 1 : k === LW ? lw : k === NL - 2 ? pA : pB);
    const a = tipOn(L, LW, 0), aE = tipOn(L, LW, lw), b = tipOn(L, NL - 2, 0), cA = tipOn(L, NL - 2, pA), cB = tipOn(L, NL - 1, pB);
    let tip, lift = 0;
    if (t < tY) { const w = Math.sin((t - st.at) * 2.2) * 6; tip = [a[0] + 10 + w, a[1] - 26]; lift = .9 - .9 * ramp(t, tY - .5, tY, E.io2); tip = lerp2(tip, a, ramp(t, tY - .5, tY, E.io2)); }
    else if (t < tA) tip = aE;
    else if (t < tP) { const u = ramp(t, tA, tA + .9, E.io2); tip = lerp2(lerp2(aE, [b[0] + 40, b[1] - 34], u), b, ramp(t, tP - .35, tP, E.io2)); lift = Math.sin(u * PI) * .8 * (1 - ramp(t, tP - .35, tP)); }
    else if (t < tSE + .25) { if (pA < 1) tip = cA; else { const k = smooth(clamp(pB * nB / 1.6)); tip = lerp2(cA, cB, k); lift = Math.sin(k * PI) * .6; } }
    else { const u = ramp(t, tSE + .25, tSE + 1.1, E.io2); tip = lerp2(cB, [170, 150], u); lift = .35 * u; }
    // kamera: orta, yavaş yaklaşır; 'öğrencisi'nde hafif sağa (ruloya) kayar
    const u = st.p, sl = ramp(t, tO, tO + 2, E.sine);
    S1.cam(ctx, lerp(770, 750, E.sine(u)) + 10 * sl, lerp(580, 592, E.sine(u)), lerp(1.16, 1.32, E.sine(u)));
    scene(ctx, t, L, prog, tip, lift, { head: .04 * Math.sin((t - st.at) * 1.1) * (t < tY ? 1 : 0) });
  }, { over: () => {} });

  // P005 · ayrıntı · A04@Ondan · Platon'un eli ve kalem: satır satır yazı çıkar. Metin: Phaidon'un açılışı (57a, kamu malı özgün metin):
  //   "ΑΥΤΟΣ Ω ΦΑΙΔΩΝ ΠΑΡΕΓΕΝΟΥ ΣΩΚΡΑΤΕΙ…" (Kendin miydin, Phaidon, Sokrates'in yanında, zehri içtiği gün…) — "o gün odada olmayan"ın aynası
  //   A04@eliyle: kalem bir satırı bitirir ve bir alt satıra iner
  const P5 = (() => { const s = 'ΑΥΤΟΣΩΦΑΙΔΩΝΠΑΡΕΓΕΝΟΥΣΩΚΡΑΤΕΙΕΚΕΙΝΗΙΤΗΙΗΜΕΡΑΙΗΙΤΟΦΑΡΜΑΚΟΝΕΠΙΕΝΕΝΤΩΙΔΕΣΜΩΤΗΡΙΩΙ', L = [];
    for (let i = 0; i < s.length; i += 12) L.push(s.slice(i, i + 12)); return L.map((x, k) => ({ s: x, y: 22 + k * D_DY })); })();
  plan('P005', (ctx, st) => {
    const t = st.t, tE = S1.ev('P005', 0), tEE = Wd('A04', 'eliyle', 0, true), tG = Wd('A04', 'geriye');
    // satır 3 plan başından 'eliyle'ye kadar yazılır; sonra kalem satır 4'e iner ve yazmaya başlar
    const l3 = clamp(.15 + .85 * ramp(t, st.at, tEE, E.lin)), l4 = ramp(t, tEE + .55, st.end + 1.5, E.lin) * .7;
    const prog = P5.map((_, k) => k < 3 ? 1 : k === 3 ? l3 : k === 4 ? l4 : 0);
    const e3 = tipOn(P5, 3, l3), s4 = tipOn(P5, 4, 0), c4 = tipOn(P5, 4, l4);
    let tip = e3, lift = 0;
    if (t > tEE) { const u = ramp(t, tEE, tEE + .55, E.io2); tip = t < tEE + .55 ? lerp2(e3, s4, u) : c4; lift = Math.sin(u * PI) * .7; }
    // kamera: rulo ve el; 'geriye'de hafifçe satırın ucuna kayar, sonra kalemi izler
    const cx = 790 + 40 * ramp(t, tG, tE, E.sine) - 30 * ramp(t, tEE, tEE + 1.2, E.sine);
    S1.cam(ctx, cx, lerp(632, 642, st.p), lerp(2.55, 2.7, E.sine(st.p)));
    scene(ctx, t, P5, prog, tip, lift, { arm: true });
  }, { over: () => {} });
})();
