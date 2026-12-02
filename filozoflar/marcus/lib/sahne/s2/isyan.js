// ISYAN seti, SAHİP-2: P033, P034, P035, P041, P047. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Ortak takım: window.s2cadir_K (lib/sahne/s2/cadir.js): Doğu panosu (çöl paleti), Cassius, haberci, at, toz, sandık.
// Cassius: kısa düz saç, kısa sakal, kısa tunik, pelerin (Marcus'tan ayrışır: Marcus dolgun kıvırcık sakal, uzun giysi). Kan yok; öldürme yalnız uzak toz bulutunda.
'use strict';
(() => {
  const K = () => window.s2cadir_K;
  const GY = 900;
  // generalin çadırı (praetorium) ve önündeki alan
  const genTent = ctx => { MAR.rTent(ctx, 760, GY - 10, 230, 170, 0); MAR.pennant(ctx, 600, GY - 4, 300, window.FIG_T || 0, '#7E3A2A'); };
  const distantSoldiers = (ctx, t) => { const k = K();
    k.walk(ctx, 300 + (t * 22) % 400, 760, 1.2, t, 1, k.LK_SOL, { seed: 61 });
    k.stand(ctx, { x: 1620, gy: 770, s: 1.25, dir: -1, lk: k.LK_SOL, seed: 62 });
    k.stand(ctx, { x: 520, gy: 800, s: 1.35, dir: 1, lk: k.LK_SOL, seed: 63, p: { head: .12 } }); };
  // Cassius: elinde kapalı tablet (bel hizasında, iki el); up 0 başı eğik .. 1 kalkık; cape mor pelerin 0..1
  function cassius(ctx, x, s, dir, o = {}) {
    const k = K(), up = o.up ?? 1;
    return k.stand(ctx, { x, gy: GY, s, dir, lk: k.LK_CAS, seed: 31, extra: k.purpleCape(o.cape || 0), p: { neck: lerp(.32, .02, up), head: lerp(.28, -.02, up), handN: 'fist', handF: 'fist', ...(o.p || {}) },
      hands: o.hands || ((sh) => { const tb = [sh[0] + dir * 9 * s, sh[1] + 24 * s]; o._tb = tb; return [tb, [tb[0] + dir * 3 * s, tb[1] + s]]; }) });
  }
  const tablet = (ctx, p, s, dir) => { ctx.save(); ctx.translate(p[0], p[1]); ctx.rotate(dir * -.25); ctx.fillStyle = '#6E5034'; ctx.fillRect(-5 * s, -4 * s, 10 * s, 7 * s); ctx.strokeStyle = '#3E2A18'; ctx.lineWidth = .5 * s; ctx.strokeRect(-5 * s, -4 * s, 10 * s, 7 * s); ctx.restore(); };

  // P033 · geniş · D02 · Doğu: kum rengi tepeler, ordu kampı; general Avidius Cassius çadır önünde
  //   D02@175: kamera generale iter; 'orduların'da arkada asker yürür; D02@Cassius: general başını tabletten kaldırır
  plan('P033', (ctx, st) => {
    const t = st.t, u = st.p, t175 = PE('P033', 0), tC = PE('P033', 1);
    baseT(ctx); ctx.fillStyle = MAR.FR.red; ctx.fillRect(0, 0, W, H);
    const push = ramp(t, t175 - .2, tC + .6, E.io2);
    camAt(ctx, lerp(960, 1060, push), lerp(530, 640, push), lerp(.97, 1.45, push) + .02 * E.sine(u));
    const up = ramp(t, tC - .2, tC + .7, E.io2);
    K().eastPanel(ctx, t, { figs: c => { distantSoldiers(c, t); genTent(c); const o = { up }; cassius(c, 1100, 3.0, 1, o); tablet(c, o._tb, 3.0, 1); } });
  });

  // P034 · orta · D03 · Atlı haberci gelir; general mor pelerin alır
  //   'haber'de atlı sağdan gelir, durur; D03@ölmüş: haberci başını eğer; D03@ilan: askerler sırasız toplanır (kollar aşağıda); general pelerini omzuna alır
  plan('P034', (ctx, st) => {
    const t = st.t, u = st.p, tO = PE('P034', 0), tI = PE('P034', 1), tH = Wd('D03', 'haber');
    baseT(ctx); ctx.fillStyle = MAR.FR.red; ctx.fillRect(0, 0, W, H);
    camAt(ctx, lerp(1180, 1200, E.sine(u)), lerp(650, 640, E.sine(u)), lerp(1.55, 1.62, E.sine(u)));
    const arr = ramp(t, st.at, tH + 1.4, E.out2), hx = lerp(1900, 1480, arr), wk = 1 - ramp(t, tH + .9, tH + 1.6, E.io2);
    const bow = ramp(t, tO - .1, tO + .6, E.io2) * (1 - .5 * ramp(t, tO + 2, tO + 3, E.io2));
    const cape = ramp(t, tI - .1, tI + 1.0, E.io2), g = ramp(t, tI - .6, tI + 1.0, E.io2), up = ramp(t, st.at, st.at + .6, E.io2);
    K().eastPanel(ctx, t, { figs: c => { const k = K();
      genTent(c);
      // toplanan askerler: farklı yerlerden yürüyüp dağınık durur, yüzler generale (değmez, sıra yok)
      [[700, 860, 1, 2.5, 71, 250], [920, 960, 1, 2.9, 72, 330], [560, 800, 1, 2.2, 73, 200]].forEach(([x1, gy, d, s, sd, L]) => {
        const dd = L * g, x = x1 - d * L * (1 - g);
        if (g > 0) k.walk(c, x, gy, s, t, d, k.LK_SOL, { dist: dd, stand: ramp(t, tI + .6, tI + 1.0, E.io2), seed: sd, alpha: clamp(g * 3) });
      });
      // general: pelerin elinde katlı; 'ilan'da yakın el omza gider, pelerin sırta açılır
      const s = 2.9, o = { up, cape, p: { handN: 'fist' } };
      o.hands = sh => { const tb = [sh[0] + 9 * s, sh[1] + 24 * s]; o._tb = tb; const nh = lerp2(tb, [sh[0] + 3 * s, sh[1] + 4 * s], Math.sin(cape * PI)); return [nh, [tb[0] + 3 * s, tb[1] + s]]; };
      cassius(c, 1080, s, 1, o);
      if (cape < .5) { c.fillStyle = k.PURPLE; c.beginPath(); c.ellipse(o._tb[0] + 6, o._tb[1] + 10, 18 * (1 - cape), 9, .2, 0, TAU); c.fill(); }
      k.rider(c, hx, GY + 10, 1.3, -1, (1900 - hx) / 40, wk, k.LK_HAB, { bow, seed: 22 });
    } });
  }, { mb: 4 });

  // P035 · yakın · D04 · General ikinci haberciyi dinler; yüzü dönmez
  //   general sırtı habercide (kampa bakar); D04@ölmemiş: ikinci haberci gelir; 'öğreniyor'da baş hafifçe iner; D04@dönmüyor: kampa doğru yürür
  plan('P035', (ctx, st) => {
    const t = st.t, u = st.p, tM = PE('P035', 0), tD = PE('P035', 1), tO = Wd('D04', 'öğreniyor');
    baseT(ctx); ctx.fillStyle = MAR.FR.red; ctx.fillRect(0, 0, W, H);
    camAt(ctx, lerp(1060, 1040, E.sine(u)), lerp(690, 700, E.sine(u)), lerp(2.35, 2.45, E.sine(u)));
    const arr = ramp(t, tM - .3, tM + 1.5, E.out2), go = ramp(t, tD - .3, st.end + .5, E.lin);
    K().eastPanel(ctx, t, { figs: c => { const k = K();
      genTent(c);
      const s = 2.9, nod = .14 * ramp(t, tO - .2, tO + .8, E.io2);
      if (go <= 0) cassius(c, 1000, s, -1, { cape: 1, up: 1, p: { neck: .02 + nod, head: nod }, hands: sh => [[sh[0] - 3 * s, sh[1] + 29 * s], [sh[0] + 2 * s, sh[1] + 29 * s]] });
      else { const d = go * 420; k.walk(c, 1000 - d, GY, s, t, -1, k.LK_CAS, { dist: d, stand: 1 - ramp(t, tD - .3, tD + .3, E.io2), seed: 31, extra: k.purpleCape(1) }); }
      // ikinci haberci (yaya): sağdan gelir, generalin arkasında durur, konuşur (ağız)
      const hx = lerp(1450, 1230, arr);
      k.walk(c, hx, GY, s * .98, t, -1, k.LK_HAB, { dist: (1450 - hx), stand: arr >= 1 ? 1 : 0, seed: 24, p: { mouthOpen: arr >= 1 && t < tD ? .25 * (.5 + .5 * Math.sin(t * 9)) : 0, neck: .04 } });
    } });
  }, { mb: 4 });

  // P041 · geniş · E02 · Doğu yolu, uzak siluet: yaya general, iki atlı yaklaşır
  //   'yolda'da general yolda yürür; E02@yüzbaşının: atlılar yaklaşır; E02@bitirmiş: toz bulutu, figürler tozda kaybolur (kan yok, şiddet görünmez)
  plan('P041', (ctx, st) => {
    const t = st.t, u = st.p, tY = PE('P041', 0), tB = PE('P041', 1), tS = Wd('E02', 'saldırısına');
    baseT(ctx); ctx.fillStyle = MAR.FR.red; ctx.fillRect(0, 0, W, H);
    camAt(ctx, lerp(960, 1000, E.sine(u)), lerp(540, 560, E.sine(u)), lerp(.97, 1.04, E.sine(u)));
    const ride = ramp(t, tY - .6, tS + .8, E.lin), dz = ramp(t, tS + .2, tB + .3, E.io2), vanish = ramp(t, tB - .2, tB + 1.4, E.io2);
    K().eastPanel(ctx, t, { road: true, camp: false, figs: c => { const k = K();
      const gx = 960 + (t - st.at) * 6, gw = (t - st.at) * 6;
      const al = 1 - vanish;
      if (al > 0) {
        k.walk(c, gx, 650, .9, t, 1, k.LK_CAS, { dist: gw, stand: ramp(t, tS - .3, tS + .2, E.io2), seed: 31, alpha: al });
        for (const [i, sx, sy] of [[0, 1330, 960], [1, 1450, 990]]) { const x = lerp(sx, 1010 + i * 60, ride), y = lerp(sy, 668 + i * 8, ride), kk = lerp(.75, .42, ride);
          k.rider(c, x, y, kk, -1, (sx - x) / 18 + i, 1 - .6 * ramp(t, tS, tS + .6, E.io2), k.LK_SOL, { seed: 25 + i, alpha: al }); }
      }
      k.dust(c, t, 1020, 670, 360, dz * (1 - .35 * ramp(t, tB + 2, st.end + 1, E.io2)), 8);
    } });
  }, { over: (ctx, st) => kunye(ctx, 'Cassius Dio 72.27', st.lt, st.d), mb: 4 });

  // P047 · orta · E08 · Suriye: bir komutan çadırda sandığı bulur, açmadan götürür
  //   'Başka'da komutan çadıra girer; E08@komutanı: sandığın başında durur, eğilip bakar; E08@kaldırdı: kapalı sandığı kaldırır, kapıya yürür (araclar/hareket)
  function syrDoor(ctx, t, x0, x1, FL, top) {
    ctx.save(); ctx.beginPath(); ctx.moveTo(x0, FL); ctx.lineTo(x0 + 40, top); ctx.lineTo(x1 - 40, top); ctx.lineTo(x1, FL); ctx.closePath(); ctx.clip();
    const g = ctx.createLinearGradient(0, top, 0, FL); g.addColorStop(0, '#D8CCB0'); g.addColorStop(1, '#EAD6A4'); ctx.fillStyle = g; ctx.fillRect(x0, top, x1 - x0, FL - top);
    ctx.fillStyle = '#D2B47C'; ctx.beginPath(); ctx.moveTo(x0, top + 170); ctx.quadraticCurveTo((x0 + x1) / 2, top + 120, x1, top + 160); ctx.lineTo(x1, FL); ctx.lineTo(x0, FL); ctx.fill();
    ctx.fillStyle = '#DCC08A'; ctx.fillRect(x0, top + 250, x1 - x0, FL - top - 250);
    ctx.restore();
    for (const ex of [x0, x1]) { ctx.fillStyle = MAR.TN.cD; ctx.beginPath(); ctx.moveTo(ex - 30, top - 4); ctx.quadraticCurveTo(ex + (ex === x0 ? 40 : -40) + Math.sin(t * 1.3) * 6, (top + FL) / 2, ex - 30, FL); ctx.lineTo(ex + 30, FL); ctx.lineTo(ex + 30, top - 4); ctx.fill(); }
  }
  plan('P047', (ctx, st) => {
    const t = st.t, u = st.p, tK = PE('P047', 0), tL = PE('P047', 1);
    baseT(ctx); camAt(ctx, lerp(960, 1000, E.sine(u)), lerp(560, 550, E.sine(u)), lerp(1.02, 1.08, E.sine(u)));
    const FL = 900;
    MAR.tentInterior(ctx, t, { FL, eave: 380 });
    syrDoor(ctx, t, 1460, 1800, FL, 380);
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 1630, 640, 700, 'rgba(255,224,170,.45)'); ctx.restore();
    // sehpa ve kapalı sandık
    const k = K(), s = 6.2, cyB = FL + 40 - 190, enter = ramp(t, st.at, tK - .2, E.out2), lift = ramp(t, tL - .3, tL + .4, E.io2), go = ramp(t, tL + .4, st.end + .6, E.lin);
    ctx.fillStyle = '#5A4030'; ctx.fillRect(900 - 130, cyB, 260, 16); for (const lx of [900 - 118, 900 + 98]) ctx.fillRect(lx, cyB + 14, 20, FL + 40 - cyB - 14);
    const look = ramp(t, tK - .2, tK + .6, E.io2) * (1 - lift);
    if (lift <= 0) {
      const x = lerp(260, 640, enter);
      k.walk(ctx, x, FL + 40, s, t, 1, k.LK_KOM, { dist: x - 260, stand: ramp(t, tK - .6, tK - .1, E.io2), seed: 51, p: { neck: .05 + .3 * look, head: .25 * look } });
      k.chest(ctx, 900, cyB, 1.6, 0);
    } else {
      const d = go * 760, x = 640 + 120 * lift + d;
      let cp = [x + 14 * s, cyB - 30 * lift];
      cp = lerp2([900, cyB], cp, lift);
      const hR = [cp[0] + 120, cp[1] - 69], hL = [cp[0] - 110, cp[1] - 69];
      k.walk(ctx, x, FL + 40, s, t, 1, k.LK_KOM, { dist: d, stand: 1 - ramp(t, tL + .3, tL + .7, E.io2), seed: 51, ik: { hN: lerp2([x + 10 * s, cyB - 40], hR, 1), hF: hL }, p: { neck: .08 } });
      k.chest(ctx, cp[0], cp[1], 1.6, 0);
    }
  }, { mb: 4 });
})();
