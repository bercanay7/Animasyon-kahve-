// kostum.js (Ölümsüzlük, motor yükseltmesi 9 Aralık): 1920'ler figür kurucusu = gövde + kostüm parçaları.
// Kurallar (CLAUDE.md): ana figür koyu siluet; gövde kutu değil (omuz, bel, kalça kıvrımı); kollar ayrı yol; karikatür birleşimi yok (beyaz göz yok).
// Birim: s = boy (px); ayak tabanı (x, y); f = ±1 bakış yönü. Kişiler (kim): her planda aynı siluet.
//   elina: kısa dalgalı saç + taç bandı, kürk etol, uzun koyu eldiven, uzun ince açık gece elbisesi (etekte genişler)
//   kristina: kısa saç + yanda kurdele, diz altı sade elbise, açık ton
//   prus: fötr + uzun palto, iri, dik · gregor: şapkasız, yana taranmış saç, ince takım · janek: genç, ince, şapkasız, kısa ceket
//   hauk: yaşlı, eğik, baston, gözlük · avukat: gözlük, tıknaz · katip: kulakta kalem, koltukta dosya
// Gölge: o.golge = { tip: 'zemin' | 'duvar', isik: [x, y] (ışık kaynağı, dünya koordinatı), a, uzun, duvarY }
'use strict';
const KOSTUM = (() => {
  const TAU = Math.PI * 2;
  const KIM = {
    elina: { tur: 'k', sac: 'dalga', bant: true, etol: true, eldiven: true, elbise: 'gece', ton: .08, elbiseTon: .56, boy: 1 },
    kristina: { tur: 'k', sac: 'kurdele', elbise: 'kisa', ton: .1, elbiseTon: .58, boy: .9 },
    prus: { tur: 'e', sapka: 'fotr', palto: true, ton: .07, omuz: 1.12, boy: 1.04 },
    gregor: { tur: 'e', sac: 'yana', ton: .1, omuz: 1.0, boy: 1.02 },
    janek: { tur: 'e', sac: 'yana', ton: .12, omuz: .9, boy: .96, ince: true },
    hauk: { tur: 'e', sac: 'kel', gozluk: true, baston: true, egik: .16, ton: .14, omuz: .95, boy: .92 },
    avukat: { tur: 'e', sac: 'kel', gozluk: true, tiknaz: true, ton: .1, omuz: 1.05, boy: .97 },
    katip: { tur: 'e', sac: 'yana', kalem: true, dosya: true, ton: .13, omuz: .95, boy: .95 },
    adam: { tur: 'e', sac: 'yana', ton: .1, omuz: 1.0, boy: 1 },
  };
  // kol açıları: [omuz (0 = aşağı, + öne), dirsek (göreli)]; eski adlar eşlenir
  const KOL = { yan: [.08, .05], onde: [.35, .9], kaldir: [2.6, .3], yaz: [.7, 1.2], isaret: [1.45, .05], uzat: [1.35, .1], tut: [.45, 1.1], yanak: [.5, 2.4], egik: [-.05, .1], cep: [.15, .5], dans: [2.2, .3] };
  function tut(G, a, b, w0, w1, el = 0) {   // ayrı uzuv yolu: konik, uçta el (mitten)
    const dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy) || 1, nx = -dy / L, ny = dx / L;
    const P = G.pathOf([[a[0] + nx * w0 / 2, a[1] + ny * w0 / 2], [(a[0] + b[0]) / 2 + nx * (w0 + w1) / 4 * 1.04, (a[1] + b[1]) / 2 + ny * (w0 + w1) / 4 * 1.04], [b[0] + nx * w1 / 2, b[1] + ny * w1 / 2],
      [b[0] + dx / L * w1 * .5, b[1] + dy / L * w1 * .5], [b[0] - nx * w1 / 2, b[1] - ny * w1 / 2], [(a[0] + b[0]) / 2 - nx * (w0 + w1) / 4, (a[1] + b[1]) / 2 - ny * (w0 + w1) / 4], [a[0] - nx * w0 / 2, a[1] - ny * w0 / 2], [a[0] - dx / L * w0 * .5, a[1] - dy / L * w0 * .5]], true, .6);
    if (el) { const h = [b[0] + dx / L * el * .9, b[1] + dy / L * el * .9]; P.moveTo(h[0] + el * .55, h[1]); P.ellipse(h[0], h[1], el * .55, el * .75, Math.atan2(dy, dx) - Math.PI / 2, 0, TAU); }
    return P; }

  function figur(G, o) {
    const k = { ...KIM[o.kim || 'adam'], ...(o.ek || {}) }, g = G.g, f = o.f || 1, s = o.s * (k.boy || 1), X = o.x, Y = o.y, t = o.t || 0;
    const kad = k.tur === 'k', lean = (o.lean || 0) + (k.egik || 0), otur = o.poz === 'otur';
    const cl = Math.cos(lean), sl = Math.sin(lean);
    const T = (x, y) => [X + x * s * f, Y + y * s];
    const hipY = otur ? -.3 : -.5, HP = [0, hipY];
    const UB = (x, y) => { const dx = x, dy = y - hipY; return T(dx * cl - dy * sl, hipY + dy * cl + dx * sl * .3); };   // üst gövde kalçadan öne eğilir (lean > 0)
    const om = (k.omuz || 1) * (kad ? .82 : 1), tk = k.tiknaz ? 1.15 : 1, inc = k.ince ? .88 : 1;
    const arka = [], on = [], yuz = [];   // arka: arka kol/bacak; on: gövde vb.
    // bacaklar
    const ph = o.walk ?? null, sw = ph == null ? 0 : Math.sin(ph * TAU);
    if (kad) {
      const ay = k.elbise === 'gece' ? -.03 : -.2;
      for (const d of [-1, 1]) { const a = [d * .025, hipY + .05], b = otur ? [.22, -.04] : [d * .03 + sw * d * .05, -.015];
        if (!(k.elbise === 'gece' && !otur)) on.push(tut(G, T(...a), T(...b), .04 * s, .022 * s));
        on.push(G.pathOf([[b[0] - .018, b[1] - .02], [b[0] + .05, b[1] - .006], [b[0] + .055, b[1] + .015], [b[0] - .02, b[1] + .015]].map(p => T(...p)), true, .5));   // topuklu pabuç
        if (!otur) on.push(G.pathOf([[b[0] - .02, b[1]], [b[0] - .012, b[1]], [b[0] - .014, b[1] + .015], [b[0] - .022, b[1] + .015]].map(p => T(...p)), true, .3)); }
    } else {
      for (const d of [-1, 1]) { const ka = otur ? [.2 + d * .01, hipY - .01] : [d * .035 + sw * d * .07, -.26], an = otur ? [.2 + d * .02, -.02] : [d * .035 + sw * d * .12, -.02];
        const hp = [d * .04 * tk, hipY + .02]; (d < 0 ? arka : on).push(tut(G, T(...hp), T(...ka), .07 * s * tk * inc, .055 * s * inc), tut(G, T(...ka), T(...an), .055 * s * inc, .045 * s * inc));
        on.push(G.pathOf([[an[0] - .03, an[1] - .02], [an[0] + .07, an[1] - .015], [an[0] + .08, an[1] + .02], [an[0] - .035, an[1] + .02]].map(p => T(...p)), true, .5)); }   // ayakkabı
    }
    // gövde (kutu değil: omuz, göğüs, bel, kalça)
    const sh = -.8, w = .1 * om * tk;
    let govde;
    if (kad) govde = G.pathOf([[-w, sh], [-.02, sh - .012], [.02, sh - .012], [w, sh], [w * .95, -.7], [w * .68, -.6], [w * .78, -.5], [w * .8, hipY]].map(p => UB(...p)).concat([[-w * .8, hipY], [-w * .78, -.5], [-w * .68, -.6], [-w * .95, -.7]].map(p => UB(...p))), true, .55);
    else govde = G.pathOf([[-w, sh], [-.025, sh - .015], [.025, sh - .015], [w, sh], [w * .98, -.72], [w * .8, -.6], [w * .86 * tk, -.5], [w * .95 * tk, k.palto ? -.2 : -.42], [-w * .95 * tk, k.palto ? -.2 : -.42], [-w * .86 * tk, -.5], [-w * .8, -.6], [-w * .98, -.72]].map(p => UB(...p)), true, .55);
    // elbise
    let elbise = null;
    if (kad) { const eg = k.elbise === 'gece', alt = eg ? -.01 : -.22, gen = eg ? .17 : .12, a2 = otur ? -.3 : alt;
      elbise = otur ? G.pathOf([[-w * .9, -.55], [w * .9, -.55], [.1, hipY], [.3, hipY + .02], [.3, -.18], [.12, -.16], [-.06, hipY + .04]].map(p => UB(...p)), true, .5)
        : eg ? G.pathOf([[-w * .82, sh + .02], [-.03, sh + .025], [0, sh + .07], [.03, sh + .025], [w * .82, sh + .02], [w * .8, -.66], [w * .62, -.56], [w * .74, -.45], [.075, -.3], [.09, -.15], [gen * .8, a2 + .02], [gen, a2], [-gen * 1.1, a2], [-gen * .85, a2 + .03], [-.08, -.2], [-.075, -.3], [-w * .74, -.45], [-w * .62, -.56], [-w * .8, -.66]].map(p => UB(...p)), true, .45)
        : G.pathOf([[-w * .9, -.62], [w * .9, -.62], [w * .85, -.45], [.075, -.3], [.09, -.15], [gen * .8, a2 + .02], [gen, a2], [-gen * 1.1, a2], [-gen * .85, a2 + .03], [-.08, -.2], [-.075, -.3], [-w * .85, -.45]].map(p => UB(...p)), true, .5); }
    // baş ve boyun
    const nk = UB(.005, -.835), hc = UB(.012, -.9 + (o.egil || 0));
    on.push(tut(G, UB(.002, -.8), nk, .042 * s, .036 * s));
    const bas = G.pathOf([[-.05, .005], [-.048, -.04], [-.02, -.062], [.025, -.058], [.048, -.035], [.052, -.012], [.062, .006], [.054, .014], [.056, .024], [.05, .034], [.046, .046], [.03, .056], [.008, .06], [-.016, .052], [-.04, .034]].map(([x, y]) => [hc[0] + x * s * f, hc[1] + y * s]), true, .8);
    // kollar (ayrı yol): arka kol önce, ön kol sonra
    const kol = (nm, aci, arkaMi) => { let [a1, a2] = Array.isArray(aci) ? aci : (KOL[aci] || KOL.yan); if (!Array.isArray(aci) && aci === 'yan') { a1 = .1; a2 = .04; } const sp = UB(arkaMi ? -w * .86 : w * .86, sh + .022), u = .17, l = .15; if (arkaMi) { a1 = -a1; }
      const el = [sp[0] + Math.sin(a1) * u * s * f, sp[1] + Math.cos(a1) * u * s], wr = [el[0] + Math.sin(a1 + a2) * l * s * f, el[1] + Math.cos(a1 + a2) * l * s];
      const p1 = tut(G, sp, el, (kad ? .042 : .056) * s * inc, (kad ? .03 : .044) * s * inc), p2 = tut(G, el, wr, (kad ? .03 : .044) * s * inc, (kad ? .022 : .034) * s * inc, (kad ? .022 : .028) * s);
      return { p1, p2, sp, el, wr, a: a1 + a2 }; };
    const kA = kol('a', o.kolB ?? (kad ? [.06, .05] : 'yan'), true), kO = kol('o', o.kol ?? (kad ? [.1, .1] : 'yan'), false);
    // gölge (tek kaynak): bütün koyu yolların kayık/uzun kopyası, figürden önce
    const yollar = [...arka, kA.p1, kA.p2, ...on, govde, bas, kO.p1, kO.p2].concat(elbise ? [elbise] : []);
    if (o.golge) golge(G, o, yollar, X, Y, s);
    // çizim: arka kol, bacaklar, gövde/elbise, baş, ön kol
    const ton = o.v ?? k.ton;
    g.fillStyle = G.gri(Math.min(.3, ton + .04)); for (const P of [...arka, kA.p1, kA.p2]) g.fill(P); if (k.eldiven) { g.fillStyle = G.gri(.62); g.fill(kA.p1); g.fillStyle = G.gri(.04); g.fill(kA.p2); }
    g.fillStyle = G.gri(ton); for (const P of on) g.fill(P); g.fill(govde);
    if (elbise) { g.fillStyle = G.gri(o.elbise ?? k.elbiseTon ?? .5); g.fill(elbise); g.strokeStyle = G.gri(.06); g.lineWidth = Math.max(2, s * .005); g.stroke(elbise);
      if (k.elbise === 'gece') { g.strokeStyle = G.gri(.85, .6); g.lineWidth = Math.max(1.5, s * .003); g.beginPath(); for (let i = 0; i < 3; i++) { const a = UB(-.04 + i * .03, -.55), b = UB(-.06 + i * .05, -.06); g.moveTo(...a); g.lineTo(...b); } g.stroke(); } }   // gece elbisesi: ince parıltı kıvrımları
    if (!kad && !k.palto) { g.fillStyle = G.gri(.82); g.fill(G.pathOf([[-.03, sh - .005], [.03, sh - .005], [0, -.67]].map(p => UB(...p)), true, .2)); g.fillStyle = G.gri(.06); g.fill(G.pathOf([[-.008, sh + .005], [.008, sh + .005], [.006, -.69], [0, -.675], [-.006, -.69]].map(p => UB(...p)), true, .2)); }   // gömlek V + kravat
    if (k.palto) { g.fillStyle = G.gri(ton * .8); g.fill(G.pathOf([[-w * 1.05, sh + .01], [w * 1.05, sh + .01], [w * 1.12, -.5], [w * 1.2, -.18], [-w * 1.15, -.18], [-w * 1.1, -.5]].map(p => UB(...p)), true, .5));
      g.strokeStyle = G.gri(.3, .8); g.lineWidth = s * .004; g.beginPath(); g.moveTo(...UB(.01, sh)); g.lineTo(...UB(.02, -.2)); g.stroke(); }   // palto ve önü
    g.fillStyle = G.gri(ton); g.fill(bas);
    // saç / şapka
    const H = (pts, sm = .7) => G.pathOf(pts.map(([x, y]) => [hc[0] + x * s * f, hc[1] + y * s]), true, sm);
    if (k.sac === 'dalga') { g.fill(H([[-.066, .05], [-.072, .0], [-.064, -.05], [-.03, -.074], [.02, -.074], [.052, -.056], [.064, -.028], [.05, -.03], [.03, -.048], [-.005, -.05], [-.03, -.03], [-.038, .0], [-.045, .03], [-.05, .055]]));
      g.strokeStyle = G.gri(.32, .9); g.lineWidth = s * .004; g.beginPath(); for (const [a, b] of [[-.062, .03], [-.066, -.01], [-.056, -.045]]) { g.moveTo(hc[0] + a * s * f, hc[1] + b * s); g.quadraticCurveTo(hc[0] + (a + .012) * s * f, hc[1] + (b + .012) * s, hc[0] + (a + .002) * s * f, hc[1] + (b + .02) * s); } g.stroke();
      if (k.bant) { g.strokeStyle = G.gri(.88); g.lineWidth = s * .006; g.beginPath(); g.moveTo(hc[0] - .056 * s * f, hc[1] - .02 * s); g.quadraticCurveTo(hc[0] - .005 * s * f, hc[1] - .066 * s, hc[0] + .052 * s * f, hc[1] - .04 * s); g.stroke(); } }   // taç bandı (ince açık çizgi)
    else if (k.sac === 'kurdele') { g.fill(H([[-.06, .04], [-.064, -.03], [-.03, -.066], [.02, -.066], [.05, -.045], [.055, -.025], [.03, -.04], [-.01, -.04], [-.035, -.01], [-.04, .04]]));
      g.fillStyle = G.gri(.6); g.fill(H([[-.06, -.03], [-.09, -.05], [-.088, -.005], [-.062, -.012]], .5)); g.fillStyle = G.gri(ton); }
    else if (k.sac === 'yana') { g.fill(H([[-.052, -.005], [-.05, -.045], [-.02, -.068], [.03, -.064], [.054, -.04], [.04, -.045], [.0, -.05], [-.03, -.03], [-.04, .0]])); }
    if (k.sapka === 'fotr') { g.fillStyle = G.gri(ton * .8); g.fill(H([[-.1, -.035], [-.06, -.045], [-.05, -.1], [-.02, -.115], [.025, -.105], [.04, -.112], [.055, -.095], [.06, -.045], [.11, -.035], [.1, -.022], [-.09, -.022]], .55));
      g.fillStyle = G.gri(.32); g.fill(H([[-.052, -.05], [.058, -.05], [.058, -.04], [-.052, -.04]], .2)); }   // fötr: geniş kenar + bant
    if (k.gozluk) { g.strokeStyle = G.gri(.34); g.lineWidth = s * .003; g.beginPath(); g.moveTo(hc[0] - .03 * s * f, hc[1] - .01 * s); g.lineTo(hc[0] + .022 * s * f, hc[1] - .008 * s); g.ellipse(hc[0] + .036 * s * f, hc[1] - .006 * s, .013 * s, .008 * s, 0, 0, TAU); g.stroke(); }   // gözlük: koyu ince çerçeve + sap (beyaz göz okunmasın)
    // kollar ön ve kostüm parçaları
    g.fillStyle = G.gri(ton); for (const P of [kO.p1, kO.p2]) g.fill(P); if (k.eldiven) { g.fillStyle = G.gri(.62); g.fill(kO.p1); g.strokeStyle = G.gri(.06); g.lineWidth = Math.max(1.5, s * .003); g.stroke(kO.p1); g.fillStyle = G.gri(.04); g.fill(kO.p2); }   // çıplak üst kol (açık) + opera eldiveni (koyu)
    if (false) {
      for (const kk of [kA, kO]) { const m = [(kk.sp[0] * .35 + kk.el[0] * .65), (kk.sp[1] * .35 + kk.el[1] * .65)]; const dx = kk.el[0] - kk.sp[0], dy = kk.el[1] - kk.sp[1], L = Math.hypot(dx, dy) || 1, nx = -dy / L * .022 * s, ny = dx / L * .022 * s; g.beginPath(); g.moveTo(m[0] - nx, m[1] - ny); g.lineTo(m[0] + nx, m[1] + ny); g.stroke(); } }
    if (k.etol) { g.fillStyle = G.gri(.04); const ust = [], alt = [];   // kürk etol: omuz kavsini izleyen tüylü şerit + önden sarkan tek uç
      for (let i = 0; i <= 14; i++) { const u = i / 14, x = lerp(-w * 1.12, w * 1.12, u), b = Math.sin(u * Math.PI); ust.push(UB(x, sh + .045 - b * .05 + (i % 2 ? -.008 : .004))); alt.push(UB(x * .96, sh + .085 - b * .02 + (i % 2 ? .01 : 0))); }
      g.fill(G.pathOf([...ust, ...alt.reverse()], true, .5));
      g.fill(G.pathOf([UB(-w * .7, sh + .06), UB(-w * .82, -.6), UB(-w * .78, -.46), UB(-w * .58, -.44), UB(-w * .42, -.6), UB(-w * .38, sh + .07)], true, .6)); }
    if (k.baston) { const p = kO.wr; g.strokeStyle = G.gri(.06); g.lineWidth = s * .011; g.beginPath(); g.moveTo(...p); g.lineTo(p[0] + s * .04 * f, Y); g.stroke(); g.beginPath(); g.arc(p[0] - s * .01 * f, p[1] - s * .01, s * .02, Math.PI, 0); g.stroke(); }
    if (k.dosya || o.dosya) { const p = UB(-.06, -.62); g.fillStyle = G.gri(.88); g.fillRect(p[0] - s * .07, p[1] - s * .06, s * .1, s * .13); g.strokeStyle = G.gri(.2); g.lineWidth = 2; g.strokeRect(p[0] - s * .07, p[1] - s * .06, s * .1, s * .13); }
    if (k.kalem) { g.strokeStyle = G.gri(.85); g.lineWidth = s * .006; g.beginPath(); g.moveTo(hc[0] - .03 * s * f, hc[1] + .0 * s); g.lineTo(hc[0] + .02 * s * f, hc[1] - .035 * s); g.stroke(); }
    if (o.mektup) { const p = kO.wr; g.save(); g.translate(...p); g.rotate(-.2 * f); g.fillStyle = G.gri(.94); g.fillRect(-s * .02, -s * .06, s * .07, s * .09); g.restore(); }
    if (o.tut) { const p = kO.wr; g.save(); g.translate(...p); g.rotate(o.tutA ?? -.3); g.fillStyle = G.gri(.9); g.fillRect(-s * .005, -s * .04, s * .055, s * .04); g.restore(); }
    return { hc, el: kO.wr, elA: kA.wr, T, UB, HB: (x, y) => [hc[0] + x * s * f, hc[1] + y * s] };
  }
  // tek kaynaklı gölge: zemin (ayaktan ışığın tersine uzar, yassı) ya da duvar (büyük, ışıktan uzağa)
  function golge(G, o, yollar, X, Y, s) { const gl = o.golge, g = G.g, L = gl.isik || [X - 600, Y - 600], a = gl.a ?? .55;
    g.save(); g.globalAlpha = a; g.fillStyle = G.gri(.02);
    if (gl.tip === 'duvar') { const k = gl.k ?? 1.5, dx = (X - L[0]) * (k - 1) * .5 + (gl.dx ?? 0), dy = gl.dy ?? -s * .1; g.translate(X + dx, Y + dy); g.scale(k, k); g.translate(-X, -Y); }
    else { const shx = (X - L[0]) / Math.max(80, Y - L[1]) * (gl.uzun ?? 1.2), sq = gl.sq ?? .22; g.transform(1, 0, -shx, -sq, shx * Y, Y * (1 + sq)); }   // zemin: ayaktan ışığın tersine uzar
    for (const P of yollar) g.fill(P);
    g.restore(); }
  // sert ışık: tek kaynak; ışık konisi (parlak) + oda karanlığı; kaynak [x, y], yön açısı, genişlik
  function sertIsik(G, x, y, r, o = {}) { const g = G.g; g.save(); g.globalCompositeOperation = 'multiply'; const dk = g.createRadialGradient(x, y, r * .15, x, y, r); dk.addColorStop(0, G.gri(1)); dk.addColorStop(.55, G.gri(o.orta ?? .8)); dk.addColorStop(1, G.gri(o.koyu ?? .22)); g.fillStyle = dk; g.fillRect(-500, -500, 2500, 2100); g.restore();
    if (o.koni) { const [a0, a1] = o.koni; g.save(); g.globalAlpha = o.koniA ?? .35; g.fillStyle = G.gri(1); g.beginPath(); g.moveTo(x, y); g.arc(x, y, r * 1.4, a0, a1); g.closePath(); g.fill(); g.restore(); } }
  return { figur, golge, sertIsik, KIM, KOL };
})();
