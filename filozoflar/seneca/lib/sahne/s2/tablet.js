// TABLET seti, SAHİP-2: P029, P042. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Fresk yardımcıları: SEN.* (lib/sen.js). Her şey IIFE içinde.
// YEREL KOPYA (rapora yazıldı): SEN.waxTablet / yTipOn / yWrite / tablet sağ kanat satırlarını sabit (De clementia) tutuyor.
//   Burada aynı gövdeler satırları parametre alan kopyalar olarak duruyor (wax, tipOn, write, scene). Değişen: satırlar, 'stop' (kalem durur), kamera kalemi izler.
// Latince yalnız Seneca'nın kalemi; kamu malı özgün metin kaynak/metin/11_seneca_latince.txt:
//   P029 De vita beata XVII.2 (satır 019): "Cur non ad praescriptum tuum cenas?" (eleştirmenin sorusu, Seneca'nın kendi kitabında)
//   P042 Ep. 104.1–2 (satır 088, 091–092): sol kanat "Paulina mea retinente exire perseveravi"; sağ "nam cum sciam spiritum illius in meo verti, incipio ut illi…"
'use strict';
(() => {
  const PLM = new DOMMatrix().translate(470, 520).scale(1, .58).rotate(-9); // SEN Y_PL ile aynı düzlem
  const LH = 40, LS = .3, DY = 66, X0 = 30;
  function tipOn(lines, li, p) { const L = SEN.latin(lines[li]), x = 520 + X0 + SEN.dipX(L, LH, p), n = [...L].length; return [x, 40 + li * DY + LH * .5 + Math.sin(p * n * PI * 2) * LH * .25]; }
  // T: satır zamanları; stop: kalem bu anda durur (ilerleme donar, kalem kalkıp havada bekler)
  function write(t, lines, T, t0, stop) {
    const te = stop != null ? Math.min(t, stop) : t;
    const prog = lines.map((_, i) => T[i] ? clamp((te - T[i][0]) / (T[i][1] - T[i][0])) : 0);
    let li = 0; for (let i = 0; i < T.length; i++) if (te >= T[i][0]) li = i;
    const p = prog[li];
    let tip = tipOn(lines, li, p), lift = 0;
    if (p >= 1 && li < T.length - 1) { const nx = tipOn(lines, li + 1, 0), u = ramp(te, T[li][1], T[li + 1][0], E.io2); tip = lerp2(tip, nx, u); lift = Math.sin(u * PI) * .6; }
    if (te < T[0][0]) { const u = ramp(te, t0, T[0][0], E.io2); tip = lerp2([760, 120], tipOn(lines, 0, 0), u); lift = 1 - u; }
    if (li === T.length - 1 && p >= 1) lift = ramp(te, T[li][1], T[li][1] + .8, E.io2) * .7;
    if (stop != null && t > stop) lift = Math.max(lift, ramp(t, stop, stop + .45, E.out2) * .85) + Math.sin((t - stop) * 2.2) * .04; // havada bekler (hafif titrer)
    return { prog, tip, lift };
  }
  function wax(ctx, left, right, prog) {
    const M0 = ctx.getTransform(); ctx.save(); ctx.setTransform(M0.multiply(PLM));
    ctx.fillStyle = 'rgba(40,24,14,.35)'; ctx.fillRect(14, 24, 1040, 460);
    for (const [x0, lines, pr] of [[0, left, null], [520, right, prog]]) {
      ctx.fillStyle = '#5A3E26'; ctx.fillRect(x0, 450, 500, 34);
      ctx.fillStyle = '#B08656'; ctx.fillRect(x0, 0, 500, 450);
      ctx.strokeStyle = '#5A3E26'; ctx.lineWidth = 3; ctx.strokeRect(x0, 0, 500, 450);
      ctx.fillStyle = '#8E5E1E'; ctx.fillRect(x0 + 26, 26, 448, 398);
      { const gg = ctx.createLinearGradient(x0, 0, x0 + 500, 450); gg.addColorStop(0, 'rgba(255,214,140,.16)'); gg.addColorStop(.55, 'rgba(255,214,140,0)'); gg.addColorStop(1, 'rgba(60,30,0,.18)'); ctx.fillStyle = gg; ctx.fillRect(x0 + 26, 26, 448, 398); }
      ctx.strokeStyle = 'rgba(60,30,0,.5)'; ctx.lineWidth = 3; ctx.strokeRect(x0 + 26, 26, 448, 398);
      const r = rng(x0 + 3); ctx.strokeStyle = 'rgba(70,40,8,.22)'; ctx.lineWidth = 2;
      for (let i = 0; i < 30; i++) { const y = 30 + r() * 390; ctx.beginPath(); ctx.moveTo(x0 + 28, y); ctx.lineTo(x0 + 470, y + (r() - .5) * 6); ctx.stroke(); }
      lines.forEach((s, i) => { const p = pr ? pr[i] : 1; if (p > 0) { dipinto(ctx, SEN.latin(s), x0 + X0 + 1.2, 40 + i * DY + LH / 2 + 1.6, LH, { col: '#4A2C08', align: 'left', p, w: .075, ls: LS, seed: 3 + i + x0 }); dipinto(ctx, SEN.latin(s), x0 + X0, 40 + i * DY + LH / 2, LH, { col: '#EDCB82', align: 'left', p, w: .045, ls: LS, seed: 3 + i + x0 }); } });
    }
    ctx.fillStyle = '#5A3E26'; for (const y of [110, 340]) { ctx.beginPath(); ctx.ellipse(510, y, 16, 10, 0, 0, TAU); ctx.fill(); ctx.strokeStyle = '#3A2614'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(494, y); ctx.lineTo(526, y); ctx.stroke(); }
    ctx.restore();
  }
  // sahne: kucakta tablet (SEN.tablet'in kucak zemini), kamera kalemi yavaşça izler. o.under (tabletten önce), o.over (elden sonra) dünyada çizer
  function scene(ctx, t, u, o) {
    const { prog, tip, lift } = write(t, o.right, o.T, o.t0, o.stop);
    baseT(ctx);
    const tw = SEN.yPl(tip[0], tip[1]), mid = SEN.yPl(o.midX ?? 750, 200);
    const fx = lerp(mid[0], tw[0], o.follow ?? .45) + lerp(-20, 20, E.sine(u)), fy = lerp(mid[1], tw[1], o.follow ?? .45) + 40;
    camAt(ctx, fx, fy, lerp(o.z[0], o.z[1], E.sine(u)));
    SEN.brushRect(ctx, -400, -400, 2800, 2000, '#D8CBAE', 511, { dens: .5 });
    { const r = rng(9); for (let i = 0; i < 18; i++) { const x = -500 + i * 170 + r() * 80, w = 50 + r() * 70; ctx.fillStyle = 'rgba(120,96,64,.22)'; ctx.beginPath(); ctx.moveTo(x - 700, -300); ctx.bezierCurveTo(x - 300, 100 + i * 9, x + 100, 700, x + 700, 1100 + (i % 3) * 90); ctx.lineTo(x + 700 + w, 1100 + (i % 3) * 90); ctx.bezierCurveTo(x + 100 + w, 700, x - 300 + w, 100 + i * 9, x - 700 + w * .6, -300); ctx.fill();
      ctx.strokeStyle = 'rgba(90,66,40,.45)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(x - 700, -300); ctx.bezierCurveTo(x - 300, 100 + i * 9, x + 100, 700, x + 700, 1100 + (i % 3) * 90); ctx.stroke(); } }
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, o.lightX ?? 900, o.lightY ?? 500, 800, `rgba(255,220,160,${(o.light ?? .5).toFixed(3)})`); ctx.restore();
    wax(ctx, o.left, o.right, prog);
    if (o.under) o.under(ctx);
    SEN.writingHand(ctx, [tw[0], tw[1] - 16 * lift], Math.atan2(-.5, -.86) + .05 * Math.sin(t * 1.3), 1.7);
    if (o.over) o.over(ctx, tw);
  }

  // ───────────── P029 · ayrıntı · D04 · kalem durur ─────────────
  // 'zengin bir filozof': kalem eleştirmenin sorusunu (VB XVII.2) kendi kitabına kazır; 'bunu'da ikinci satır; 'savunur'da kalem durur, havada bekler.
  plan('P029', (ctx, st) => {
    const tS = PE('P029', 0), tB = Wd('D04', 'bunu');
    scene(ctx, st.t, st.p, { left: ['DE VITA BEATA'], right: ['CVR NON AD', 'PRAESCRIPTVM', 'TVVM CENAS'],
      T: [[st.at + .05, tB - .1], [tB, tB + 1.6]], t0: st.at - .6, stop: tS, z: [2.05, 2.14] });
  });

  // ───────────── P042 · ayrıntı · E09 · mektup 104; Paulina'nın elinin gölgesi ─────────────
  // 'yazıyor'da kalem başlar; 'biliyorum' NAM CVM SCIAM, 'soluğu' SPIRITVM ILLIVS, 'benimkine' IN MEO VERTI; 'onu'da dördüncü satır başlar,
  // 'kollamak'ta kalem durur. Kandil (sol üst köşe) 'soluğu'ndan sonra soluk gibi yükselip alçalır; Paulina'nın elinin gölgesi sol kanadın kenarında.
  function lampTop(ctx, x, y, t, br, k) {
    // pişmiş toprak kandil (yukarıdan, açılı), emzikte alev; br: soluk (0..1 → alev boyu ve ışık)
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k);
    ctx.fillStyle = 'rgba(40,24,14,.3)'; ctx.beginPath(); ctx.ellipse(10, 18, 92, 30, 0, 0, TAU); ctx.fill();
    ctx.fillStyle = '#8A5A3A'; ctx.beginPath(); ctx.ellipse(0, 0, 78, 40, -.1, 0, TAU); ctx.fill();
    ctx.beginPath(); ctx.moveTo(52, -22); ctx.quadraticCurveTo(110, -14, 128, 2); ctx.quadraticCurveTo(116, 18, 52, 20); ctx.fill();
    ctx.fillStyle = '#6A4228'; ctx.beginPath(); ctx.ellipse(-8, -2, 30, 15, -.1, 0, TAU); ctx.fill();
    ctx.fillStyle = '#2A1A10'; ctx.beginPath(); ctx.ellipse(-8, -2, 9, 5, -.1, 0, TAU); ctx.fill();
    const fh = (52 + 10 * Math.sin(t * 9) + 5 * Math.sin(t * 13.3)) * (.75 + .5 * br), sway = Math.sin(t * 2.2) * 6;
    ctx.globalCompositeOperation = 'lighter'; glow(ctx, 126, -fh * .5, 260 + 120 * br, `rgba(255,190,110,${(.18 + .14 * br).toFixed(3)})`); ctx.globalCompositeOperation = 'source-over';
    ctx.fillStyle = '#F6C66E'; ctx.beginPath(); ctx.moveTo(116, 0); ctx.quadraticCurveTo(110, -fh * .5, 126 + sway, -fh); ctx.quadraticCurveTo(142, -fh * .45, 136, 0); ctx.closePath(); ctx.fill();
    ctx.fillStyle = '#FFE6A8'; ctx.beginPath(); ctx.ellipse(126, -fh * .22, 5, 11, 0, 0, TAU); ctx.fill();
    ctx.restore();
  }
  function handShadow(ctx, x, y, k, a, t) {
    // ince, gevşek parmaklı el ve ön kol gölgesi (yumuşak kenar, koyu kahve: leke ya da kan değil); kalem eline uzanmaz, kanadın kenarında durur
    const lx = layer('s2el'); lx.setTransform(ctx.getTransform()); lx.translate(x, y + Math.sin(t * 1.1) * 3); lx.rotate(.32); lx.scale(k, k);
    lx.fillStyle = '#000'; lx.beginPath();
    lx.moveTo(-520, -40); lx.lineTo(-60, -34); lx.quadraticCurveTo(-20, -40, 10, -30);
    for (const [fx, fy, L] of [[10, -30, 70], [14, -12, 82], [12, 6, 74], [6, 22, 56]]) { lx.quadraticCurveTo(fx + L * .6, fy - 6, fx + L, fy + 2); lx.quadraticCurveTo(fx + L + 6, fy + 9, fx + L - 6, fy + 12); lx.quadraticCurveTo(fx + L * .5, fy + 12, fx + 4, fy + 14); }
    lx.quadraticCurveTo(-10, 46, -60, 40); lx.lineTo(-520, 52); lx.closePath(); lx.fill();
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalCompositeOperation = 'multiply'; ctx.globalAlpha = a; ctx.filter = `blur(${(7 * RS).toFixed(1)}px)`;
    ctx.drawImage(LY.s2el, 0, 0); ctx.restore();
    // çarpmadan sonra renk: sıcak koyu kahve
  }
  plan('P042', (ctx, st) => {
    const t = st.t, tY = Wd('E09', 'yazıyor'), tBi = Wd('E09', 'biliyorum'), tO = Wd('E09', 'onun'), tBe = Wd('E09', 'benimkine'), tOn = Wd('E09', 'onu', 1),
      tSo = PE('P042', 0), tK = PE('P042', 1);
    const br = ramp(t, tSo - .1, tSo + .6, E.io2) * (.5 + .5 * Math.sin((t - tSo) * TAU / 2.4 - PI / 2)); // soluk: 2,4 sn'lik yavaş yükseliş-iniş
    const T = [[tY + .1, tBi + .8], [tO, tBe - .05], [tBe, tOn - .1], [tOn, tOn + 1.8]];
    scene(ctx, t, st.p, { left: ['PAVLINA MEA', 'RETINENTE', 'EXIRE', 'PERSEVERAVI'], right: ['NAM CVM SCIAM', 'SPIRITVM ILLIVS', 'IN MEO VERTI', 'INCIPIO VT ILLI'],
      T, t0: st.at - .5, stop: tK, z: [1.5, 1.58], midX: 520, follow: .3, lightX: 520, lightY: 260, light: .45 + .25 * br,
      under: c => { const p = SEN.yPl(330, 330); handShadow(c, p[0] - 60, p[1], 1.0, .45, t); },
      over: c => { const p = SEN.yPl(330, -120); lampTop(c, p[0] - 60, p[1] - 70, t, br, 1.0); } });
  }, { over: (ctx, st) => kunye(ctx, 'Seneca, Epistulae 104', st.lt, st.d) });
})();
