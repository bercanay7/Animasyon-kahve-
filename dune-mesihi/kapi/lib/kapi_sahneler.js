// kapi_sahneler.js: Dune Mesihi K3 üslup kapısı. Görünümler ?v=G|O|Y|K|klip (&t=sn).
// G geniş manzara · O orta plan (Paul ve Stilgar, sarayın içi; C02–C06) · Y yakın plan (kör Paul ¾, arkada mavi yol)
// K kapak A taslağı · klip 15 sn yürüyüş (dar koridor bir kez daralır, açılır).
// Mavi yalnız görü: ufuk çizgisi, önden gelen izler, görülen yol. Başka renk yok.
'use strict';
const { ss, seg, lerp, clamp, vnoise, eio } = LIB;
const NIGHT = { bleed: 7, vig: .34, warm: .45 };
const G1 = HAREKET.yuruyus({ tip: 'yuru' });

// evenodd dolgu: dış dikdörtgen eksi delikler (pencere, baş)
function delikli(c, dis, delikler, a, g = null) {
  c.save(); c.globalAlpha = 1;
  if (g) { const gr = c.createLinearGradient(g[0], g[1], g[2], g[3]); gr.addColorStop(0, `rgba(0,0,0,${a * g[4]})`); gr.addColorStop(1, `rgba(0,0,0,${a * g[5]})`); c.fillStyle = gr; }
  else c.fillStyle = `rgba(0,0,0,${a})`;
  const p = new Path2D(); for (const poly of [dis, ...delikler]) { poly.forEach((q, i) => i ? p.lineTo(q[0], q[1]) : p.moveTo(q[0], q[1])); p.closePath(); }
  c.fill(p, 'evenodd'); c.restore();
}
const yol2D = poly => { const p = new Path2D(); poly.forEach((q, i) => i ? p.lineTo(q[0], q[1]) : p.moveTo(q[0], q[1])); p.closePath(); return p; };
const rect = (x, y, w, h) => [[x, y], [x + w, y], [x + w, y + h], [x, y + h]];

const VIEWS = {};

// ---------------- G: geniş manzara: gece çölü, kumul katmanları, uzakta taş saray; ufukta ince mavi ışık ----------------
VIEWS.G = (L, t) => {
  const z = 1 + .03 * t / 15, px = 960 + t * 6;
  DC.camK(L, px, 540, z, .1); DC.gok(L, .86, .48);
  const uzak = { y: 600, amp: 40, f: .0042, ph: 1.1, skew: 50, tone: .72, g0: .7, g1: 1.1, lee: .25, lw: 3, ltone: .5, seed: 3, fall: 260 };
  // ufuk ışığı: uzak sırtın hemen üstünde, sarayın sağında ince mavi çizgi (görü). Kubbe ya da ay yok.
  const ufk = []; for (let x = 1420; x <= 2500; x += 40) ufk.push([x, DC.sirt(x, uzak) - 4]);
  DC.B(L, ufk, { w: 3.4, tone: .95, dry: .25, prof: 'tip', seed: 7, p: clamp(.55 + t * .05) });
  DC.kumul(L, uzak);
  DC.saray(L, { x: 1080, y: DC.sirt(1080, uzak) + 26, s: .75, seed: 17 });
  DC.camK(L, px, 540, z, .45);
  DC.kumul(L, { y: 740, amp: 130, f: .0024, ph: 2.3, skew: 140, tone: .78, g0: .62, g1: 1.2, lee: .5, lw: 4, ltone: .75, seed: 5, fall: 420 });
  DC.camK(L, px, 540, z, 1);
  DC.kumul(L, { y: 930, amp: 170, f: .0016, ph: .4, skew: 180, tone: .84, g0: .6, g1: 1.15, lee: .55, lw: 6, ltone: .85, seed: 9, fall: 400 });
  DC.kumAkisi(L, t, 880, 1060, -200, 2400, 22, .8);
  return NIGHT;
};

// ---------------- O: sarayın içi; Paul ayakta sayıyor, Stilgar taş sekide oturmuş dinliyor (C02–C06) ----------------
// Düz taş duvar, geniş yatay pencere (dikey yarık değil: yatay ufuk çizgisiyle haç okunmasın); tepeden ışık konisi yok.
VIEWS.O = (L, t) => {
  const z = 1.02 + .04 * eio(t / 15);
  cam(L, 960 + t * 4, 540, z);
  const c = L.cw, pen = rect(130, 110, 600, 240);
  // dışarısı: gece göğü içeriden açık (ufukta ışık), uzak kumul, mavi ufuk çizgisi
  INK.mass(c, pen, .5, 0, 2, [0, 110, 0, 350, 1, .45]);
  const ufkO = { y: 318, amp: 16, f: .009, ph: .3, skew: 20, tone: .55, g0: .8, g1: 1, lw: 2, ltone: .6, seed: 4, x0: 130, x1: 730, fall: 40, ort: false };
  const ufk = []; for (let x = 140; x <= 720; x += 20) ufk.push([x, DC.sirt(x, ufkO) - 3]);
  DC.B(L, ufk, { w: 2.8, tone: .95, dry: .25, prof: 'tip', seed: 8 });
  c.save(); c.clip(yol2D(pen)); DC.kumul(L, ufkO); c.restore();
  // duvar (pencere delikli): gece içerisi, kandil yanda ve alçakta: üst ve sağ koyu
  delikli(c, rect(-200, -200, 2400, 1180), [pen], .6, [300, 900, 1700, 0, .7, 1.15]);
  // taş sıraları: düzensiz yükseklik, seyrek derz
  let y = 60;
  for (let r = 0; y < 900; r++) {
    DC.S(L, [[-100, y], [700, y + 4], [1400, y - 3], [2100, y + 2]], { w: 3, tone: .6, dry: .85, prof: 'even', seed: 300 + r });
    const h = 120 + vnoise(r * 2.7) * 60;
    for (let k = 0; k < 5; k++) { const x = (r % 2 ? 200 : 20) + k * 410 + vnoise(r * 7 + k) * 90; if (x > 110 && x < 750 && y > 80 && y < 360) continue; DC.S(L, [[x, y + 10], [x + 3, y + h - 12]], { w: 2.4, tone: .5, dry: .9, prof: 'even', seed: 400 + r * 9 + k }); }
    y += h;
  }
  DC.S(L, [[118, 104], [742, 104]], { w: 7, tone: .9, dry: .35, prof: 'even', seed: 9 });
  DC.S(L, [[118, 356], [742, 356]], { w: 10, tone: .9, dry: .35, prof: 'even', seed: 10 });
  // zemin
  INK.mass(c, [[-200, 930], [2200, 920], [2200, 1300], [-200, 1300]], .5, 3, 11, [0, 920, 0, 1100, .8, 1]);
  DC.S(L, [[-100, 930], [900, 924], [2100, 928]], { w: 6, tone: .85, dry: .4, prof: 'even', seed: 12 });
  // taş seki
  INK.mass(c, rect(240, 735, 480, 200), .5, 2, 13, [0, 735, 0, 935, .7, 1]);
  DC.S(L, [[235, 735], [725, 733]], { w: 6, tone: .9, dry: .35, prof: 'even', seed: 14 });
  // Stilgar: oturuyor, başı Paul'e kalkık; nefesle oynar
  DC.stilgar(L, 450, 735, 6.2, { dir: 1, t, tilt: -.3 });
  // Paul: ayakta, Stilgar'a dönük (sola); bir kolu öne açık: sayıyor. Kol sayışla küçük adımlarla iner (sözcüğe bağlanacak)
  const say = Math.floor(t * 1.2) % 3, kolEk = [.05, .5 - say * .08 + .03 * Math.sin(t * 3)];   // kol bel hizasında: omuz hizasında düz uzanan kol selam okunur
  DC.paulDur(L, 1400, 965, 7.4, { dir: -1, kolEk, g: G1 });
  return { ...NIGHT, warm: .55, vig: .45 };
};

// ---------------- Y: yakın plan: kör Paul ¾ (sola bakar), göz bölgesi en koyu gölge; arkada mavi ince yol (görü) ----------------
VIEWS.Y = (L, t) => {
  const z = 1 + .035 * eio(t / 15);
  cam(L, 960, 540, z);
  DC.gok(L, .86, .5);
  const uz = { y: 640, amp: 30, f: .005, ph: 2.1, skew: 30, tone: .72, g0: .7, g1: 1.1, lee: .25, lw: 3, ltone: .5, seed: 21, fall: 240 };
  DC.kumul(L, uz);
  DC.kumul(L, { y: 860, amp: 110, f: .003, ph: 1.4, skew: 90, tone: .8, g0: .6, g1: 1.15, lee: .5, lw: 4, ltone: .75, seed: 23, fall: 380 });
  // mavi yol: soldan alttan ufka iner; başın çevresinden geçmez (hale okunmasın), omuz hizasının altında kalır
  const yolP = [[-40, 1040], [240, 960], [470, 860], [640, 770], [780, 690], [900, 646], [960, 634]];
  DC.B(L, yolP, { w: 11, tone: .95, dry: .3, prof: 'cone', seed: 31, p: clamp(.86 + t * .02) });
  DC.kumAkisi(L, t, 920, 1060, -100, 1100, 14, .7);
  // baş: koyu siluet, yüz çizgisi yok; göz bölgesi de siluetin içinde (körlük: gölge)
  const cx = 1330, cy = 470, s = 610;
  const H = DC.bas34(L, cx, cy, s, { tone: .97 });
  // nefes: omuz çizgisi hafif iner kalkar (donuk plan olmasın)
  DC.S(L, [[.36, .62], [.70, .74 + .004 * Math.sin(t * 1.3)], [.86, .92]].map(H.P), { w: 14, tone: .95, dry: .3, prof: 'robe', seed: 41 });
  return { ...NIGHT, vig: .4 };
};

// ---------------- K: kapak A taslağı: siluet içinde sahne ----------------
// Sağda baş silueti ¾ (sola, yazıya bakar); içinde gece çölü: ufuktan gelen soluk izler tek dar geçitte birleşir, geçitten sonraki tek yol mavi.
// Sağ alt (x 1440–1874, y 829–1034) yalnız koyu zemin.
const KB = { cx: 1450, cy: 470, s: 610 };
VIEWS.K = (L, t) => {
  cam(L, 960, 540, 1);
  const c = L.cw, bas = DC.basPts(KB.cx, KB.cy, KB.s);
  delikli(c, rect(-200, -200, 2400, 1500), [bas], .96);   // dış: koyu gece
  c.save(); c.clip(yol2D(bas));
  // iç sahne 110 px aşağıda: ufuk çizgisi göz hizasından ağız hizasına iner (göz hizasındaki açık bant "göz bağı" okunuyordu)
  const DY = 110; L.xf(1, 0, DY);
  INK.mass(c, rect(900, -200, 1200, 200), .82, 0, 3);
  // başın içi: gece göğü; ufukta (geçidin ardında) en açık
  INK.mass(c, rect(900, -50, 1200, 1200), .82, 0, 3, [0, 60, 0, 440, .98, .3]);
  const uz = { y: 445, amp: 22, f: .007, ph: .7, skew: 30, tone: .55, g0: .6, g1: 1.1, lee: .3, lw: 3, ltone: .6, seed: 51, x0: 800, x1: 2000, fall: 220 };
  DC.kumul(L, uz);
  // ufuktan gelen soluk izler: yelpaze gibi açılıp geçide doğru daralır
  const gx = 1420, gy = 612;
  for (let k = 0; k < 7; k++) {   // kıvrımlı, kesik kesik (ayak izi dizisi gibi) soluk izler; düz ışın yelpazesi değil
    const sx = 1150 + k * 88 + vnoise(k * 3) * 30, sy = 452 + vnoise(k) * 8, w = (vnoise(k * 5.5) - .5) * 90;
    const m1 = [lerp(sx, gx, .33) + w, lerp(sy, gy, .3)], m2 = [lerp(sx, gx, .66) - w * .6, lerp(sy, gy, .68)];
    DC.S(L, [[sx, sy], m1, m2, [gx + (k - 3) * 2, gy - 6]], { w: 3.4, tone: .8, dry: .9, prof: 'even', seed: 60 + k });
  }
  // geçidin iki yanı: bakışımsız iki kumul omzu (sol yüksek ve geniş, sağ alçak; anahtar deliği ya da kapı okunmasın)
  const sol = [[960, 680], [1100, 620], [1250, 584], [1360, 574], [1404, 604], [1416, 680], [1450, 1100], [960, 1100]];
  const sag = [[1430, 630], [1480, 606], [1580, 596], [1720, 620], [1900, 670], [1900, 1100], [1400, 1100], [1424, 740]];
  for (const [poly, a, sd] of [[sag, .62, 53], [sol, .7, 52]]) { c.save(); c.globalCompositeOperation = 'destination-out'; INK.mass(c, poly, 1, 3, sd); c.restore(); INK.mass(c, poly, a, 3, sd, [0, 600, 0, 1000, .6, 1.45]); }
  DC.S(L, sol.slice(0, 6), { w: 5, tone: .9, dry: .5, prof: 'even', seed: 54 });
  DC.S(L, sag.slice(0, 5), { w: 4, tone: .85, dry: .5, prof: 'even', seed: 55 });
  c.restore();
  // tek yol: geçitten öne inen S kıvrımlı mavi çizgi (kama ya da dolgu değil)
  const yolK = [[gx, gy - 2], [1430, 660], [1408, 720], [1384, 780], [1396, 840], [1380, 890]];
  L.cc.save(); L.cc.clip(yol2D(bas)); L.xf(1, 0, DY);
  INK.draw(L.ink, INK.mk(yolK, { w: 22, tone: 1, dry: .15, prof: s => .3 + .7 * s, seed: 71, color: DC.BLUE }), 1, 1);
  DC.B(L, [[gx, gy - 2], [1430, 560], [1442, 500], [1452, 458]], { w: 5, tone: .95, dry: .3, prof: 'cone', seed: 72 });
  L.cc.restore(); L.xf(1, 0, 0);
  window.KAPAK_YAZI = { satir: [['HER ŞEYİ', '#F3EAD7'], ['GÖRDÜ.', '#F3EAD7'], ['KAÇAMADI.', 'BLUE']], x: 60, y: 285 };
  return { bleed: 6, vig: .15, warm: .4 };
};

// ---------------- klip: 15 sn: tek dik figür çölde yürür; arkada mürekkep izleri, önde soluk mavi izler.
// 3,5–6,5 sn dar koridor kapanır (kehanet), 6,5–9,5 dar kalır, 9,5–12 açılır; açılırken mavi izler söner (görü biter), kadraj genişler.
const KL = (() => {
  const T = 15, gy = 820, s = 3.1;
  const go = t => HAREKET.rampa(t, -.6, .2);
  const yol = HAREKET.yuruyusYolu(G1, { t0: -1, t1: T + 1, x0: 300, yon: 1, olcek: s, go });
  // ayak basışları: basiyor false→true geçişinde dünya x'i (önceden; saf)
  const izler = [];
  const onceki = [true, true];
  for (let t = -1; t <= T + .5; t += 1 / 240) {
    const y = yol(t);
    y.poz.ayaklar.forEach((f, i) => { if (f.basiyor && !onceki[i]) izler.push({ t, i, x: y.x + (f.bilek[0] + 3 - 40) * s }); onceki[i] = f.basiyor; });
  }
  const adim = izler.length > 2 ? (izler[izler.length - 1].x - izler[0].x) / (izler.length - 1) : 58;
  const dar = t => ss(seg(t, 3.5, 6.5)) * (1 - ss(seg(t, 9.5, 12)));
  const gor = t => ss(seg(t, 1.0, 3.0)) * (1 - ss(seg(t, 10.2, 12.6)));   // mavi izler: görü
  return { T, gy, s, yol, izler, adim, dar, gor };
})();
VIEWS.klip = (L, t) => {
  const Y = KL.yol(t), n = KL.dar(t);
  const cx = Y.x + 170, z = 1 + .04 * t / 15 + .05 * n;
  DC.camK(L, cx, 560, z, .08); DC.gok(L, .72, .3);
  const uz = { y: 600, amp: 38, f: .0042, ph: 1.1, skew: 50, tone: .72, g0: .7, g1: 1.1, lee: .25, lw: 3, ltone: .5, seed: 3, fall: 260, x0: -600, x1: 3000 };
  DC.kumul(L, uz);
  DC.camK(L, cx, 560, z, .4);
  DC.kumul(L, { y: 720, amp: 90, f: .0027, ph: 2.3, skew: 120, tone: .78, g0: .62, g1: 1.2, lee: .5, lw: 4, ltone: .75, seed: 5, fall: 420, x0: -600, x1: 3600 });
  DC.camK(L, cx, 560, z, 1);
  // yürünen düz kum: hafif dalgalı, açık
  { const c = L.cw, zp = [[-1000, KL.gy - 20], [4500, KL.gy - 26], [4500, 1600], [-1000, 1600]]; c.save(); c.globalCompositeOperation = 'destination-out'; INK.mass(c, zp, 1, 4, 6); c.restore(); INK.mass(c, zp, .5, 4, 6, [0, KL.gy, 0, 1200, .55, 1.3]); }
  for (let k = 0; k < 26; k++) { const x = -600 + k * 190 + vnoise(k * 3.3) * 80, y = KL.gy + 50 + (k % 4) * 46; DC.S(L, [[x, y], [x + 60, y - 4], [x + 140, y]], { w: 2.2, tone: .4, dry: .8, prof: 'tip', seed: 500 + k }); }
  // izler: geride mürekkep (basılmış), önde soluk mavi (görülen)
  let son = KL.izler[0];
  for (const f of KL.izler) {
    if (f.t > t) break; son = f;
    const yas = t - f.t;
    DC.iz(L, f.x, KL.gy + (f.i ? 5 : -3), KL.s * .9, .55 * clamp(yas / .25), 200 + Math.round(f.x));
  }
  const g = KL.gor(t);
  if (g > 0 && son) for (let k = 1; k <= 14; k++) {
    const x = son.x + k * KL.adim, i = (son.i + k) % 2;
    DC.iz(L, x, KL.gy + (i ? 5 : -3), KL.s * .9, g * .75 * Math.pow(.86, k) * (.85 + .15 * Math.sin(t * 2 + k)), 0, true);
  }
  DC.paul(L, Y, KL.gy, KL.s, { dir: 1, seed: 41 });
  DC.kumAkisi(L, t, KL.gy - 10, 1060, cx - 1300, cx + 1300, 24, .9);
  // dar koridor (ekran uzayı)
  DC.koridor(L, n, t, { cx: 960 - 170 * z + 40, w: 560 });
  return NIGHT;
};
window.SERIT_ODAK = t => [960 - 170, KL.gy];
