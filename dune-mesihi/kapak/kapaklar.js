// kapaklar.js: Dune Mesihi kapak hunisi (A–F). Filmin motoru ve ilkelleri (lib/*, sahneler.js yardımcıları) ile; filmde olmayan çizim dili yok.
// Düzen (kanal/KAPAK_SISTEMI.md): yazı sol üstte (Bebas, fildişi #F3EAD7, tek vurgu), figür/nesne sağda; sağ alt süre rozeti bölgesi
// (1920 ölçeğinde x 1440–1874, y 829–1034) yalnız düz zemin. Vurgu rengi = görüntüdeki tek renkli nesne (mavi #2E6FB0 = görü); E'de mavi nesne yok → altın.
'use strict';
const KP = {};
const YAZ = (satir, o = {}) => { window.KAPAK_YAZI = { satir, x: o.x ?? 60, y: o.y ?? 285, px: o.px ?? 290 }; };
const SOL = (L, a = .55) => INK.mass(L.cw, DE.rect(-200, -200, 1500, 1500), a, 0, 77, [-200, 0, 1300, 0, 1, 0]);   // yazının altı koyu (soldan sağa söner)
const MAVI = 'BLUE', FIL = '#F3EAD7', ALTIN = '#E2B04F';

// A: "HER ŞEYİ / GÖRDÜ. / KAÇAMADI." — siluet içinde sahne (merkez notları: oval ~1,4×, sisli kenar, kalın mavi yol, izler geçitte birleşir)
KP.A = L => {
  cam(L, 960, 540, 1);
  const B = { cx: 1500, cy: 560, s: 780 }, c = L.cw, bas = DC.basPts(B.cx, B.cy, B.s);
  DE.delikli(c, DE.rect(-200, -200, 2400, 1500), [bas], .86, [0, 0, 0, 1080, .95, 1.05]);
  DC.yikama(L, -200, -100, 2100, 1100, 24, .03, 91);
  for (const cc of [L.cw, L.cd, L.cc]) { cc.save(); cc.clip(DE.yol2D(bas)); }
  const EX = B.cx + .06 * B.s, EY = B.cy - .33 * B.s, RX = .44 * 1.4 * B.s, RY = .27 * 1.4 * B.s;   // oval 1,4×; baş konturu kırpar
  const HZ = B.cy - .43 * B.s;
  INK.mass(c, DE.rect(800, -100, 1300, 900), .6, 0, 3, [0, 60, 0, HZ, 1, .2]);
  DC.kumul(L, { y: HZ + 8, amp: 14, f: .008, ph: .7, skew: 20, tone: .32, g0: .6, g1: 1.2, lee: .3, lw: 2.5, ltone: .6, seed: 51, x0: 1000, x1: 2000, fall: 160, doku: false });
  DC.kumul(L, { y: HZ + 110, amp: 30, f: .006, ph: 2.2, skew: 30, tone: .4, g0: .55, g1: 1.3, lee: .35, lw: 3, ltone: .75, seed: 56, x0: 1000, x1: 2000, fall: 200, doku: false });
  const gx = 1560, gy = HZ + 58;
  const solK = [[1300, gy + 80], [1420, gy + 34], [1490, gy + 4], [1534, gy - 12], [1549, gy - 2], [1557, gy + 8], [1560, gy + 80]];
  const sagK = [[1553, gy + 80], [1556, gy + 10], [1567, gy - 4], [1588, gy - 10], [1690, gy + 16], [1840, gy + 50], [1840, gy + 80]];
  INK.mass(c, sagK, .42, 1.5, 53, [0, gy - 22, 0, gy + 95, .6, 1.2]); INK.mass(c, solK, .5, 1.5, 52, [0, gy - 26, 0, gy + 95, .6, 1.2]);
  // ayrılan izler: soldan önden, birbirinden uzak başlar, geçitte birleşir (daha iri: küçük boyda seçilsin)
  for (let k = 0; k < 4; k++) {
    const sx = 1180 + k * 60, sy = HZ + 230 + (k % 2) * 30 - k * 10, cxk = lerp(sx, gx, .5) + (k - 1.5) * 50, cyk = lerp(sy, gy, .5) + 30;
    for (let j = 0; j < 11; j++) { const u = j / 11, x = (1 - u) ** 2 * sx + 2 * u * (1 - u) * cxk + u * u * gx, y = (1 - u) ** 2 * sy + 2 * u * (1 - u) * cyk + u * u * gy, sc = 1 - u * .55; INK.blot(c, x + (j % 2 ? 4 : -4) * sc, y, 5.5 * sc, .6, 0, .45, k * 20 + j); }
  }
  // sisli kenar: oval dışı baş koyu, geçiş geniş
  c.save(); c.translate(EX, EY); c.scale(1, RY / RX); const g = c.createRadialGradient(0, 0, 0, 0, 0, RX);
  [[0, 0], [.5, 0], [.75, .35], [.92, .8], [1, .985]].forEach(([u, a]) => g.addColorStop(u, `rgba(0,0,0,${a})`)); c.fillStyle = g; c.fillRect(-4 * RX, -8 * RX, 8 * RX, 16 * RX); c.restore();
  for (const cc of [L.cw, L.cd, L.cc]) cc.restore();
  L.cc.save(); L.cc.beginPath(); L.cc.ellipse(EX, EY, RX * .72, RY * .72, 0, 0, Math.PI * 2); L.cc.clip();
  INK.draw(L.ink, INK.mk([[gx, gy + 4], [1610, gy - 6], [1690, gy - 30], [1780, HZ + 12], [1880, HZ + 2]], { w: 24, tone: 1, dry: .1, prof: s => 1 - .6 * s, seed: 71, color: DC.BLUE }), 1, 1);
  L.cc.restore();
  YAZ([['HER ŞEYİ', FIL], ['GÖRDÜ.', FIL], ['KAÇAMADI.', MAVI]]);
  return { bleed: 6, rim: 1, vig: .15, warm: .4 };
};

// B: "KÖR. / AMA HÂLÂ / GÖRÜYOR." — kuşbakışı uçsuz kum; tek figür (yukarıdan: omuz + baş, uzun gölgesi); arkasında basılmış izler,
// önünde basılmamış soluk mavi iz noktaları (yol ya da ışın değil, tek tek iz; figürden çıkmaz, bir adım ötede başlar)
KP.B = L => {
  cam(L, 960, 540, 1);
  INK.mass(L.cw, DE.rect(-200, -200, 2400, 1500), .55, 0, 3, [0, 0, 1920, 1080, .95, 1.1]); DC.yikama(L, -100, -100, 2100, 1100, 34, .06, 5);
  for (let k = 0; k < 8; k++) { const y = 60 + k * 140, p = []; for (let i = 0; i <= 10; i++) p.push([-100 + i * 220, y + Math.sin(i * .7 + k) * 36]); DC.S(L, p, { w: 26, tone: .5, dry: .85, prof: 'lens', seed: 120 + k }); }
  SOL(L, .62);
  // yüksek açı (kuşbakışına yakın): ufuk kadrajın üstünde, kum kadrajı doldurur; dik figür küçük, ayakta (yukarıdan yuvarlak leke + gölge kurbağa yavrusu okunuyordu)
  const fx = 1480, gy = 640;
  for (let k = 1; k <= 7; k++) { const u = k / 7, x = fx - 40 - k * 95, y = gy + 18 + k * 58, sc = .14 + k * .018, sol = k % 2; ayakIzi(L, x + (sol ? -14 : 14), y, -.6, sc, .9, !!sol, 500 + k * 7); }   // arkada basılmış izler: sol alta, yaklaştıkça büyür
  for (let k = 1; k <= 6; k++) { const x = fx + 70 + k * 62, y = gy - 4 - k * 38, sol = k % 2, r = 40 - k * 4.5; const c = L.cc; c.save(); c.translate(x + (sol ? -12 : 12), y); c.rotate(-.55); c.globalAlpha = .95 * Math.pow(.86, k); c.fillStyle = `rgb(${DC.BLUE})`; c.beginPath(); c.ellipse(0, 0, r, r * .38, 0, 0, Math.PI * 2); c.fill(); c.restore(); }   // önde basılmamış mavi izler: tek tek, uzaklaştıkça küçülür
  figur(L, fx, gy, 3.2, .5, { dir: 1, seed: 41, kolEk: [.05, .08] });
  YAZ([['KÖR.', FIL], ['AMA HÂLÂ', FIL], ['GÖRÜYOR.', MAVI]]);
  return { bleed: 6, rim: 1.1, vig: .3, warm: .45 };
};

// C: "BİR ÇOCUK / EKSİKTİ." — iki ayrı küçük beşik (P31); birinin yanında mavi tek kız konturu (görü), öteki görüsüz
KP.C = L => {
  cam(L, 960, 540, 1);
  oda(L, 0, { zy: 820, duvar: .82 });
  SOL(L, .45);
  DE.besikKucuk(L, 1120, 820, .95, 0, 0);
  DE.besikKucuk(L, 1700, 820, .95, .7, 1);
  kizMavi(L, 860, 820, 2.8, 1);   // görüdeki kız soldaki beşiğin yanında; sağdaki beşik görüsüz   // görüdeki kız: soldaki beşiğin yanında; sağdaki beşik görüde yok
  YAZ([['BİR ÇOCUK', FIL], ['EKSİKTİ.', MAVI]]);
  return { ...ICERI, vig: .38 };
};

// D: "BİLEREK / GİTTİ." — gece, evin kapısı içeriden beyaz ışıkla açık; Paul kapıya yürür; ev önce mavi konturla çizilmiş (görü), gerçeğiyle örtüşür
KP.D = L => {
  cam(L, 960, 540, 1);
  DC.gok(L, .92, .6);
  SOL(L, .4);
  const gy = 820, hx = 1180, hw = 620, hh = 420;
  DE.ev(L, hx, gy, hw, hh, { seed: 91, tone: .5 });
  DE.sil(L, DE.rect(hx + 250, gy - 300, 150, 300), 1); INK.mass(L.cw, DE.rect(hx + 250, gy - 300, 150, 300), .05, 1, 7);   // açık kapı: içerisi bembeyaz ışık
  [[[hx - 24, gy + 6], [hx - 24, gy - hh - 24]], [[hx - 24, gy - hh - 24], [hx + hw + 24, gy - hh - 24]], [[hx + hw + 24, gy - hh - 24], [hx + hw + 24, gy + 6]]].forEach((e, i) => DC.B(L, e, { w: 8, tone: .95, dry: .2, prof: 'even', seed: 951 + i }));   // köşeli (kemer okunmasın)   // görüdeki ev: mavi kontur, gerçeğin biraz dışında
  const c = L.cw, zp = [[-300, gy], [2300, gy], [2300, 1400], [-300, 1400]]; c.save(); c.globalCompositeOperation = 'destination-out'; INK.mass(c, zp, 1, 3, 1); c.restore(); INK.mass(c, zp, .72, 3, 1, [0, gy, 0, 1100, .7, 1.15]);
  DE.isik(L, hx + 325, gy + 20, 160, .55);
  figur(L, 1300, gy + 60, 4.4, .6, { yuru: true, hiz: 0, faz0: .3, dir: 1, seed: 41 });   // kapıya yürür (yarım adım)
  YAZ([['BİLEREK', MAVI], ['GİTTİ.', FIL]]);
  return { ...NIGHT, vig: .3 };
};

// E: "61 MİLYARI / SAYDI." — rulodaki mürekkep çetele (P11); görü yok → mavi yok; vurgu altın (kapak sistemi kural 3)
KP.E = L => {
  cam(L, 960, 540, 1);
  DE.masa(L, .82, 11);
  const rulo = [[1020, 300], [1880, 280], [1890, 800], [1010, 820]];
  DE.sayfa(L, rulo, .12);
  DC.S(L, [[1000, 290], [1000, 830]], { w: 40, tone: .7, dry: .3, prof: 'even', seed: 21 });
  for (let k = 0; k < 40; k++) { const g = Math.floor(k / 5), j = k % 5, x = 1080 + (g % 4) * 190 + j * 26, y = 360 + Math.floor(g / 4) * 150;
    if (j < 4) DC.S(L, [[x, y], [x + 2, y + 96]], { w: 7, tone: .9, dry: .4, prof: 'nail', seed: 500 + k }); else DC.S(L, [[x - 110, y + 80], [x - 6, y + 16]], { w: 6, tone: .9, dry: .4, prof: 'nail', seed: 500 + k }); }
  YAZ([['61 MİLYARI', ALTIN], ['SAYDI.', FIL]]);
  return AYR;
};

// F: "BAŞKA YOL / YOKTU." (G06'daki söz) — dar koridor: iki yandan kapanan mürekkep, içinde tek figür, önünde mavi iz noktaları; vurgu YOL = mavi izler
KP.F = L => {
  cam(L, 960, 540, 1);
  const gy = 830;
  col(L, 960, 1, 0, { gy, my: 730 });
  cam(L, 960, 540, 1);
  for (let k = 1; k <= 6; k++) ayakIzi(L, 1480 - 110 - k * 60, gy + (k % 2 ? 8 : -4), 0, .16, .9, !!(k % 2), 600 + k);
  for (let k = 1; k <= 6; k++) { const c = L.cc, x = 1480 + 70 + k * 60, y = gy + (k % 2 ? 8 : -4); c.save(); c.globalAlpha = .9 * Math.pow(.84, k); c.fillStyle = `rgb(${DC.BLUE})`; c.beginPath(); c.ellipse(x, y, 34, 12, 0, 0, Math.PI * 2); c.fill(); c.restore(); }
  figur(L, 1480, gy + 4, 4.2, .3, { yuru: true, hiz: 0, faz0: .2, dir: 1, seed: 41 });
  L.xf(1, 0, 0);
  DC.koridor(L, 1, 1.3, { cx: 1500, w: 560 });
  YAZ([['BAŞKA ', FIL, 'YOL', MAVI], ['YOKTU.', FIL]]);
  return NIGHT;
};
window.KP = KP;

// G (8 Aralık, merkez): "derinlik yazısı" denemesi. Dev ¾ baş (P12'nin başı) sağda, alçak kumul ufku; yazı kapak.html'de değil
// kapak_g.html'de, başın ARKASINA dizilir. ?bas=0 başsız zemini verir; iki çekimin farkı başın maskesi olur.
KP.G = L => {
  cam(L, 960, 540, 1);
  DC.gok(L, .9, .55);
  DC.kumul(L, { y: 860, amp: 34, f: .004, ph: 1.6, skew: 40, tone: .74, g0: .7, g1: 1.1, lee: .25, lw: 3, ltone: .55, seed: 33, fall: 260 });
  DC.kumul(L, { y: 980, amp: 60, f: .0026, ph: .4, skew: 60, tone: .86, g0: .7, g1: 1.15, lee: .4, lw: 3.5, ltone: .7, seed: 35, fall: 300 });
  if (new URLSearchParams(location.search).get('bas') !== '0') {
    const H = DC.bas34(L, 1470, 660, 880);
    DC.S(L, [[.36, .62], [.70, .74], [.86, .92]].map(H.P), { w: 20, tone: .95, dry: .3, prof: 'robe', seed: 41 });
  }
  window.KAPAK_YAZI = null;
  return NIGHT;
};
