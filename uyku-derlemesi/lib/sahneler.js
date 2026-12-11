// lib/sahneler.js: yedi geçiş (G0–G6) ve iki kapak. Her sahne SAHNE[id](ctx, t) ile çizilir; t = klibin saniyesi.
// Sözcük zamanları lib/zaman.js'ten (tools/zaman.py): Wd(id,'sözcük') = LEAD + sözcüğün başı.
// Kurallar (CLAUDE.md + istek): gece, tek sıcak ışık, koyu siluet, ani hareket yok, her plan ilk saniyeden hareketli.
(function (kok) {
  'use strict';
  const G = kok.GECE, HV = kok.HAREKET, Z = kok.ZAMAN;
  const { W, H, ramp, ease, lerp, lerpP, clamp, nz, hash, kipir } = G;
  const LEAD = Z.LEAD;
  const SURE = id => Z.gecisler[id].klip_suresi;
  function Wd(id, on, n = 0) {
    let k = 0; for (const w of Z.gecisler[id].sozcukler) if (w.w.toLocaleLowerCase('tr').startsWith(on.toLocaleLowerCase('tr'))) { if (k === n) return LEAD + w.s; k++; }
    throw new Error(`sözcük yok: ${id} ${on}`);
  }
  const Pz = (id, i) => { const p = Z.gecisler[id].ifadeler[i]; return { s: LEAD + p.s, e: LEAD + p.e }; };

  // ---------------------------------------------------------------- yardımcılar
  const ara = {};                                     // yumuşak geçiş için ekran dışı tuvaller
  function tuval(ad) { if (!ara[ad]) { const c = document.createElement('canvas'); c.width = W; c.height = H; ara[ad] = c; } return ara[ad]; }
  // iki sahne arasında yumuşak geçiş: u 0→1; ortada hafif kararma (gri değil gece)
  function gecis(ctx, A, B, u) {
    if (u <= 0) return A(ctx); if (u >= 1) return B(ctx);
    const a = tuval('a'), b = tuval('b'), ca = a.getContext('2d'), cb = b.getContext('2d');
    ca.setTransform(1, 0, 0, 1, 0, 0); cb.setTransform(1, 0, 0, 1, 0, 0);
    A(ca); B(cb);
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.globalAlpha = 1; ctx.drawImage(a, 0, 0);
    ctx.globalAlpha = ease(u); ctx.drawImage(b, 0, 0);
    ctx.globalAlpha = .35 * Math.sin(Math.PI * u); ctx.fillStyle = '#01030a'; ctx.fillRect(0, 0, W, H);
    ctx.restore();
  }
  function kamera(ctx, cx, cy, k, dx = 0, dy = 0) { ctx.translate(cx + dx, cy + dy); ctx.scale(k, k); ctx.translate(-cx, -cy); }
  // yamaçta yürüyen figür: basan ayak dünyada sabit kalsın diye her bileği yamaca göre düzelt
  function yamactaYuru(yol, t, pts, olcek, yon, o = {}) {
    const y = yol(t), X = y.x, Y0 = G.yamacY(pts, X);
    const hp = y.poz;
    const ay = hp.ayaklar.map(a => {
      const xw = X + yon * (a.bilek[0] - 40) * olcek, dy = (G.yamacY(pts, xw) - Y0) / olcek;
      const b = [a.bilek[0], a.bilek[1] + dy];
      return Object.assign({}, a, { bilek: b, diz: HV.diz(hp.kalca, b, 23, 23) });
    });
    const p = G.yuruPoz(Object.assign({}, hp, { ayaklar: ay }), y.faz, y.go, o);
    return { X, Y0, p, y };
  }
  // sabit hızlı yol: bitiş x'i verilen yere gelsin
  function yolKur(tip, tur, olcek, yon, go, t1, xSon) {
    const g = HV.yuruyus({ tip, tur });
    const y0 = HV.yuruyusYolu(g, { t0: 0, t1, x0: 0, yon, olcek, go });
    const kay = xSon - y0(t1).x;
    return t => { const r = y0(t); return Object.assign({}, r, { x: r.x + kay }); };
  }
  function kararti(ctx, a) { if (a <= 0) return; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = clamp(a, 0, 1); ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H); ctx.restore(); }
  function sis(ctx, a, renk = '6,12,28') { if (a <= 0) return; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = `rgba(${renk},${a})`; ctx.fillRect(0, 0, W, H); ctx.restore(); }

  // ---------------------------------------------------------------- ortak dünya: Sisifos'un yokuşu (G0, G1)
  const YOKUS = [[-60, 905], [380, 900], [640, 890], [900, 800], [1180, 680], [1500, 540], [1990, 400]];
  const UZAK_TEPE = [[-60, 760], [300, 720], [700, 745], [1100, 700], [1500, 730], [1990, 690]];
  const KAYA_R = 108, KAYA_X = 515;
  function yokusDunya(ctx, t, o) {
    G.gok(ctx, { ufukY: 860, pan: o.pan || 0, t, isik: { x: 1490, y: 300, r: 900, a: o.ay }, yildiz: 1 });
    ctx.save(); ctx.translate(0, o.pan || 0);
    G.ay(ctx, 1490, 300, 44, .55 + .45 * o.ay);
    G.yamac(ctx, UZAK_TEPE, '#0b1531', .06 * o.ay);
    G.yamac(ctx, YOKUS, G.R.zemin, .10 + .25 * o.ay);
    if (o.icerik) o.icerik(ctx);
    ctx.restore();
  }

  // ---------------------------------------------------------------- G0: açılış
  const G0 = (() => {
    const id = 'G0', D = SURE(id), Wk = Wd(id, 'kayasını'), Wi = Wd(id, 'iten');
    // Camus'nün "dönüş yolu": figür yokuştan kayasına iner, yanında durur, elini kayaya koyar (sözcükte ışık belirir)
    const olcek = 1.35, yon = -1, xSon = 652;
    const yol = yolKur('yuru', 1.3, olcek, yon, t => ramp(t, .2, 1.2) * (1 - ramp(t, Wk - 2.4, Wk - 1.0)), D, xSon);
    const elPoz = nefes => G.poz({ govde: .05 + nefes, bas: .08, kol: [[-.12, .05], [1.15, 1.42]], bacak: [[-.1, -.1, 0], [.12, .1, 0]] });
    return (ctx, t) => {
      const belir = ramp(t, Wk - .3, Wk + 2.2);
      ctx.save(); kamera(ctx, 640, 800, 1 + .085 * ease(t / D));
      yokusDunya(ctx, t, {
        ay: .25 + .75 * belir, icerik: c => {
          G.kaya(c, KAYA_X, 900 - KAYA_R * .9, KAYA_R, 0, .25 + .75 * belir, 1);
          const { X, Y0, p } = yamactaYuru(yol, t, YOKUS, olcek, yon, { bas: .06 });
          const el = ramp(t, Wk - 1.2, Wi + .2), nefes = .015 * Math.sin(t * 1.4);
          const q = G.karistir(p, G.yereBas(elPoz(nefes * el)), el);
          c.save(); G.yerlestir(c, X, Y0, yon, olcek); G.insan(c, q); c.restore();
        },
      });
      ctx.restore();
      sis(ctx, .30 * (1 - belir));
    };
  })();

  // ---------------------------------------------------------------- G1: kaya yuvarlanır; gök; deniz üstünde iki kanatlı siluet
  function kanatli(ctx, X, Y, olcek, t, faz, alfa = 1) {
    const cirp = Math.sin(t * 2 * Math.PI / 2.8 + faz);          // yavaş kanat çırpışı
    const p = G.poz({ kalca: [40, 80], govde: 1.28, bas: -.95, kol: [[Math.PI + .38 + .26 * cirp, Math.PI + .5 + .3 * cirp], [Math.PI + .2 + .3 * cirp, Math.PI + .34 + .34 * cirp]], bacak: [[-1.32, -1.42, 0], [-1.22, -1.38, 0]] });
    ctx.save(); ctx.globalAlpha *= alfa; G.yerlestir(ctx, X, Y, 1, olcek);
    const kanat = (k, renk) => {                                  // omuzdan ele, uçtan geriye tüy kenarı
      const [o, d, e] = k, u = [e[0] - o[0], e[1] - o[1]], L = Math.hypot(u[0], u[1]), v = [u[0] / L, u[1] / L];
      const uc = [e[0] + v[0] * 32 - 12, e[1] + v[1] * 32];
      const arka = [p.kalca[0] - 16, p.kalca[1] - 1];
      ctx.fillStyle = renk; ctx.beginPath(); ctx.moveTo(o[0], o[1]); ctx.quadraticCurveTo(d[0], d[1] - 3, e[0], e[1]); ctx.lineTo(uc[0], uc[1]);
      for (let i = 1; i <= 6; i++) {                              // tüy uçları: tırtıklı arka kenar
        const s = i / 6, q = lerpP(uc, arka, s), bomb = Math.sin(Math.PI * s) * 10;
        const nx = -(arka[1] - uc[1]), ny = arka[0] - uc[0], nl = Math.hypot(nx, ny);
        ctx.lineTo(q[0] + nx / nl * bomb * (i % 2 ? 1.25 : .8), q[1] + ny / nl * bomb * (i % 2 ? 1.25 : .8));
      }
      ctx.closePath(); ctx.fill();
    };
    kanat(p.kollar[0], '#0b1224');
    G.insan(ctx, p, { kolGizle0: true });
    kanat(p.kollar[1], '#03050c');
    ctx.restore();
  }
  const DENIZ_UFUK = 760;
  function deniz(ctx, t, pan, ayX, ayY, o = {}, ayR = 40) {
    G.gok(ctx, { ufukY: DENIZ_UFUK, pan, t, isik: { x: ayX, y: ayY, r: 950, a: .9 }, yildiz: 1 });
    ctx.save(); ctx.translate(0, pan);
    G.ay(ctx, ayX, ayY, ayR, 1);
    const g = ctx.createLinearGradient(0, DENIZ_UFUK, 0, H + 300);
    g.addColorStop(0, '#13234a'); g.addColorStop(.2, '#0a1532'); g.addColorStop(1, '#03070f');
    ctx.fillStyle = g; ctx.fillRect(0, DENIZ_UFUK, W, H + 600);
    // ay yolu: titreşen kısa yatay parıltılar (yavaş)
    for (let i = 0; i < 90; i++) {
      const yy = DENIZ_UFUK + 4 + Math.pow(i / 90, 1.6) * 520, gen = 8 + (yy - DENIZ_UFUK) * .28;
      const x = ayX + (hash(i * 3.7) - .5) * gen * 2.2 + Math.sin(t * .6 + i) * 6;
      const a = (.5 + .5 * Math.sin(t * (.7 + hash(i) * .8) + i * 2.1)) * .5 * (1 - i / 110);
      ctx.fillStyle = `rgba(250,196,130,${a})`; ctx.fillRect(x, yy, 6 + gen * .35 * hash(i * 1.3), 1.6 + (yy - DENIZ_UFUK) * .006);
    }
    // dalga çizgileri
    ctx.strokeStyle = 'rgba(120,150,210,.10)'; ctx.lineWidth = 1.5;
    for (let i = 0; i < 40; i++) {
      const yy = DENIZ_UFUK + 10 + Math.pow(hash(i * 5.3), 1.5) * 500, x = ((hash(i * 9.1) * W + t * (6 + 10 * hash(i))) % (W + 200)) - 100, L = 30 + 120 * hash(i * 2.2) * (yy - DENIZ_UFUK) / 300;
      ctx.beginPath(); ctx.moveTo(x, yy); ctx.lineTo(x + L, yy); ctx.stroke();
    }
    if (o.icerik) o.icerik(ctx);
    ctx.restore();
  }
  const G1 = (() => {
    const id = 'G1', D = SURE(id), yuv = Pz(id, 0), Wb = Wd(id, 'şimdi'), Wbaba = Wd(id, 'baba'), Wu = Wd(id, 'balmumundan');
    const x0 = 1260, x1 = KAYA_X;
    const kayaX = t => lerp(x0, x1, ease(clamp((t - (yuv.s - .3)) / (yuv.e - yuv.s + 1.2), 0, 1)));
    const panT = t => 1150 * ease(clamp((t - (Wb - .8)) / 3.0, 0, 1));
    const tepe = ctx => {
      const t = tepe.t, x = kayaX(t), r = KAYA_R, y = G.yamacY(YOKUS, x) - r * .9;
      ctx.save(); kamera(ctx, 900, 700, 1.04 - .04 * ease(t / 8));
      yokusDunya(ctx, t, { ay: .85, pan: panT(t), icerik: c => G.kaya(c, x, y, r, -(x0 - x) / r, .9, 1) });
      ctx.restore();
    };
    const denizS = ctx => {
      const t = denizS.t, pan = -300 * (1 - ease(clamp((t - (Wb + 1.2)) / 4.5, 0, 1)));
      deniz(ctx, t, pan, 1430, 600, {
        icerik: c => {
          const u = clamp((t - (Wbaba - 1.6)) / (D - Wbaba + 1.6), 0, 1);
          const gel = ramp(t, Wbaba - 1.6, Wbaba + .2);
          kanatli(c, lerp(180, 900, u), 590 + 10 * Math.sin(t * .7), 3.8, t, 0, gel);           // baba (11 Ara: büyütüldü, küçük boyda kuş okunuyordu)
          kanatli(c, lerp(-120, 560, u) + 30 * Math.sin(t * .4), 420 + 14 * Math.sin(t * .6 + 1), 2.9, t, 1.3, gel); // oğul: daha yüksekte
        },
      });
    };
    return (ctx, t) => { tepe.t = t; denizS.t = t; gecis(ctx, tepe, denizS, clamp((t - (Wb + .9)) / 1.8, 0, 1)); };
  })();

  // ---------------------------------------------------------------- pınar dünyası (G2, G3)
  const KIYI = 1010;                                   // kıyı kenarı (x): sağında su
  const SU_Y = 860;                                    // su yüzeyi çizgisi
  const SAZ = (() => { const r = G.rng(404), a = []; for (let i = 0; i < 40; i++) { const sag = i < 26; a.push({ x: sag ? 1680 + r() * 300 : KIYI + 190 + r() * 170, y: sag ? 700 + r() * 40 : SU_Y + 24 + r() * 14, h: 70 + r() * 170, b: (r() - .5) * .5, f: r() * 6, w: 1.6 + r() * 2.2 }); } return a; })();
  function sazlar(ctx, t, ust = false) {
    ctx.strokeStyle = G.R.siluet; ctx.lineCap = 'round';
    for (const s of SAZ) {
      if (ust !== (s.y > 800)) continue;
      const sal = Math.sin(t * .55 + s.f) * 6 + s.b * 40;
      ctx.lineWidth = s.w; ctx.beginPath(); ctx.moveTo(s.x, s.y); ctx.quadraticCurveTo(s.x + sal * .3, s.y - s.h * .6, s.x + sal, s.y - s.h); ctx.stroke();
    }
  }
  // genç: yüzüstü, dirseklere dayanmış, bir baldırı havada (canlı; düz uzanan beden ceset okunur)
  function gencPoz(t, eg) {
    const sal = .22 * Math.sin(t * .8) + .08 * kipir(t * .5);
    return G.poz({ kalca: [40, 113], govde: Math.PI / 2 - .36 + .1 * eg, bas: lerp(-.95, -.38, eg),
      kol: [[.12, Math.PI / 2 - .05], [.2, Math.PI / 2 - .02]], bacak: [[-Math.PI / 2 + .07, -Math.PI / 2 + .04, 0], [-Math.PI / 2 + .11, -Math.PI + .62 + sal, 0]], yuz: 1 });
  }
  const GENC_X = 925, GENC_O = 2.6;
  function pinar(ctx, t, o) {
    const ayX = 1450, ayY = 420;
    G.gok(ctx, { ufukY: 720, t, isik: { x: ayX, y: ayY, r: 900, a: .8 }, yildiz: 1 });
    G.ay(ctx, ayX, ayY, 38, .95);
    G.yamac(ctx, [[-60, 700], [500, 690], [1000, 715], [1500, 690], [1990, 705]], '#091128', .05);
    // su: gökyüzünü yansıtır (biraz açık); ay yansıması sağ uzakta, başın yansımasından ayrı
    const g = ctx.createLinearGradient(0, 720, 0, H);
    g.addColorStop(0, '#16284f'); g.addColorStop(1, '#0b1733');
    ctx.fillStyle = g; ctx.fillRect(0, 718, W, H);
    for (let i = 0; i < 26; i++) {
      const yy = 760 + i * 12, a = (.4 + .4 * Math.sin(t * .5 + i * 1.7)) * .35;
      ctx.fillStyle = `rgba(245,196,135,${a})`; ctx.fillRect(ayX - 20 + (hash(i) - .5) * 70 + Math.sin(t * .4 + i) * 4, yy, 40 + 30 * hash(i * 3), 2);
    }
    sazlar(ctx, t, false);
    // yansıma (kıyının sağında, su çizgisinin altında): dalgalanma su durulunca azalır
    if (o.yansima) {
      const p = gencPoz(t, o.eg);
      ctx.save(); ctx.beginPath(); ctx.rect(KIYI - 4, SU_Y + 2, W, H); ctx.clip();
      const dal = o.dalga;
      ctx.translate(Math.sin(t * 2.1) * 3 * dal, 0);
      ctx.translate(0, 2 * SU_Y + 6); ctx.scale(1, -1 * (1 + .03 * dal * Math.sin(t * 1.7)));
      ctx.save(); G.yerlestir(ctx, GENC_X, SU_Y, 1, GENC_O); G.insan(ctx, p, { renk: `rgba(4,8,20,${o.yansima})`, uzakRenk: `rgba(8,14,30,${o.yansima})` }); ctx.restore();
      ctx.restore();
      // yansımanın üstünde ince yatay su çizgileri
      ctx.strokeStyle = `rgba(150,180,230,${.06 + .08 * dal})`; ctx.lineWidth = 1.2;
      for (let i = 0; i < 9; i++) { const yy = SU_Y + 14 + i * 13 + Math.sin(t + i) * 2; ctx.beginPath(); ctx.moveTo(KIYI + 30 + hash(i) * 60, yy); ctx.lineTo(KIYI + 200 + hash(i * 7) * 160, yy); ctx.stroke(); }
    }
    // kıyı (sol): koyu toprak, su kenarında hafif kenar ışığı
    ctx.fillStyle = G.R.zemin; ctx.beginPath(); ctx.moveTo(-60, SU_Y - 4); ctx.lineTo(KIYI - 40, SU_Y - 6); ctx.quadraticCurveTo(KIYI, SU_Y - 4, KIYI + 6, SU_Y + 10);
    ctx.quadraticCurveTo(KIYI - 200, SU_Y + 60, KIYI - 760, H + 50); ctx.lineTo(-60, H + 50); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = `rgba(${G.R.sicak},.12)`; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-60, SU_Y - 4); ctx.lineTo(KIYI - 40, SU_Y - 6); ctx.quadraticCurveTo(KIYI, SU_Y - 4, KIYI + 6, SU_Y + 10); ctx.stroke();
    if (o.genc) { ctx.save(); G.yerlestir(ctx, GENC_X, SU_Y - 4, 1, GENC_O); G.insan(ctx, gencPoz(t, o.eg)); ctx.restore(); }
    sazlar(ctx, t, true);
  }

  // ---------------------------------------------------------------- G2: halkalar kapanır; pınar; yüzüstü genç
  const G2 = (() => {
    const id = 'G2', D = SURE(id), Wd0 = Wd(id, 'dalgalar'), Wb = Wd(id, 'başka'), We = Wd(id, 'eğildi'), Wbu = Wd(id, 'bu');
    const denizYakin = ctx => {
      const t = denizYakin.t;
      ctx.save(); kamera(ctx, 960, 700, 1.0 + .03 * ease(t / 7));
      deniz(ctx, t, -380, 1633, 619, {           // ay, pınar sahnesindeki ayla aynı ekran yerinde ve boyda (geçişte iki ay görünmesin)
        icerik: c => {
          // düşüşün halkaları: yassı, ince, sönen (hedef tahtası okunmasın: en çok üç halka, düşük alfa)
          const kap = ramp(t, Wd0 - .5, Wd0 + 2.6);
          for (let i = 0; i < 3; i++) {
            const r = 90 + i * 75 + t * 22, a = (.20 - i * .05) * (1 - kap);
            if (a <= 0) continue;
            c.strokeStyle = `rgba(170,195,240,${a})`; c.lineWidth = 2.2 - i * .4; c.beginPath(); c.ellipse(860, 960, r, r * .16, 0, 0, 7); c.stroke();
          }
          // süzülen tüyler: suya iner, durur
          for (let k = 0; k < 3; k++) {
            const t0 = -1 + k * 1.3, u = clamp((t - t0) / 4.5, 0, 1), x = 760 + k * 120 + Math.sin(t * .9 + k) * 30 * (1 - u), y = lerp(620 + k * 40, 965 + k * 6, ease(u));
            c.save(); c.translate(x, y); c.rotate(Math.sin(t * .8 + k * 2) * .5 * (1 - u) + .2);
            c.fillStyle = `rgba(222,214,196,${.55 * (1 - .5 * ramp(t, 5, 7))})`; c.beginPath(); c.ellipse(0, 0, 13, 3.2, 0, 0, 7); c.fill(); c.restore();
          }
        },
      }, 53);
      ctx.restore();
    };
    const pinarS = ctx => {
      const t = pinarS.t, eg = ramp(t, We - .7, We + .9), net = ramp(t, Wbu - .2, Wbu + 1.8);
      ctx.save(); kamera(ctx, 1000, 850, 1.45 + .08 * ease((t - Wb) / (D - Wb)));
      pinar(ctx, t, { genc: true, eg, yansima: .35 * ramp(t, We - .4, We + 1.2) + .5 * net, dalga: 1 - .85 * net });
      ctx.restore();
    };
    return (ctx, t) => { denizYakin.t = t; pinarS.t = t; gecis(ctx, denizYakin, pinarS, clamp((t - (Wb - .4)) / 1.9, 0, 1)); };
  })();

  // ---------------------------------------------------------------- yeraltı yolu (G3, G4)
  const YOL = [[-60, 1040], [300, 990], [700, 840], [1100, 640], [1500, 420], [1990, 250]];
  function lir(ctx) {                                  // figür uzayında, elde: U çerçeve + köprü + teller
    ctx.save(); ctx.lineCap = 'round';
    ctx.strokeStyle = '#03050b'; ctx.lineWidth = 2.2;
    ctx.beginPath(); ctx.moveTo(-5, 0); ctx.quadraticCurveTo(-8, -9, -4, -16); ctx.moveTo(5, 0); ctx.quadraticCurveTo(8, -9, 4, -16); ctx.moveTo(-6, -13.5); ctx.lineTo(6, -13.5); ctx.stroke();
    ctx.fillStyle = '#03050b'; ctx.beginPath(); ctx.ellipse(0, 0, 6.5, 3, 0, 0, 7); ctx.fill();
    ctx.strokeStyle = 'rgba(230,200,150,.35)'; ctx.lineWidth = .6;
    for (let i = -2; i <= 2; i++) { ctx.beginPath(); ctx.moveTo(i * 1.6, -1); ctx.lineTo(i * 1.4, -13.2); ctx.stroke(); }
    ctx.restore();
  }
  function yeralti(ctx, t, o) {
    ctx.fillStyle = '#020409'; ctx.fillRect(0, 0, W, H);
    // yolun ucunda soluk ışık (tek ışık kaynağı)
    const ix = 1560, iy = 360, I = o.isik;
    const g = ctx.createRadialGradient(ix, iy, 0, ix, iy, 1350);
    g.addColorStop(0, `rgba(240,210,170,${.5 * I})`); g.addColorStop(.3, `rgba(200,160,120,${.2 * I})`); g.addColorStop(1, 'rgba(120,100,90,0)');
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    // mağara duvarları: üstte ve altta koyu kütleler, ışığa bakan kenar hafif aydınlık
    ctx.fillStyle = '#04060d';
    ctx.beginPath(); ctx.moveTo(-60, -60); ctx.lineTo(1990, -60); ctx.lineTo(1990, 120); ctx.quadraticCurveTo(1700, 180, 1640, 250); ctx.quadraticCurveTo(1450, 230, 1300, 330);
    ctx.quadraticCurveTo(1000, 420, 760, 470); ctx.quadraticCurveTo(400, 520, -60, 640); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = `rgba(230,200,160,${.10 * I})`; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(1640, 250); ctx.quadraticCurveTo(1450, 230, 1300, 330); ctx.quadraticCurveTo(1000, 420, 760, 470); ctx.stroke();
    G.yamac(ctx, YOL, '#05070e', .12 * I);
    // yol: zeminde soluk bir şerit
    ctx.strokeStyle = `rgba(150,140,130,${.07 * I})`; ctx.lineWidth = 30; ctx.lineCap = 'round'; ctx.beginPath();
    ctx.moveTo(YOL[0][0], YOL[0][1] + 18); for (let i = 1; i < YOL.length; i++) ctx.lineTo(YOL[i][0], YOL[i][1] + 18); ctx.stroke();
    if (o.icerik) o.icerik(ctx);
  }
  const ORF_O = 2.2;
  function orfeusCiz(ctx, X, Y, p) {
    ctx.save(); G.yerlestir(ctx, X, Y, 1, ORF_O);
    G.insan(ctx, p, { onceYakinKol: c => { const e = p.kollar[1][2]; c.save(); c.translate(e[0] + 1, e[1] + 2); c.rotate(-.12); lir(c); c.restore(); } });
    ctx.restore();
  }
  // soluk figür: önce ayrı katmana opak çizilir, sonra tek alfayla basılır (saydam uzuvlar üst üste binip boncuk gibi görünmesin)
  function evridikiCiz(ctx, X, Y, p, a) {
    if (a <= 0.002) return;
    const k = tuval('hayalet'), c = k.getContext('2d');
    c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, W, H);
    c.setTransform(ctx.getTransform()); G.yerlestir(c, X, Y, 1, ORF_O * .97);
    G.insan(c, p, { renk: '#9aaed2', uzakRenk: '#7d92ba', etek: true });
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha *= .16 * a; ctx.drawImage(k, 0, 0); ctx.restore();
  }
  const ORF_KOL = [[.25, .2], [.55, 1.75]];           // yakın kol lirle göğüs önünde

  // ---------------------------------------------------------------- G3: yansıma; karanlıktan yukarı çıkan yol
  const G3 = (() => {
    const id = 'G3', D = SURE(id), Ws = Wd(id, 'şimdi'), Wo = Wd(id, 'orfeus'), Wa = Wd(id, 'arkasına');
    const yolO = yolKur('surun', 1.35, ORF_O, 1, t => ramp(t, Wo - 1.6, Wo - .6), D + 6, 1180);
    const yolE = yolKur('surun', 1.35, ORF_O, 1, t => ramp(t, Wo - 1.2, Wo - .2), D + 6, 1180 - 320);
    const yakin = ctx => {
      const t = yakin.t;
      ctx.save(); kamera(ctx, 1080, 900, 2.35 + .12 * ease(t / 6));
      pinar(ctx, t + 14, { genc: true, eg: 1, yansima: .85, dalga: .18 + .1 * Math.sin(t * .5) });
      ctx.restore();
      sis(ctx, .55 * ramp(t, Ws - .4, Ws + 1.6), '2,4,10');    // su kararır
    };
    const yol = ctx => {
      const t = yol.t;
      ctx.save(); kamera(ctx, 1150, 620, 1.12 - .04 * ease((t - Ws) / (D - Ws)));
      yeralti(ctx, t, {
        isik: .55 + .45 * ramp(t, Wo - .5, Wo + 2), icerik: c => {
          const e = yamactaYuru(yolE, t, YOL, ORF_O * .97, 1, { kol: [[-.1, .1], [.1, .3]] });
          evridikiCiz(c, e.X, e.Y0, e.p, ramp(t, Wo + .2, Wo + 2.2));
          const bak = Math.sin(Math.PI * clamp((t - Wa) / 2.2, 0, 1));          // "arkasına dönmemeli": baş yarı döner, geri gelir
          const o = yamactaYuru(yolO, t, YOL, ORF_O, 1, { kol: ORF_KOL, yuz: 1 - 1.3 * bak, bas: -.12 * bak });
          orfeusCiz(c, o.X, o.Y0, o.p);
        },
      });
      ctx.restore();
    };
    return (ctx, t) => { yakin.t = t; yol.t = t; gecis(ctx, yakin, yol, clamp((t - (Ws + .6)) / 2.0, 0, 1)); };
  })();

  // ---------------------------------------------------------------- kil tablet ve kandil (G4)
  const CENTIK = (() => { const r = G.rng(2600), a = []; for (let s = 0; s < 9; s++) { let x = 0; while (x < 760) { const n = 1 + Math.floor(r() * 4); for (let k = 0; k < n; k++) { a.push({ s, x: x + k * 15, tip: r() < .7 ? 0 : 1, d: (r() - .5) * .25 }); } x += n * 15 + 18 + r() * 24; } } return a; })();
  function tablet(ctx, t, isik) {
    ctx.fillStyle = '#030305'; ctx.fillRect(0, 0, W, H);
    const lx = 300, ly = 860;                             // kandil yerde, solda (asılı değil, ayaklı değil)
    const tit = .9 + .1 * kipir(t * 2.2);
    const g = ctx.createRadialGradient(lx, ly - 30, 0, lx, ly - 30, 1500);
    g.addColorStop(0, `rgba(255,170,90,${.55 * isik * tit})`); g.addColorStop(.35, `rgba(200,110,50,${.18 * isik * tit})`); g.addColorStop(1, 'rgba(80,40,20,0)');
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    // tablet: yuvarlak köşeli, hafif eğik
    ctx.save(); ctx.translate(1010, 560); ctx.rotate(-.05);
    const tw = 880, th = 620;
    const tg = ctx.createLinearGradient(-tw / 2, 0, tw / 2, 0);
    tg.addColorStop(0, `rgba(150,96,58,${.95 * isik})`); tg.addColorStop(1, `rgba(60,36,22,${.95 * isik})`);
    ctx.fillStyle = '#0a0604'; ctx.beginPath(); ctx.roundRect(-tw / 2, -th / 2, tw, th, 60); ctx.fill();
    ctx.fillStyle = tg; ctx.beginPath(); ctx.roundRect(-tw / 2, -th / 2, tw, th, 60); ctx.fill();
    // çentikler: soyut kama izleri (gerçek yazı taklidi değil), satır satır
    for (const c of CENTIK) {
      const x = -tw / 2 + 60 + c.x, y = -th / 2 + 70 + c.s * 60;
      const a = .55 * isik * (1 - (x + tw / 2) / tw * .5);
      ctx.save(); ctx.translate(x, y); ctx.rotate(c.d + (c.tip ? Math.PI / 2 : 0));
      ctx.fillStyle = `rgba(30,16,8,${a})`; ctx.beginPath(); ctx.moveTo(0, -4); ctx.lineTo(7, 0); ctx.lineTo(0, 4); ctx.closePath(); ctx.fill();
      ctx.strokeStyle = `rgba(30,16,8,${a})`; ctx.lineWidth = 1.6; ctx.beginPath(); ctx.moveTo(6, 0); ctx.lineTo(17, 0); ctx.stroke();
      ctx.restore();
    }
    ctx.restore();
    // kandil: alçak pişmiş toprak, ağızda küçük alev
    ctx.fillStyle = '#0d0805'; ctx.beginPath(); ctx.ellipse(lx, ly, 62, 22, 0, 0, 7); ctx.fill();
    ctx.beginPath(); ctx.moveTo(lx + 40, ly - 8); ctx.quadraticCurveTo(lx + 85, ly - 12, lx + 95, ly - 2); ctx.quadraticCurveTo(lx + 70, ly + 10, lx + 40, ly + 10); ctx.fill();
    ctx.globalCompositeOperation = 'lighter';
    const fh = 34 * (.9 + .15 * kipir(t * 2.5)) * isik, sw = 4 * Math.sin(t * 1.7);
    const fg = ctx.createLinearGradient(0, ly - 4, 0, ly - 4 - fh);
    fg.addColorStop(0, 'rgba(255,220,150,.85)'); fg.addColorStop(1, 'rgba(255,120,40,0)');
    ctx.fillStyle = fg; ctx.beginPath(); ctx.moveTo(lx + 86, ly - 4); ctx.quadraticCurveTo(lx + 78, ly - 4 - fh * .5, lx + 92 + sw, ly - 4 - fh); ctx.quadraticCurveTo(lx + 100, ly - 4 - fh * .5, lx + 94, ly - 4); ctx.fill();
    ctx.globalCompositeOperation = 'source-over';
  }
  // gece çölü (G4 sonu, G5)
  function col(ctx, t, ayA = 1) {
    G.gok(ctx, { ufukY: 840, t, isik: { x: 1520, y: 380, r: 950, a: ayA }, yildiz: 1 });
    G.ay(ctx, 1520, 380, 40, ayA);
    G.yamac(ctx, [[-60, 790], [400, 770], [800, 800], [1300, 760], [1990, 790]], '#0a1430', .05);
    G.yamac(ctx, [[-60, 890], [500, 880], [1000, 895], [1500, 875], [1990, 885]], G.R.zemin, .14 * ayA);
  }
  function oturan(t, uyku) {
    // dizler kalkık, kollar dizlerin üstünde; baş yavaşça düşer, yavaşça kalkar
    const dus = uyku;
    return G.poz({ kalca: [40, 113], govde: .22 + .12 * dus, bas: .15 + .75 * dus, kol: [[.55, 1.25], [.62, 1.32]], bacak: [[2.18, .2, 0], [2.08, .12, 0]], yuz: 1 });
  }
  const G4 = (() => {
    const id = 'G4', D = SURE(id), Wb = Wd(id, 'baktı'), Wk = Wd(id, 'karanlıkta'), Ws = Wd(id, 'şimdi'), Wkil = Wd(id, 'kil'), Wona = Wd(id, 'ona'), Wuy = Wd(id, 'uyanık');
    const yolO = yolKur('surun', 1.35, ORF_O, 1, t => 1 - ramp(t, .2, 1.3), D, 1230);
    const yolE = yolKur('surun', 1.35, ORF_O, 1, t => 1 - ramp(t, .4, 1.6), D, 1230 - 320);
    const yol = ctx => {
      const t = yol.t;
      ctx.save(); kamera(ctx, 1150, 620, 1.08 + .03 * ease(t / 6));
      yeralti(ctx, t, {
        isik: 1 - .55 * ramp(t, Wk, Ws + 1), icerik: c => {
          const kay = ramp(t, Wk - .4, Wk + 2.0);
          const e = yamactaYuru(yolE, t, YOL, ORF_O * .97, 1, { kol: [[-.1, .1], [.1, .3]] });
          evridikiCiz(c, e.X - 60 * kay, e.Y0 + 34 * kay, e.p, 1 - kay);
          const don = ramp(t, Wb - 1.0, Wb + .4);                            // baş ve gövde arkaya döner
          const o = yamactaYuru(yolO, t, YOL, ORF_O, 1, { kol: ORF_KOL, yuz: 1 - 2 * don, bas: -.05 * don, govde: .06 - .1 * don });
          orfeusCiz(c, o.X, o.Y0, o.p);
        },
      });
      ctx.restore();
    };
    const tab = ctx => {
      const t = tab.t;
      ctx.save(); kamera(ctx, 960, 540, 1.12 - .06 * ease((t - Ws) / 9), -60 + 120 * ease((t - Ws) / 9), 0);
      tablet(ctx, t, .7 + .3 * ramp(t, Wkil - .6, Wkil + 1));
      ctx.restore();
    };
    const otur = ctx => {
      const t = otur.t, u = clamp((t - Wuy) / 3.2, 0, 1), dus = Math.sin(Math.PI * u) * .9 * ramp(t, Wuy - .5, Wuy);
      ctx.save(); kamera(ctx, 860, 800, 1.15 + .05 * ease((t - Wona) / 6));
      col(ctx, t, .8);
      ctx.save(); G.yerlestir(ctx, 800, 886, 1, 3.0); G.insan(ctx, oturan(t, dus + .12 * Math.sin(t * .9) * 0)); ctx.restore();
      ctx.restore();
    };
    return (ctx, t) => {
      yol.t = tab.t = otur.t = t;
      if (t < Wona - 1) gecis(ctx, yol, tab, clamp((t - (Ws - .2)) / 2.0, 0, 1));
      else gecis(ctx, tab, otur, clamp((t - (Wona - .9)) / 1.9, 0, 1));
    };
  })();

  // ---------------------------------------------------------------- G5: uyuyan figür ve ekmekler; dağ yamacında ateş
  // yatan figür: yan yatmış, başı bükülü kolunun üstünde, dizler hafif kırık (mum yok, yatak yok)
  function uyuyan(ctx, x, y, s, t) {
    const n = Math.sin(t * 2 * Math.PI / 4.6) * .5 + .5;    // yavaş nefes: omuz ve bel hafifçe kalkar
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.fillStyle = G.R.siluet; ctx.strokeStyle = G.R.siluet; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    // başın altında bükülü kol (yastık yerine)
    ctx.lineWidth = 4.4; ctx.beginPath(); ctx.moveTo(-13, -2.2); ctx.lineTo(9, -2.2); ctx.lineTo(16, -11); ctx.stroke();
    // baş: kolun üstünde, yana dönük; kısa saç ense tarafında
    ctx.beginPath(); ctx.ellipse(-2, -10.5, 7.4, 6.3, -.12, 0, 7); ctx.fill();
    ctx.beginPath(); ctx.ellipse(1.5, -12.5, 6.2, 5.2, -.1, 0, 7); ctx.fill();
    // gövde konturu (tek parça): boyun, omuz tümseği, bel çukuru, kalça tümseği, hafif kırık dizler, ayaklar
    ctx.beginPath(); ctx.moveTo(4, -2);
    ctx.bezierCurveTo(6, -12, 10, -16 - 1.2 * n, 20, -17.5 - 1.4 * n);
    ctx.bezierCurveTo(32, -19 - 1.2 * n, 40, -14 - .6 * n, 50, -13.5);
    ctx.bezierCurveTo(60, -13, 64, -22, 78, -22);
    ctx.bezierCurveTo(92, -22, 98, -15, 108, -12.5);
    ctx.bezierCurveTo(120, -10, 128, -13, 138, -9);
    ctx.bezierCurveTo(146, -6, 152, -8, 157, -6.5);
    ctx.lineTo(159, 0); ctx.lineTo(4, 0); ctx.closePath(); ctx.fill();
    // üstteki kol gövde boyunca (bir ton açık çizgi: kolun okunması için)
    ctx.strokeStyle = '#0a1122'; ctx.lineWidth = 1.2; ctx.beginPath(); ctx.moveTo(22, -14 - n); ctx.quadraticCurveTo(40, -9, 62, -11); ctx.stroke();
    ctx.restore();
  }
  // ekmek: alçak, yayvan somun (dik ve sıra hâlinde değil: mezar taşı okunmasın); tek çentik
  const EKMEK = [[-62, 0], [-40, 0], [-84, 0], [-51, -5.6], [-73, -5.6], [-62, -11.2], [-18, 0]];   // başucunda küçük yığın: önce alt sıra
  function ekmekler(ctx, x, y, s, t, t0, ara_, isik = 1) {
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    EKMEK.forEach(([ex, ey], i) => {
      const a = ramp(t, t0 + i * ara_, t0 + i * ara_ + .9);
      if (a <= 0) return;
      const tazelik = 1 - i / 8;                     // ilk ekmekler kuru ve koyu, sonuncular taze
      ctx.globalAlpha = a;
      ctx.fillStyle = `rgb(${Math.round(lerp(120, 214, 1 - tazelik) * isik)},${Math.round(lerp(78, 150, 1 - tazelik) * isik)},${Math.round(lerp(40, 70, 1 - tazelik) * isik)})`;
      ctx.beginPath(); ctx.ellipse(ex, ey + (1 - a) * 3, 11, 5.4, 0, Math.PI, 0); ctx.quadraticCurveTo(ex + 11, ey + 2 + (1 - a) * 3, ex, ey + 2 + (1 - a) * 3); ctx.quadraticCurveTo(ex - 11, ey + 2 + (1 - a) * 3, ex - 11, ey + (1 - a) * 3); ctx.fill();
      ctx.strokeStyle = `rgba(40,22,10,${.5 * a})`; ctx.lineWidth = .9; ctx.beginPath(); ctx.moveTo(ex - 5, ey - 2.5 + (1 - a) * 3); ctx.lineTo(ex + 5, ey - 3 + (1 - a) * 3); ctx.stroke();
    });
    ctx.restore();
  }
  // dağ yamacı ve ateş (G5 sonu, G6)
  function dag(ctx, t, o) {
    const L = o.isik;
    G.gok(ctx, { ufukY: 880, t, isik: { x: o.ax, y: o.ay - 40, r: 700, a: .9 * L }, yildiz: o.yildiz ?? 1 });
    G.yamac(ctx, [[-60, 560], [260, 470], [520, 540], [820, 410], [1120, 520], [1450, 440], [1990, 600]], '#0a1330', .04);
    G.yamac(ctx, [[-60, 720], [400, 650], [800, 700], [1300, 630], [1990, 690]], '#060c1d', .05 * L);
    G.yamac(ctx, [[-60, 900], [500, 840], o.yer, [1500, 820], [1990, 860]], G.R.zemin, .10 * L);
    // ateşin çevresindeki birkaç taş (yuvarlak değil, alçak)
    for (let i = 0; i < 5; i++) { const a = -.9 + i * .45, x = o.ax + Math.cos(a + Math.PI / 2) * 0 + (i - 2) * o.s * .62, y = o.ay + 6 + Math.abs(i - 2) * -2; ctx.fillStyle = '#07090f'; ctx.beginPath(); ctx.ellipse(x, y, o.s * .22, o.s * .1, 0, 0, 7); ctx.fill(); }
    G.ates(ctx, o.ax, o.ay, o.s, t, o.guc, o.koz, o.kivilcim ?? o.guc);
  }
  const G5 = (() => {
    const id = 'G5', D = SURE(id), Wher = Wd(id, 'her'), Wson = Wd(id, 'son'), Wins = Wd(id, 'insanlara');
    const yat = ctx => {
      const t = yat.t;
      ctx.save(); kamera(ctx, 760, 860, 1.0 + .07 * ease(t / 11), -20 * ease(t / 11));
      col(ctx, t, .85);
      uyuyan(ctx, 690, 882, 3.4, t);
      ekmekler(ctx, 690, 882, 3.4, t, Wher - .3, .72, .78);
      ctx.restore();
    };
    const atesS = ctx => {
      const t = atesS.t;
      ctx.save(); kamera(ctx, 1150, 760, 1.0 + .05 * ease((t - Wson) / 6));
      dag(ctx, t, { ax: 1150, ay: 768, s: 34, yer: [1150, 790], isik: 1, guc: .55 + .35 * ramp(t, Wins - .3, Wins + 1.8), koz: 1 });
      ctx.restore();
    };
    return (ctx, t) => { yat.t = atesS.t = t; gecis(ctx, yat, atesS, clamp((t - (Wson - .7)) / 2.0, 0, 1)); };
  })();

  // ---------------------------------------------------------------- G6: kapanış; ateş köze, köz karanlığa
  const G6 = (() => {
    const id = 'G6', D = SURE(id), sesSon = LEAD + Z.gecisler[id].ses_suresi, KARA = D - 10;
    return (ctx, t) => {
      const guc = .85 * (1 - ease((t - (sesSon + 4)) / 85));
      const koz = 1 - ease((t - (sesSon + 50)) / (KARA - 12 - sesSon - 50));
      const L = Math.max(guc, koz * .45);
      ctx.save(); kamera(ctx, 960, 790, 1.0 + .14 * ease(t / KARA));
      dag(ctx, t, { ax: 960, ay: 790, s: 72, yer: [960, 812], isik: L, guc, koz, kivilcim: guc, yildiz: 1 - ease((t - (KARA - 60)) / 50) });
      ctx.restore();
      kararti(ctx, ease((t - (KARA - 22)) / 22));
    };
  })();

  const SAHNE = { G0, G1, G2, G3, G4, G5, G6 };

  // ---------------------------------------------------------------- kapaklar (1280×720; çizim 1920 ölçeğinde, 2/3 küçültülür)
  async function kapak(ctx, tip) {
    await document.fonts.load('200px "Bebas Neue"', 'UYKU İÇİN MİTLER TEK SINAV: UYUMAMAK ĞŞÇ');
    const S = 1280 / 1920;
    ctx.save(); ctx.scale(S, S);
    if (tip === 'A') {
      ctx.save(); kamera(ctx, 1450, 700, 1.25, 120, 40);
      dag(ctx, 9, { ax: 1450, ay: 700, s: 76, yer: [1450, 722], isik: 1, guc: 1, koz: 1, kivilcim: .6, yildiz: 1 });
      ctx.restore();
    } else {
      ctx.save(); kamera(ctx, 1450, 760, 1.0, 0, -40);
      col(ctx, 3, .28);
      // 11 Ara (merkez): yatan figür küçük boyda koyu yığın/ceset okunuyordu → oturduğu yerde uyuklayan figür (başı düşmüş)
      ctx.save(); G.yerlestir(ctx, 1330, 812, 1, 5.0); G.insan(ctx, oturan(2, 1)); ctx.restore();
      ekmekler(ctx, 1010, 800, 5.4, 99, 0, .1, 1.25);
      ctx.restore();
    }
    ctx.restore();
    // yazı: solda ve üstte, Bebas fildişi, tek vurgu kelimesi
    const FIL = '#F3EAD7', yazi = tip === 'A' ? [[['UYKU', '#FF9A3C'], [' İÇİN', FIL]], [['MİTLER', FIL]]] : [[['TEK SINAV:', FIL]], [['UYUMAMAK', '#E2B04F']]];
    const fs = tip === 'A' ? 206 : 178;
    ctx.font = `${fs}px "Bebas Neue"`; ctx.textBaseline = 'alphabetic';
    ctx.shadowColor = 'rgba(0,0,0,.55)'; ctx.shadowBlur = 18;
    yazi.forEach((satir, i) => {
      let x = 54; const y = 62 + fs * .86 + i * fs * .93;
      for (const [s, r] of satir) { ctx.fillStyle = r; ctx.fillText(s, x, y); x += ctx.measureText(s).width; }
    });
    ctx.shadowBlur = 0;
  }

  kok.SAHNE = SAHNE; kok.SAHNE_SURE = SURE; kok.KAPAK = kapak; kok.Wd = Wd;
})(window);
