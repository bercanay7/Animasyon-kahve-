// SON seti, SAHİP-3: P046, P053, P054. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. SON: lekythos (kalan, Sokrates) ve kırmızı figür (giden, Aristoteles) yan yana; son 20 sn bitiş ekranı.
// Lekythos yardımcıları lekythos.js'ten (S3.lek), Politika sütunu politika.js'ten (S3.pol), kapalı vasiyet rulosu vasiyet.js'ten (S3.rulo).
'use strict';
(() => {
  const S3 = window.S3 = window.S3 || {};
  const io = E.io2;

  // ---------- P046 · geniş · E11 · İki rulo yan yana: Politika ve vasiyet ----------
  //   E11@vasiyet: vasiyet rulosu ışığa döner (ışık lekesi Politika'dan vasiyete kayar, rulo ışığa doğru döner ve mühür öne gelir).
  //   Ara eylem: 'söylemiyor'da Politika rulosu biraz kapanır (sağ silindir içe kayar).
  plan('P046', (ctx, st) => {
    const t = st.t, u = E.sine(st.p), tV = PE('P046', 0), tS = Wd('E11', 'söylemiyor');
    baseT(ctx); camAt(ctx, lerp(960, 975, u), lerp(540, 534, u), lerp(1.0, 1.04, u));
    lightGround(ctx, { x: 960, y: 420, r: 1400 });
    meander(ctx, -400, 2400, 64, 40, 'rgba(122,58,34,.6)');
    const FL = 830;
    ctx.fillStyle = 'rgba(160,110,70,.2)'; ctx.fillRect(-400, FL, 2800, 500);
    ctx.strokeStyle = 'rgba(122,58,34,.5)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-400, FL); ctx.lineTo(2400, FL); ctx.stroke();
    // ışık lekesi (yan pencereden; tepeden koni değil): masanın üstünde Politika'dan vasiyete kayar
    const lv = ramp(t, tV - .2, tV + .9, io), lx = lerp(760, 1230, lv);
    const g = ctx.createRadialGradient(lx, 600, 0, lx, 600, 330); g.addColorStop(0, 'rgba(255,240,205,.55)'); g.addColorStop(1, 'rgba(255,240,205,0)'); ctx.fillStyle = g; ctx.fillRect(lx - 400, 200, 800, 800);
    // masa (trapeza): kalın tabla, iki görünen ayak; kil ve koyu kontur
    ctx.fillStyle = SK.clayD; ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.6;
    for (const x of [560, 1360]) { ctx.beginPath(); ctx.moveTo(x - 18, 668); ctx.lineTo(x + 18, 668); ctx.lineTo(x + 12, FL - 4); ctx.lineTo(x - 12, FL - 4); ctx.closePath(); ctx.fill(); ctx.stroke(); }
    ctx.fillStyle = '#B87848'; ctx.beginPath(); ctx.roundRect(470, 640, 980, 30, 6); ctx.fill(); ctx.stroke();
    // Politika rulosu (açık, sütunlu; yazı küçük dipinto, kaynak: politika.js S3.POL): 'söylemiyor'da biraz kapanır
    const P = S3.pol, cl = ramp(t, tS - .1, tS + .7, io);
    const x0 = 560, xR = lerp(1010, 950, cl), y0 = 470, y1 = 628;
    P.sheet(ctx, x0, xR, y0, y1);
    ctx.save(); ctx.beginPath(); ctx.rect(x0 + 18, y0, xR - x0 - 26, y1 - y0); ctx.clip();
    ctx.translate(x0 + 34, y0 + 22); ctx.scale(.36, .36);
    const L = P.lines(S3.POL.A_ONCE + S3.POL.A);
    P.col(ctx, { x: 0, y: 0, rows: L.slice(0, 9).map(s => ({ s, p: 1 })) }); P.col(ctx, { x: 360, y: 0, rows: L.slice(9).map(s => ({ s, p: 1 })) });
    ctx.restore();
    P.cyl(ctx, x0, y0 + 8, y1 - 8); P.cyl(ctx, xR, y0 + 8, y1 - 8);
    // vasiyet: kapalı, mühürlü; ışığa döner (eğimi düzelir, mühür öne gelir)
    S3.rulo(ctx, 1220, 600 - 8 * lv, lerp(.22, -.02, lv), 300, .4 + .6 * lv);
  });

  // ---------- ikiye bölünmüş kare (P053) ve bitiş ekranı (P054) ----------
  // sol yarı: lekythos (kalan): oturan Sokrates, ayağının yanında mat kâse (kylix). Sağ yarı: kırmızı figür (giden): ayakta Aristoteles, elinde rulo.
  function solYari(ctx, t, o) { // o: {x, fl, s, head, sit}
    const L = S3.lek;
    L.lekZemin(ctx, o.fl, { x: o.x + 200, y: 420, band: o.band, bandY: o.bandY });
    const so = { x: o.x, fl: o.fl, s: o.s, dir: 1 };
    L.stoolOf(ctx, so);
    L.kylix(ctx, o.x + 30 * o.s, o.fl - 2, 24 * o.s, { tilt: .7 });
    if (o.platon) { // Tur 4: Sokrates'in yanında Platon'un rulosu (başkasının kalemi): alçak kaide üstünde açık yaprak + kamış kalem; Sokrates'in elinde değil
      const s = o.s, bx = o.x - 26 * s, by = o.fl;
      ctx.fillStyle = '#D8C29C'; ctx.strokeStyle = '#4A3020'; ctx.lineWidth = 2; ctx.fillRect(bx - 9 * s, by - 9 * s, 18 * s, 9 * s); ctx.strokeRect(bx - 9 * s, by - 9 * s, 18 * s, 9 * s);
      ctx.fillStyle = '#F2E6CC'; ctx.beginPath(); ctx.moveTo(bx - 8 * s, by - 9 * s); ctx.lineTo(bx + 8 * s, by - 10.5 * s); ctx.lineTo(bx + 8 * s, by - 17 * s); ctx.lineTo(bx - 8 * s, by - 15.5 * s); ctx.closePath(); ctx.fill(); ctx.stroke();
      ctx.fillStyle = '#D9C49A'; for (const dx of [-8, 8]) { ctx.beginPath(); ctx.roundRect(bx + dx * s - 1.2 * s, by - (dx < 0 ? 16.5 : 18) * s, 2.4 * s, 9 * s, 1 * s); ctx.fill(); ctx.stroke(); }
      ctx.strokeStyle = 'rgba(74,48,32,.7)'; ctx.lineWidth = 1.4; for (let i = 0; i < 3; i++) { ctx.beginPath(); ctx.moveTo(bx - 5 * s, by - (11.5 + i * 1.6) * s); ctx.lineTo(bx + 5 * s, by - (12.5 + i * 1.6) * s); ctx.stroke(); }
      ctx.strokeStyle = '#4A3020'; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.moveTo(bx - 3 * s, by - 9.6 * s); ctx.lineTo(bx + 9 * s, by - 13 * s); ctx.stroke();
    }
    figure(ctx, L.seat({ ...so, sit: 1, lk: L.LK_SOK_W, seed: 9, idle: o.idle ?? .5, p: { head: o.head ?? .04, neck: o.neck ?? .05, shN: .05, elN: .3, shF: .02, elF: .25 } }));
  }
  function sagYari(ctx, t, o) { // o: {x, fl, s, back}
    lightGround(ctx, { x: o.x, y: 420, r: 1100 });
    meander(ctx, o.x - 1200, o.x + 1200, 70, 34, 'rgba(122,58,34,.55)');
    ctx.fillStyle = '#D6B286'; ctx.fillRect(o.x - 1200, o.fl, 2400, 600);
    ctx.strokeStyle = 'rgba(122,58,34,.45)'; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.moveTo(o.x - 1200, o.fl); ctx.lineTo(o.x + 1200, o.fl); ctx.stroke();
    const s = o.s;
    // Tur 3 (simge: kalça hizasında yatay rulo fallik okunur): rulo göğüs hizasında, kolun önünde eğik, üst ucu yukarı (omuza doğru)
    const chestRoll = (G, J) => { const w = J.AN.wr, a = -1.15, L = 15, H = 2.8, c = Math.cos(a), sn = Math.sin(a), P = (u, v) => [w[0] + u * c - v * sn, w[1] + u * sn + v * c];
      G.part(x => { const q = [P(-L * .35, -H / 2), P(L * .65, -H / 2), P(L * .65, H / 2), P(-L * .35, H / 2)]; x.moveTo(...q[0]); for (const k of q.slice(1)) x.lineTo(...k); x.closePath(); }, { fill: SK.papyrus, cutW: .3 });
      G.paint(x => { const a1 = P(-L * .35, 0), b1 = P(L * .65, 0); x.moveTo(...a1); x.lineTo(...b1); }, SK.papyrusD, .2, false);
      if (o.seal) { const c0 = P(L * .2, 0); G.part(x => x.arc(c0[0], c0[1], 1.7, 0, TAU), { fill: SK.seal, cutW: .25 }); G.paint(x => x.arc(c0[0], c0[1], 1.05, 0, TAU), SK.sealD, .18, false); } }; // Tur 4: vasiyet (kırmızı mühür)
    figure(ctx, { x: o.x, y: o.fl - 45 * s + .5 * s, s, dir: 1, sty: STY_ARI, lk: LK_ARI, seed: 41, idle: .5, extra: chestRoll,
      p: { shN: .1, elN: .5, shF: -.05, elF: .2, handN: 'fist', mouthFlat: true, head: .02, headBack: o.back, headBackA: .1 },
      ik: { fN: [o.x + 4 * s, o.fl - 2, 0], fF: [o.x - 5 * s, o.fl - 2, 0], hN: [o.x + 7 * s, o.fl - 45 * s - 17 * s] } });
  }
  // P053 · geniş · G04 · İkiye bölünmüş kare: lekythos ve kırmızı figür, ortada boş zemin
  //   G04@hatırlasınlar: iki yarı yavaş birbirine yaklaşır (ortadaki boş zemin daralır, kapanmaz).
  //   Ara eylem: 'çelişse'de Aristoteles başını geriye, Sokrates'e çevirir; 'seni'de Sokrates başını kaldırır.
  plan('P053', (ctx, st) => {
    const t = st.t, u = E.sine(st.p), tH = PE('P053', 0), tC = Wd('G04', 'çelişse'), tSe = Wd('G04', 'seni');
    const ap = ramp(t, tH - .2, st.end + .3, E.sine), gap = lerp(440, 150, ap), L = 960 - gap / 2, R = 960 + gap / 2;
    baseT(ctx);
    ctx.fillStyle = '#E4D2B2'; ctx.fillRect(-100, -100, 2200, 1400); // ortadaki boş zemin (iki dünyanın arası)
    ctx.strokeStyle = 'rgba(122,58,34,.35)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(L + 30, 860); ctx.lineTo(R - 30, 860); ctx.stroke();
    ctx.save(); ctx.beginPath(); ctx.rect(-10, -10, L + 10, 1100); ctx.clip();
    ctx.translate(L - 720, 0); camAt(ctx, 960, 540, lerp(1.0, 1.03, u), 960, 540);
    solYari(ctx, t, { x: 380, fl: 860, s: 5.6, platon: true, head: .2 - .24 * ramp(t, tSe, tSe + .6, io), neck: .12 - .1 * ramp(t, tSe, tSe + .6, io) });
    ctx.restore();
    ctx.strokeStyle = 'rgba(74,48,32,.7)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(L, -10); ctx.lineTo(L, 1100); ctx.stroke();
    ctx.save(); ctx.beginPath(); ctx.rect(R, -10, 1940 - R, 1100); ctx.clip();
    ctx.translate(R - 1200, 0); camAt(ctx, 960, 540, lerp(1.0, 1.03, u), 960, 540);
    sagYari(ctx, t, { x: 1480, fl: 860, s: 5.6, seal: true, back: t > tC + .1 && t < st.end });
    ctx.restore();
    ctx.strokeStyle = SK.ink; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(R, -10); ctx.lineTo(R, 1100); ctx.stroke();
  });
  // P054 · orta · G05 · Bitiş ekranı: lekythos Sokrates solda küçük; orta-sağ ve üst boş (YouTube bitiş ekranı öğeleri)
  //   G05@Sokrates: Sokrates başını kaldırır. Son 20 sn (DUR − 20 = 366,2'den sonra) hareket sürer ama yavaştır; olaylar son sözcüğe ('ekranda') bağlı:
  //   +4 sn bakış yükselir (ekrana), +7 sn biraz geri iner; +10 sn eli dizinde kayar, +16,5 sn geri gelir; +13 sn başı bir an eğilir, kalkar. Işık çok yavaş kayar.
//   En uzun eylemsiz aralık ≈ 3,5 sn.
  //   Üst bant (meander) yok: üst boş. Sokrates sol altta: x < 560, baş y ≈ 560 (altyazı bandının üstünde).
  plan('P054', (ctx, st) => {
    const t = st.t, tS = PE('P054', 0), tE = Wd('G05', 'ekranda', 0, true);
    const lift = ramp(t, tS, tS + .8, io), look = ramp(t, tE + 4, tE + 6, E.sine) * (1 - .6 * ramp(t, tE + 7, tE + 8.5, E.sine)), hand = ramp(t, tE + 10, tE + 12, E.sine) * (1 - ramp(t, tE + 16.5, tE + 18, E.sine)), nod = Math.sin(clamp((t - tE - 13) / 2.4) * PI);
    baseT(ctx); camAt(ctx, 960, 540, lerp(1.0, 1.02, E.sine(st.p)));
    const L = S3.lek, FL = 862;
    whiteGround(ctx, { x: lerp(500, 820, E.sine(st.p)), y: 520, r: 1300 });
    ctx.strokeStyle = 'rgba(74,48,32,.6)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-100, FL); ctx.lineTo(2100, FL); ctx.stroke();
    const so = { x: 300, fl: FL, s: 5.2, dir: 1 };
    L.stoolOf(ctx, so);
    L.kylix(ctx, so.x + 31 * so.s, FL - 2, 26 * so.s, { tilt: .7 });
    figure(ctx, L.seat({ ...so, sit: 1, lk: L.LK_SOK_W, seed: 9, idle: .35,
      p: { head: .26 - .3 * lift - .08 * look + .1 * nod, neck: .14 - .12 * lift - .03 * look, shN: .05 + .06 * hand, elN: .3 - .1 * hand, shF: .02, elF: .25 } }));
  }, { post: { vig: .8 } });
})();
