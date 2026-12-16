// Theodora: kapak SON tur, F1–F4 (16 Aralık 2026). Neon ve Carbon'un 3. tur okuması üzerine dört finalistin düzeltmesi.
// yeni3.js'in üstüne biner (R_r, R_duman, R_KIZIL); kapak.js ve film dosyalarına dokunulmaz.
'use strict';
const F_ATES = 'rgb(255,116,30)', F_AMBER = 'rgb(255,178,56)';
function F_alev(g, cx, yb, hh, ww, eg, renk) { g.fillStyle = renk; g.beginPath(); g.moveTo(cx - ww, yb); g.bezierCurveTo(cx - ww * 1.25, yb - hh * .5, cx + eg * .15, yb - hh * .62, cx + eg, yb - hh); g.bezierCurveTo(cx + eg * .55 + ww * .55, yb - hh * .55, cx + ww * 1.3, yb - hh * .3, cx + ww, yb); g.closePath(); g.fill(); }
function F_alevler(g, x0, x1, yb, hMin, hMax, n, tohum, yon = 1) { const r = R_r(tohum); g.save(); g.filter = 'blur(3.5px)';
  for (const [k, c1, c2] of [[1, 'rgb(226,60,18)', 'rgb(240,84,22)'], [.72, 'rgb(255,140,36)', 'rgb(255,160,44)'], [.36, 'rgb(255,214,110)', 'rgb(255,228,140)']]) for (let i = 0; i < n; i++) { const cx = x0 + (i + r()) * (x1 - x0) / n, hh = (hMin + r() * (hMax - hMin)) * k, ww = (44 + r() * 44) * (.5 + k * .6); F_alev(g, cx, yb, hh, ww, yon * (30 + r() * 70), r() < .5 ? c1 : c2); }
  g.restore(); }
function F_kivilcim(g, x0, x1, y0, y1, n, tohum) { const r = R_r(tohum); g.save(); g.lineCap = 'round'; for (let i = 0; i < n; i++) { const x = x0 + r() * (x1 - x0), y = y0 + r() * (y1 - y0), u = 4 + r() * 16, a = -1.2 + r() * .8; g.strokeStyle = r() < .4 ? 'rgba(255,236,170,.95)' : 'rgba(255,150,50,.9)'; g.lineWidth = 2 + r() * 3.5; g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(a) * u, y + Math.sin(a) * u); g.stroke(); } g.restore(); }
function F_bulut(g, x, y, s, tohum, koyu = '18,11,11', alt = '120,40,18') { const r = R_r(tohum); g.save(); g.filter = 'blur(3px)';   /* kıvrımlı duman kütlesi: üst üste binen toplar, altı kor ışığı alır */
  const top = []; for (let i = 0; i < 30; i++) { const t = i / 29; top.push([x + (t * t * 4.2 + (r() - .5) * .8) * s + Math.sin(t * 6) * s * .7, y - t * 9 * s + (r() - .5) * s * .5, s * (.5 + t * 1.5) * (.75 + r() * .5)]); }
  for (const [cx, cy, rd] of top) { g.fillStyle = `rgb(${alt})`; g.beginPath(); g.arc(cx - rd * .1, cy + rd * .14, rd, 0, TAU); g.fill(); }
  for (const [cx, cy, rd] of top) { g.fillStyle = `rgb(${koyu})`; g.beginPath(); g.arc(cx, cy, rd * .97, 0, TAU); g.fill(); }
  for (const [cx, cy, rd] of top) { g.fillStyle = 'rgba(60,34,30,.55)'; g.beginPath(); g.arc(cx + rd * .25, cy - rd * .3, rd * .5, 0, TAU); g.fill(); } g.restore(); }

// ── F1: Hipodrom kapısı. Kanatlı kapı, öne eğilmiş dört asker, mızraklar kalabalığa; kalabalık dağınık, dönen başlar, kapının önünde boşluk ──
function F_asker(g, x, y, h, o) { const e = o.e, ad = o.ad, K = 'rgb(13,10,11)'; g.save(); g.translate(x, y); g.fillStyle = K; g.strokeStyle = K; g.lineCap = 'round'; g.lineJoin = 'round';
  const hx = -Math.sin(-e) * h * .06, hy = -h * .43;
  g.lineWidth = h * .085; g.beginPath(); g.moveTo(hx, hy); g.lineTo(-ad * h * .55, -h * .2); g.lineTo(-ad * h, 0); g.stroke(); g.beginPath(); g.moveTo(hx, hy); g.lineTo(ad * h * .5, -h * .22); g.lineTo(ad * h * .9, 0); g.stroke();   /* bacaklar: biri önde */
  g.translate(hx, hy); g.rotate(e);
  g.beginPath(); g.moveTo(-h * .15, -h * .37); g.lineTo(h * .15, -h * .37); g.lineTo(h * .1, -h * .08); g.lineTo(h * .15, h * .1); g.lineTo(-h * .15, h * .1); g.lineTo(-h * .1, -h * .08); g.closePath(); g.fill();   /* gövde, etek */
  g.beginPath(); g.ellipse(-h * .02, -h * .46, h * .068, h * .082, 0, 0, TAU); g.fill(); g.beginPath(); g.ellipse(-h * .02, -h * .485, h * .085, h * .075, 0, Math.PI, TAU); g.fill(); g.fillRect(-h * .13, -h * .49, h * .12, h * .022);   /* baş, miğfer, siperlik (tepelik yok) */
  if (o.kal) { g.beginPath(); g.ellipse(-h * .14, -h * .16, h * .12, h * .2, -.15, 0, TAU); g.fill(); }
  const ex = h * .12, ey = -h * .22, dx = Math.cos(o.a), dy = Math.sin(o.a), L = h * (o.L || 1.5), ux = ex + dx * L * .62, uy = ey + dy * L * .62;
  g.lineWidth = h * .055; g.beginPath(); g.moveTo(h * .13, -h * .33); g.lineTo(h * .2, -h * .2); g.lineTo(ex, ey); g.stroke();   /* kol */
  g.lineWidth = Math.max(8, h * .022); g.beginPath(); g.moveTo(ex - dx * L * .38, ey - dy * L * .38); g.lineTo(ux, uy); g.stroke();
  g.lineWidth = 2.5; g.strokeStyle = 'rgba(255,170,90,.55)'; g.beginPath(); g.moveTo(ex - dx * L * .3 + dy * 5, ey - dy * L * .3 - dx * 5); g.lineTo(ux + dy * 5, uy - dx * 5); g.stroke();   /* sapta sıcak kenar ışığı */
  g.save(); g.shadowColor = 'rgba(150,215,255,.95)'; g.shadowBlur = 26; g.fillStyle = 'rgb(214,238,255)'; const w = h * .04; g.beginPath(); g.moveTo(ux - dy * w, uy + dx * w); g.lineTo(ux + dx * h * .2, uy + dy * h * .2); g.lineTo(ux + dy * w, uy - dx * w); g.closePath(); g.fill(); g.fill(); g.restore();   /* uç: soğuk çelik */
  g.restore(); }
function F_kisi(g, x, y, s, o) { const w = 60 * s; g.save(); g.translate(x, y + w * 2.4); g.rotate(o.egim); g.translate(0, -w * 2.4); g.fillStyle = o.renk;
  g.beginPath(); g.moveTo(-w * 1.1, w * 3.2); g.quadraticCurveTo(-w * (1.05 + o.om), w * .75, -w * .3, w * .6); g.lineTo(w * .3, w * .6); g.quadraticCurveTo(w * (1.05 - o.om), w * .75, w * 1.1, w * 3.2); g.closePath(); g.fill();
  g.beginPath(); g.ellipse(o.bas * w * .22, 0, w * .5, w * .62, o.bas * .25, 0, TAU); g.fill();
  if (o.yon) { g.beginPath(); g.moveTo(o.yon * w * .42 + o.bas * w * .22, -w * .12); g.lineTo(o.yon * w * .72 + o.bas * w * .22, w * .12); g.lineTo(o.yon * w * .4 + o.bas * w * .22, w * .3); g.closePath(); g.fill(); }   /* yana dönmüş baş: burun */
  if (o.kol) { g.strokeStyle = o.renk; g.lineWidth = w * .28; g.lineCap = 'round'; g.lineJoin = 'round'; for (const k of (o.kol === 2 ? [-1, 1] : [o.kol > 0 ? 1 : -1])) { g.beginPath(); g.moveTo(k * w * .85, w * .9); g.lineTo(k * w * 1.25, -w * .1); g.lineTo(k * w * .55 + o.bas * w * .2, -w * .95); g.stroke(); } }   /* kol: dirsekten kırık, başın üstünde (korunma) */
  g.restore(); }
function kapakF1(R, st) { R.kat(0, 1, 0); R.tonGrad(YOL.rect(-200, -200, 2400, 1500), .1, .16, 0, 1080);
  const kx0 = 1120, kx1 = 1740, ky = 330, zy = 820, kr = 62, mx = (kx0 + kx1) / 2;
  R.kat(1, 1, 0); N_boya(R, g => { const r = R_r(9);
    let gr = g.createLinearGradient(0, -40, 0, 120); gr.addColorStop(0, 'rgb(130,24,12)'); gr.addColorStop(1, 'rgb(244,92,26)'); g.fillStyle = gr; g.fillRect(-100, -100, 2200, 260); R_duman(g, -100, 2000, -70, 30, 8, 4, '12,8,8', .7);
    for (let i = 0; i < 4; i++) { const y = 60 + i * 52; g.fillStyle = `rgb(${34 + i * 5},${33 + i * 5},${40 + i * 6})`; g.fillRect(-100, y, 2200, 54); g.fillStyle = 'rgba(255,150,80,.3)'; g.fillRect(-100, y, 2200, 5); for (let x = -60 + r() * 60; x < 2000; x += 150 + r() * 60) { g.fillStyle = 'rgba(10,9,12,.55)'; g.fillRect(x, y + 5, 4, 49); } }   /* tribün basamakları */
    g.fillStyle = 'rgb(36,35,43)'; g.fillRect(-100, 268, 2200, zy - 268);   /* arena duvarı: soğuk taş */
    g.strokeStyle = 'rgba(12,11,15,.85)'; g.lineWidth = 3; for (let j = 0; j < 9; j++) { const y = 268 + j * 62; g.beginPath(); g.moveTo(-100, y); g.lineTo(2100, y); g.stroke(); for (let x = -80 + (j % 2) * 70 + r() * 20; x < 2000; x += 140) { g.beginPath(); g.moveTo(x, y); g.lineTo(x, y + 62); g.stroke(); } }
    g.fillStyle = 'rgb(58,56,66)'; g.fillRect(-100, 258, 2200, 14);
    /* yanlarda basamaklı tribün kanadı: duvarın önüne doğru inen kademeler */
    for (const k of [-1, 1]) for (let i = 0; i < 5; i++) { const xa = k < 0 ? kx0 - 250 - i * 120 : kx1 + 250 + i * 120 - 2000 * 0, yy = zy - 60 - i * 62; g.fillStyle = `rgb(${46 - i * 3},${44 - i * 3},${54 - i * 3})`; if (k < 0) g.fillRect(-100, yy, xa + 100, 64 + i * 62); else g.fillRect(xa, yy, 2100 - xa, 64 + i * 62); g.fillStyle = 'rgba(255,150,80,.28)'; if (k < 0) g.fillRect(-100, yy, xa + 100, 4); else g.fillRect(xa, yy, 2100 - xa, 4); }
    gr = g.createLinearGradient(0, zy, 0, 1080); gr.addColorStop(0, 'rgb(168,100,50)'); gr.addColorStop(1, 'rgb(84,48,28)'); g.fillStyle = gr; g.fillRect(-100, zy, 2200, 300);   /* kum */
    const yol = () => { g.beginPath(); g.moveTo(kx0, zy); g.lineTo(kx0, ky + kr); g.quadraticCurveTo(mx, ky - kr, kx1, ky + kr); g.lineTo(kx1, zy); g.closePath(); };
    g.save(); g.lineWidth = 92; g.strokeStyle = 'rgb(70,66,74)'; g.lineJoin = 'miter'; yol(); g.stroke(); g.lineWidth = 3; g.strokeStyle = 'rgba(14,12,16,.85)'; for (let i = 0; i <= 12; i++) { const u = i / 12, px = kx0 + (kx1 - kx0) * u, py = ky + kr - Math.sin(Math.PI * u) * kr; g.beginPath(); g.moveTo(px, py); g.lineTo(px + (u - .5) * 34, py - 46); g.stroke(); } g.restore();
    yol(); g.save(); g.clip(); gr = g.createRadialGradient(mx, zy - 150, 40, mx, zy - 170, 540); gr.addColorStop(0, 'rgb(255,250,214)'); gr.addColorStop(.42, 'rgb(255,200,90)'); gr.addColorStop(.82, 'rgb(255,112,32)'); gr.addColorStop(1, 'rgb(206,48,18)'); g.fillStyle = gr; g.fillRect(kx0, ky - kr, kx1 - kx0, zy - ky + kr);
    R_duman(g, kx0, kx1, ky - 40, ky + 70, 4, 12, '150,40,16', .45);
    g.strokeStyle = 'rgb(13,10,11)'; g.fillStyle = 'rgb(13,10,11)'; for (const [x, a, l] of [[1230, -1.9, 330], [1405, -1.35, 300], [1560, -1.75, 350], [1660, -1.2, 250], [1320, -1.6, 380]]) { g.lineWidth = 6; g.beginPath(); g.moveTo(x, zy - 90); g.lineTo(x + Math.cos(a) * l, zy - 90 + Math.sin(a) * l); g.stroke(); }   /* arkadakiler: farklı açıda mızraklar */
    for (const [x, s] of [[1290, .6], [1470, .66]]) { g.beginPath(); g.ellipse(x, zy - 300 * s - 40, 30 * s + 8, 36 * s + 8, 0, 0, TAU); g.fill(); g.fillRect(x - 60 * s - 14, zy - 300 * s - 10, 120 * s + 28, 300); }   /* arka sıra gövdeleri */
    g.restore();
    /* kapı kanatları: dışa açık, ağır ahşap, demir kuşak ve kabaralar */
    for (const k of [-1, 1]) { const xm = k < 0 ? kx0 : kx1, xu = xm + k * 150; g.beginPath(); g.moveTo(xm, ky + kr - 6); g.lineTo(xu, ky + kr - 60); g.lineTo(xu, zy + 64); g.lineTo(xm, zy); g.closePath(); gr = g.createLinearGradient(xm, 0, xu, 0); gr.addColorStop(0, 'rgb(150,70,26)'); gr.addColorStop(.25, 'rgb(64,36,22)'); gr.addColorStop(1, 'rgb(30,20,16)'); g.fillStyle = gr; g.fill();
      g.strokeStyle = 'rgba(10,8,8,.7)'; g.lineWidth = 3; for (let i = 1; i < 5; i++) { const xx = xm + k * 30 * i; g.beginPath(); g.moveTo(xx, ky + kr - 6 - 54 * i / 5); g.lineTo(xx, zy + 64 * i / 5); g.stroke(); }
      for (const t of [.14, .5, .86]) { const ya = lerp(ky + kr - 6, zy, t), yb = lerp(ky + kr - 60, zy + 64, t); g.strokeStyle = 'rgb(16,14,16)'; g.lineWidth = 16; g.beginPath(); g.moveTo(xm, ya); g.lineTo(xu, yb); g.stroke(); g.fillStyle = 'rgba(190,200,215,.7)'; for (let i = 0; i < 4; i++) { g.beginPath(); g.arc(lerp(xm, xu, .16 + i * .23), lerp(ya, yb, .16 + i * .23), 3.5, 0, TAU); g.fill(); } }
      g.strokeStyle = 'rgba(255,190,100,.9)'; g.lineWidth = 4; g.beginPath(); g.moveTo(xm, ky + kr - 6); g.lineTo(xm, zy); g.stroke(); }
    /* kuma düşen ışık: tek, yumuşak havuz (şerit yok) */
    g.save(); g.filter = 'blur(22px)'; g.beginPath(); g.moveTo(kx0 + 20, zy + 6); g.lineTo(kx1 - 20, zy + 6); g.lineTo(kx1 + 150, 1100); g.lineTo(kx0 - 640, 1100); g.closePath(); gr = g.createLinearGradient(0, zy, 0, 1080); gr.addColorStop(0, 'rgba(255,206,104,.95)'); gr.addColorStop(1, 'rgba(250,120,40,.5)'); g.fillStyle = gr; g.fill(); g.restore();
    gr = g.createRadialGradient(mx, 560, 280, mx, 560, 900); gr.addColorStop(0, 'rgba(255,120,40,.3)'); gr.addColorStop(1, 'rgba(255,120,40,0)'); g.fillStyle = gr; g.fillRect(-100, -100, 2200, 1300); });
  R.kat(3, 1, 0); N_boya(R, g => { const AS = [[1560, zy + 4, 400, { e: -.1, ad: .1, a: -2.05, kal: 1, L: 1.25 }], [1235, zy + 26, 440, { e: -.24, ad: .17, a: 2.86, kal: 1, L: 1.5 }], [1418, zy + 58, 510, { e: -.3, ad: .24, a: 2.62, kal: 1, L: 1.45 }]];
    g.save(); g.filter = 'blur(14px)'; g.fillStyle = 'rgba(12,9,9,.6)'; for (const [x, y, h] of AS) { g.beginPath(); g.ellipse(x - h * .22, y + h * .16, h * .34, h * .1, -.35, 0, TAU); g.fill(); } g.restore();   /* gölgeler: yumuşak, eğik lekeler */
    for (const [x, y, h, o] of AS) F_asker(g, x, y, h, o);
 });
  /* kalabalık: kümeler, farklı boy, dönen başlar, başının üstünde kollar; kapının önünde boşluk */
  R.kat(4, 1, 0); N_boya(R, g => { const r = R_r(47), L = [];
    for (let i = 0; i < 230; i++) { const k = r(), y = 858 + k * 250 + (r() - .5) * 30, x = -80 + r() * 2080, s = .62 + k * .85 + (r() - .5) * .3;
      const bx = (x - 1240) / 360, by = (y - 915) / 80; if (bx * bx + by * by < 1) continue;   /* boşluk: kapıdan uzaklaşmışlar */
      if (x > 1500 && y < 1010 && r() < .6) continue; if (Math.sin(x / 130 + i) > .55 && k < .6) continue;   /* küme araları */
      const d = Math.hypot(bx, by), kac = clamp(2.2 - d) * (x < 1240 ? -1 : 1), p = r();
      L.push([y, x, s, { egim: kac * .22 + (r() - .5) * .22, om: (r() - .5) * .3, bas: p < .5 ? (r() < .5 ? -1 : 1) * (.4 + r() * .6) : 0, yon: p < .38 ? (x < 1240 ? -1 : (r() < .7 ? 1 : -1)) : 0, kol: r() < .11 ? (r() < .5 ? 2 : (r() < .5 ? 1 : -1)) : 0, renk: `rgb(${Math.round(30 - k * 18)},${Math.round(24 - k * 15)},${Math.round(26 - k * 15)})` }]); }
    L.sort((a, b) => a[0] - b[0]); for (const [y, x, s, o] of L) F_kisi(g, x, y, s, o); });
  R.kat(6, 0, 0); N_boya(R, g => { let gr = g.createRadialGradient(300, 260, 60, 300, 260, 880); gr.addColorStop(0, 'rgba(8,6,8,.9)'); gr.addColorStop(.6, 'rgba(8,6,8,.6)'); gr.addColorStop(1, 'rgba(8,6,8,0)'); g.fillStyle = gr; g.fillRect(-100, -100, 2200, 900);
    gr = g.createLinearGradient(0, 960, 0, 1080); gr.addColorStop(0, 'rgba(6,5,5,0)'); gr.addColorStop(1, 'rgba(6,5,5,.4)'); g.fillStyle = gr; g.fillRect(-100, 960, 2200, 160);
    gr = g.createRadialGradient(1700, 1010, 40, 1700, 1010, 330); gr.addColorStop(0, 'rgba(6,5,5,.8)'); gr.addColorStop(1, 'rgba(6,5,5,0)'); g.fillStyle = gr; g.fillRect(1300, 700, 700, 400); });
}

// ── F2: yüz (P3a'nın aydınlık, keskin yüzü). Arkada seçilebilir alev dilleri ve kıvılcım; arka-sağda ve çene/omuzda yangın yansıması; başlıkta ve omuzda erguvan ──
function kapakF2(R, st) { R.kat(0, 1, 0); R.tonGrad(YOL.rect(-200, -200, 2400, 1500), .09, .13, 0, 1080);
  R.kat(1, 1, 0); N_boya(R, g => { g.fillStyle = 'rgb(14,10,12)'; g.fillRect(-100, -100, 2200, 1300);
    let gr = g.createRadialGradient(1500, 1150, 60, 1500, 1150, 1100); gr.addColorStop(0, 'rgba(236,70,20,.75)'); gr.addColorStop(.55, 'rgba(180,36,14,.35)'); gr.addColorStop(1, 'rgba(120,20,10,0)'); g.fillStyle = gr; g.fillRect(-100, -100, 2200, 1300);
    F_alevler(g, 1540, 1980, 1120, 560, 1040, 6, 5, -1); F_alevler(g, 560, 980, 1120, 100, 165, 4, 11, 1); F_alevler(g, -60, 600, 1120, 100, 165, 5, 13, 1);
    F_kivilcim(g, 700, 1900, 60, 900, 46, 3); F_kivilcim(g, 60, 800, 620, 1000, 16, 8); });
}
let F2_TUVAL = null;
function F2_yuz() { if (F2_TUVAL) return F2_TUVAL; const im = KOLAJ.GOR.n_yuz, c = makeCanvas(im.width, im.height), g = c.getContext('2d'); g.drawImage(im, 0, 0);
  const d = g.getImageData(0, 0, c.width, c.height), a = d.data, K = 180, W = c.width, H = c.height;
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const i = (y * W + x) * 4; let L = .3 * a[i] + .59 * a[i + 1] + .11 * a[i + 2]; if (L > K) { const k = (K + (L - K) * .5) / L; a[i] *= k; a[i + 1] *= k; a[i + 2] *= k; }
    a[i] = Math.min(255, a[i] * 1.12 + 5); a[i + 1] = Math.min(255, a[i + 1] * 1.07); a[i + 2] *= .97;   /* P3a'dan biraz daha aydınlık */
    const v = y / H, mv = clamp((.335 - v) / .05); if (mv > 0) { L = .3 * a[i] + .59 * a[i + 1] + .11 * a[i + 2]; const altin = a[i] > a[i + 2] * 1.5 && L > 80, m = (L < 118 && !altin) ? .6 * mv : 0;   /* başlığın ve yakanın koyu taşları erguvana döner; inci ve altın kalır */
      a[i] = a[i] * (1 - m) + (58 + L * .85) * m; a[i + 1] = a[i + 1] * (1 - m) + (6 + L * .18) * m; a[i + 2] = a[i + 2] * (1 - m) + (70 + L * .98) * m; } }
  g.putImageData(d, 0, 0); g.globalCompositeOperation = 'source-atop';
  let gr = g.createLinearGradient(0, 0, W, 0); gr.addColorStop(0, 'rgba(255,130,40,.5)'); gr.addColorStop(.28, 'rgba(255,130,40,.12)'); gr.addColorStop(.45, 'rgba(255,130,40,0)'); g.fillStyle = gr; g.fillRect(0, 0, W, H);
  gr = g.createLinearGradient(W * .54, 0, W * .9, 0); gr.addColorStop(0, 'rgba(8,7,10,0)'); gr.addColorStop(.55, 'rgba(40,10,8,.5)'); gr.addColorStop(1, 'rgba(8,7,10,.7)'); g.fillStyle = gr; g.fillRect(0, 0, W, H);   /* öte yanda gölge (P3a'dan hafif) */
  gr = g.createLinearGradient(W * .56, 0, W * .8, 0); gr.addColorStop(0, 'rgba(255,84,24,0)'); gr.addColorStop(.5, 'rgba(255,96,26,.6)'); gr.addColorStop(1, 'rgba(255,96,26,.1)'); g.globalCompositeOperation = 'lighter'; g.save(); g.globalCompositeOperation = 'source-atop'; g.fillStyle = gr; g.fillRect(0, 0, W, H); g.restore();   /* arka-sağ kenarda yangın yansıması */
  g.globalCompositeOperation = 'source-atop'; gr = g.createLinearGradient(0, H * .52, 0, H * .68); gr.addColorStop(0, 'rgba(255,96,26,0)'); gr.addColorStop(1, 'rgba(255,96,26,.38)'); g.fillStyle = gr; g.fillRect(0, H * .52, W, H * .2);   /* çene ve boyun: alttan kor ışığı */
  g.globalCompositeOperation = 'destination-out';
  gr = g.createLinearGradient(0, H * .6, 0, H * .73); gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(1, 'rgba(0,0,0,1)'); g.fillStyle = gr; g.fillRect(0, H * .6, W, H);
  gr = g.createLinearGradient(W * .1, 0, W * .34, 0); gr.addColorStop(0, 'rgba(0,0,0,1)'); gr.addColorStop(.5, 'rgba(0,0,0,.6)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(0, 0, W * .34, H);
  gr = g.createLinearGradient(W * .6, 0, W * .78, 0); gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(1, 'rgba(0,0,0,1)'); g.fillStyle = gr; g.fillRect(W * .6, 0, W * .4, H);
  return F2_TUVAL = c; }
function F2_son(ctx) { const c = F2_yuz(), k = 2.3, x = 890, y = -450; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.imageSmoothingQuality = 'high';
  ctx.save(); ctx.filter = 'blur(40px)'; ctx.fillStyle = 'rgb(12,9,11)'; ctx.beginPath(); ctx.moveTo(960, 1200); ctx.lineTo(1000, 760); ctx.lineTo(1100, 620); ctx.lineTo(1560, 620); ctx.lineTo(1640, 800); ctx.lineTo(1700, 1200); ctx.closePath(); ctx.fill(); ctx.restore(); R_duman(ctx, 980, 1640, 900, 1100, 8, 31, '14,10,12', .8);   /* yüzün ve boynun arkası/altı koyu duman: alev yüzün önüne binmez */ ctx.drawImage(c, x, y, c.width * k, c.height * k);
  const gr = ctx.createRadialGradient(1700, 1130, 60, 1700, 1130, 420); gr.addColorStop(0, 'rgba(8,6,6,.85)'); gr.addColorStop(1, 'rgba(8,6,6,0)'); ctx.fillStyle = gr; ctx.fillRect(1250, 700, 700, 400); ctx.restore(); }

// ── F3: iki hükümdar. Theodora önde ve büyük (erguvan, taşlı taç), yangının önünde; Jüstinyen küçük, gövdesi gemiye, başı ona dönük ──
function F3_tac(g, cx, cy, r, f, buyuk) { const h = buyuk ? .62 : .42;   /* altın, taşlı, incili taç; yanlardan inci dizileri (pendilia). Tepede süs yok (haç yok) */
  g.beginPath(); g.moveTo(cx + f * r * .97, cy - r * .2); g.lineTo(cx + f * r * 1.0, cy - r * (.2 + h)); g.quadraticCurveTo(cx, cy - r * (1.02 + h * .75), cx - f * r * 1.0, cy - r * (.3 + h)); g.lineTo(cx - f * r * 1.0, cy - r * .12); g.quadraticCurveTo(cx, cy - r * .62, cx + f * r * .97, cy - r * .2); g.closePath();
  const gr = g.createLinearGradient(cx - r, 0, cx + r, 0); gr.addColorStop(0, 'rgb(240,196,84)'); gr.addColorStop(.5, 'rgb(255,226,130)'); gr.addColorStop(1, 'rgb(214,150,50)'); g.fillStyle = gr; g.fill(); g.strokeStyle = 'rgb(120,70,20)'; g.lineWidth = r * .03; g.stroke();
  const tas = ['rgb(200,30,40)', 'rgb(30,150,110)', 'rgb(140,40,170)', 'rgb(200,30,40)']; for (let i = 0; i < (buyuk ? 4 : 3); i++) { const u = (i + .5) / (buyuk ? 4 : 3), x = cx + f * r * (.8 - u * 1.6), y = cy - r * (.5 + h * .55) - Math.sin(u * Math.PI) * r * .2; g.fillStyle = tas[i]; g.beginPath(); g.ellipse(x, y, r * .1, r * .13, 0, 0, TAU); g.fill(); g.strokeStyle = 'rgb(120,70,20)'; g.stroke(); }
  g.fillStyle = 'rgb(250,244,226)'; for (let i = 0; i <= 9; i++) { const u = i / 9, x = cx + f * r * (.95 - u * 1.9); g.beginPath(); g.arc(x, cy - r * (.24 + h) - Math.sin(u * Math.PI) * r * .3, r * .055, 0, TAU); g.fill(); }
  for (const dx of [-.3, -.46]) for (let i = 0; i < (buyuk ? 7 : 4); i++) { g.beginPath(); g.arc(cx + f * r * dx - f * i * r * .012, cy - r * .2 + i * r * .17, r * .058, 0, TAU); g.fill(); } }
function F3_bas(g, cx, cy, r, f) { g.beginPath(); g.arc(cx, cy, r, 0, TAU); g.fill();   /* profil: alın, burun, dudak, çene */
  g.beginPath(); g.moveTo(cx + f * r * .6, cy - r * .8); g.lineTo(cx + f * r * .98, cy - r * .12); g.lineTo(cx + f * r * 1.24, cy + r * .3); g.lineTo(cx + f * r * 1.02, cy + r * .4); g.lineTo(cx + f * r * 1.08, cy + r * .56); g.lineTo(cx + f * r * .98, cy + r * .66); g.lineTo(cx + f * r * 1.0, cy + r * .86); g.quadraticCurveTo(cx + f * r * .8, cy + r * 1.18, cx + f * r * .2, cy + r * 1.1); g.lineTo(cx - f * r * .5, cy + r * .6); g.closePath(); g.fill(); }
function kapakF3(R, st) { R.kat(0, 1, 0); R.tonGrad(YOL.rect(-200, -200, 2400, 1500), .1, .16, 0, 1080);
  R.kat(1, 1, 0); N_boya(R, g => { const r = R_r(23);
    let gr = g.createLinearGradient(0, 0, 0, 1080); gr.addColorStop(0, 'rgb(8,28,44)'); gr.addColorStop(.74, 'rgb(26,96,118)'); gr.addColorStop(.76, 'rgb(12,50,66)'); gr.addColorStop(1, 'rgb(6,22,30)'); g.fillStyle = gr; g.fillRect(-100, -100, 2200, 1300);
    for (let i = 0; i < 16; i++) { g.fillStyle = `rgba(130,200,210,${.12 + r() * .22})`; g.beginPath(); g.ellipse(100 + r() * 900, 850 + r() * 200, 40 + r() * 90, 2.6, 0, 0, TAU); g.fill(); }
    g.save(); g.filter = 'blur(90px)'; gr = g.createLinearGradient(0, 0, 0, 1080); gr.addColorStop(0, 'rgb(150,26,12)'); gr.addColorStop(.5, 'rgb(232,62,20)'); gr.addColorStop(1, 'rgb(255,150,44)'); g.fillStyle = gr; g.beginPath(); g.moveTo(1130, -200); g.lineTo(2200, -200); g.lineTo(2200, 1300); g.lineTo(1010, 1300); g.closePath(); g.fill(); g.restore();   /* yangın: yumuşak sınır, bıçak çizgisi yok */
    F_alevler(g, 1100, 1980, 1120, 520, 1060, 9, 7, -1); F_kivilcim(g, 900, 1900, 40, 700, 40, 5);
    R_duman(g, 1100, 2100, -80, 120, 8, 6, '14,9,9', .8); });
  R.kat(2, 1, 0); { const q = P_gemiYol(400, 900, 52), { X, Y } = q; for (let i = 0; i < 6; i++) { const u = -1.75 + i * .5; R.cizgi(YOL.poly([[X(u), Y(.25)], [X(u - .5), Y(-.8)]], false), 3, .05, 1); }
    for (const p of [q.govde, q.direk, q.seren]) R.dolgu(p, 'rgb(6,10,14)'); R.dolgu(q.yel, 'rgb(236,214,160)');
    N_boya(R, g => { const fx = X(2.98), fy = Y(1.32), gr = g.createRadialGradient(fx, fy, 2, fx, fy, 80); gr.addColorStop(0, 'rgba(255,240,170,.9)'); gr.addColorStop(1, 'rgba(255,220,120,0)'); g.fillStyle = gr; g.fillRect(fx - 90, fy - 90, 180, 180); g.fillStyle = 'rgb(255,248,210)'; g.fillRect(fx - 6, fy - 9, 12, 18);
      const k = g.createRadialGradient(300, 160, 60, 300, 160, 900); k.addColorStop(0, 'rgba(4,8,12,.8)'); k.addColorStop(1, 'rgba(4,8,12,0)'); g.fillStyle = k; g.fillRect(-100, -100, 1500, 1200);
      g.fillStyle = 'rgb(8,12,16)'; g.beginPath(); g.moveTo(560, 1100); g.lineTo(620, 1010); g.lineTo(1300, 990); g.lineTo(1300, 1100); g.closePath(); g.fill(); }); }   /* rıhtım */
  R.kat(3, 1, 0); N_boya(R, g => { const K = 'rgb(12,14,20)', jx = 815, jy = 664, jr = 60;   /* Jüstinyen: gövde gemiye (sola) yürür, baş geriye (sağa) dönük */
    const govde = (dx, renk) => { g.fillStyle = renk; g.beginPath(); g.moveTo(jx - 50 + dx, jy + 62); g.quadraticCurveTo(jx + 96 + dx, jy + 70, jx + 104 + dx, jy + 190); g.quadraticCurveTo(jx + 150 + dx, jy + 380, jx + 96 + dx, 1090); g.lineTo(jx - 290, 1090); g.quadraticCurveTo(jx - 190, jy + 330, jx - 128, jy + 150); g.quadraticCurveTo(jx - 110, jy + 76, jx - 50 + dx, jy + 62); g.closePath(); g.fill(); };
    govde(7, 'rgb(255,150,60)'); govde(0, K);
    g.fillStyle = K; g.beginPath(); g.moveTo(jx - 120, jy + 170); g.lineTo(jx - 250, jy + 250); g.lineTo(jx - 240, jy + 282); g.lineTo(jx - 100, jy + 230); g.closePath(); g.fill();   /* kol: gemiye doğru */
    g.strokeStyle = 'rgba(226,190,110,.8)'; g.lineWidth = 5; g.beginPath(); g.moveTo(jx - 60, jy + 76); g.quadraticCurveTo(jx - 150, jy + 400, jx - 250, 1080); g.stroke();   /* pelerinde tek altın şerit */
    g.fillStyle = 'rgb(255,150,60)'; F3_bas(g, jx + 5, jy, jr, 1); g.fillStyle = 'rgb(20,14,16)'; F3_bas(g, jx, jy, jr, 1); F3_tac(g, jx, jy, jr, 1, false); });
  R.kat(4, 1, 0); N_boya(R, g => { const tx = 1262, ty = 330, tr = 138, M = 'rgb(112,30,134)';   /* Theodora: önde, büyük, sola (ona) bakar */
    const manto = (dx, renk) => { g.fillStyle = renk; g.beginPath(); g.moveTo(tx - 70, ty + 150); g.quadraticCurveTo(tx - 250, ty + 200, tx - 300 + dx * 0, ty + 330); g.quadraticCurveTo(tx - 330, ty + 520, tx - 270, 1100); g.lineTo(tx + 120 + dx, 1100); g.quadraticCurveTo(tx + 130 + dx, ty + 520, tx + 196 + dx, ty + 380); g.quadraticCurveTo(tx + 230 + dx, ty + 220, tx + 60 + dx, ty + 150); g.closePath(); g.fill(); };
    manto(9, 'rgb(255,170,70)'); manto(0, M);
    let gr = g.createLinearGradient(tx - 300, 0, tx + 200, 0); gr.addColorStop(0, 'rgba(30,8,40,.6)'); gr.addColorStop(.6, 'rgba(30,8,40,0)'); g.fillStyle = gr; manto(0, gr);
    g.strokeStyle = 'rgba(60,14,76,.9)'; g.lineWidth = 6; for (const [a, b] of [[-150, -200], [-40, -70], [70, 60]]) { g.beginPath(); g.moveTo(tx + a, ty + 330); g.quadraticCurveTo(tx + a - 10, ty + 560, tx + b, 1080); g.stroke(); }
    g.fillStyle = 'rgb(22,14,16)'; g.fillRect(tx - 50, ty + 90, 110, 100);   /* boyun */
    g.beginPath(); g.moveTo(tx - 150, ty + 196); g.quadraticCurveTo(tx, ty + 120, tx + 140, ty + 190); g.quadraticCurveTo(tx + 150, ty + 250, tx + 120, ty + 268); g.quadraticCurveTo(tx, ty + 210, tx - 130, ty + 280); g.closePath(); gr = g.createLinearGradient(tx - 150, 0, tx + 150, 0); gr.addColorStop(0, 'rgb(236,190,80)'); gr.addColorStop(1, 'rgb(255,214,110)'); g.fillStyle = gr; g.fill();   /* altın yaka */
    for (let i = 0; i < 5; i++) { const u = (i + .5) / 5, x = tx - 120 + u * 230, y = ty + 235 - Math.sin(u * Math.PI) * 44; g.fillStyle = ['rgb(200,30,40)', 'rgb(30,150,110)', 'rgb(250,244,226)', 'rgb(30,150,110)', 'rgb(200,30,40)'][i]; g.beginPath(); g.arc(x, y, 13, 0, TAU); g.fill(); }
        g.fillStyle = 'rgb(22,14,16)'; g.beginPath(); g.arc(tx + 120, ty + 40, 64, 0, TAU); g.fill(); F3_bas(g, tx, ty, tr, -1); F3_tac(g, tx, ty, tr, -1, true); });
  R.kat(7, 0, 0); N_boya(R, g => { let gr = g.createRadialGradient(1700, 1090, 60, 1700, 1090, 420); gr.addColorStop(0, 'rgba(8,6,6,.9)'); gr.addColorStop(1, 'rgba(8,6,6,0)'); g.fillStyle = gr; g.fillRect(1250, 650, 700, 450);
    gr = g.createLinearGradient(0, 980, 0, 1080); gr.addColorStop(0, 'rgba(8,6,6,0)'); gr.addColorStop(1, 'rgba(8,6,6,.6)'); g.fillStyle = gr; g.fillRect(-100, 980, 2200, 120); });
}

// ── F4: direksiz geniş açıklık (düz lento, alçak taş korkuluk); yanan şehrin önünde büyük, açık yelkenli kaçış gemisi; kıvrımlı duman kütleleri ──
function kapakF4(R, st) { P_duvar(R, .92); const x0 = 960, x1 = 2040, y0 = 84, y1 = 800, w = x1 - x0, dz = 500, gw = 900;
  R.kat(2, 1, 0); N_boya(R, g => { const gr = g.createRadialGradient(x0 + w / 2, 480, 300, x0 + w / 2, 480, 1200); gr.addColorStop(0, 'rgba(244,84,28,.66)'); gr.addColorStop(1, 'rgba(244,84,28,0)'); g.fillStyle = gr; g.fillRect(-100, -300, 2200, 1500); });
  R.kat(3, 1, 0); N_boya(R, g => { const r = R_r(17); g.save(); g.beginPath(); g.rect(x0, y0, w, y1 - y0); g.clip();
    let gr = g.createLinearGradient(0, y0, 0, dz); gr.addColorStop(0, 'rgb(110,20,12)'); gr.addColorStop(.5, 'rgb(220,56,20)'); gr.addColorStop(.88, 'rgb(255,140,38)'); gr.addColorStop(1, 'rgb(255,214,116)'); g.fillStyle = gr; g.fillRect(x0, y0, w, dz - y0);
    F_bulut(g, x0 + 90, dz - 30, 34, 3); F_bulut(g, x0 + 560, dz - 30, 42, 8); F_bulut(g, x0 + 800, dz - 30, 26, 13);
    g.save(); g.filter = 'blur(16px)'; for (let i = 0; i < 12; i++) { g.fillStyle = r() < .5 ? 'rgba(255,226,130,.9)' : 'rgba(255,150,44,.9)'; g.beginPath(); g.ellipse(x0 + r() * w, dz - 30, 50 + r() * 70, 30 + r() * 50, 0, 0, TAU); g.fill(); } g.restore();
    F_alevler(g, x0, x1, dz - 6, 90, 200, 10, 21, 1);
    g.fillStyle = 'rgb(20,12,11)'; g.beginPath(); g.moveTo(x0, dz + 6); let x = x0; while (x < x1) { const bw = 50 + r() * 80, bh = 22 + r() * 54; g.lineTo(x, dz - bh); if (r() < .5) g.lineTo(x + bw / 2, dz - bh - bw * .2); g.lineTo(x + bw, dz - bh); x += bw; } g.lineTo(x1, dz + 6); g.closePath(); g.fill();   /* kubbesiz çatılar */
    gr = g.createLinearGradient(0, dz, 0, y1); gr.addColorStop(0, 'rgb(190,62,24)'); gr.addColorStop(1, 'rgb(60,18,14)'); g.fillStyle = gr; g.fillRect(x0, dz, w, y1 - dz);
    for (let i = 0; i < 18; i++) { g.fillStyle = `rgba(255,${150 + Math.round(r() * 60)},70,${.25 + r() * .4})`; g.beginPath(); g.ellipse(x0 + r() * w, dz + 16 + r() * (y1 - dz - 110), 30 + r() * 80, 2.6, 0, 0, TAU); g.fill(); } g.restore(); });
  R.kat(4, 1, 0); R.klipYol(YOL.rect(x0, y0, w, y1 - y0)); { const q = P_gemiYol(x0 + 400, 664, 78), { X, Y } = q;
    for (let i = 0; i < 7; i++) { const u = -1.9 + i * .5; R.cizgi(YOL.poly([[X(u), Y(.25)], [X(u - .5), Y(-.75)]], false), 5, .05, 1); }
    R.dolgu(q.govde, 'rgb(14,9,9)'); R.dolgu(q.direk, 'rgb(14,9,9)'); R.dolgu(q.seren, 'rgb(14,9,9)'); R.dolgu(q.yel, g => { const gr = g.createLinearGradient(X(-2), Y(4.5), X(1.4), Y(1.2)); gr.addColorStop(0, 'rgb(255,240,196)'); gr.addColorStop(1, 'rgb(236,196,112)'); return gr; });
    N_boya(R, g => { g.strokeStyle = 'rgba(150,100,50,.6)'; g.lineWidth = 3; for (const u of [.3, .6]) { g.beginPath(); g.moveTo(X(1.45 - u * 3.5), Y(2.2 + u * 2.3)); g.quadraticCurveTo(X(.2 - u * 2), Y(1.6 + u * 1.2), X(-.2 - u * 1.4), Y(1.25 + u * 1.5)); g.stroke(); }
      const fx = X(2.98), fy = Y(1.32), gr = g.createRadialGradient(fx, fy, 2, fx, fy, 90); gr.addColorStop(0, 'rgba(255,244,190,.95)'); gr.addColorStop(1, 'rgba(255,220,120,0)'); g.fillStyle = gr; g.fillRect(fx - 100, fy - 100, 200, 200); g.fillStyle = 'rgb(255,250,220)'; g.fillRect(fx - 8, fy - 12, 16, 24);
      g.fillStyle = 'rgba(255,236,180,.5)'; g.beginPath(); g.ellipse(X(0), Y(-.75), 250, 7, 0, 0, TAU); g.fill(); }); } R.klipBitir();
  R.kat(5, 1, 0); N_boya(R, g => { g.fillStyle = 'rgb(40,31,30)'; g.fillRect(x0 - 80, y0 - 90, w + 160, 90); g.fillRect(x0 - 80, y0, 80, y1 - y0 + 60); g.fillRect(x1, y0, 80, y1 - y0 + 60);
    g.fillStyle = 'rgb(34,26,26)'; g.fillRect(x0 - 80, y1 - 84, w + 160, 150); g.fillStyle = 'rgb(56,42,38)'; g.fillRect(x0 - 104, y1 - 104, w + 208, 26);   /* alçak, dolu taş korkuluk ve harpuşta (parmaklık yok) */
    g.strokeStyle = 'rgba(12,9,9,.8)'; g.lineWidth = 3; for (let i = 1; i < 6; i++) { const xx = x0 - 80 + (w + 160) * i / 6; g.beginPath(); g.moveTo(xx, y0 - 90); g.lineTo(xx, y0); g.stroke(); g.beginPath(); g.moveTo(xx + 40, y1 - 78); g.lineTo(xx + 40, y1 + 66); g.stroke(); } for (let i = 1; i < 5; i++) for (const xx of [x0 - 80, x1]) { g.beginPath(); g.moveTo(xx, y0 + (y1 - y0) * i / 5); g.lineTo(xx + 80, y0 + (y1 - y0) * i / 5); g.stroke(); }
    g.fillStyle = 'rgba(255,150,66,.7)'; g.fillRect(x0 - 104, y1 - 104, w + 208, 5); g.fillRect(x0 - 6, y0, 6, y1 - y0 - 104); g.fillRect(x1, y0, 6, y1 - y0 - 104); g.fillRect(x0, y0 - 5, w, 5);
    R_duman(g, x0 + 100, x1 + 200, y0 - 120, y0 + 10, 5, 8, '14,10,10', .55); });
  P_solKarart(R, .62); P_altKarart(R, 880, .85);
}

// ── F1v2: F1'in ikinci sürümü (Neon ve Carbon'un 4. tur ortak üç önerisi). Büyük kapı, tek parça ışık, 1 iri öncü + 2 arka asker, paralel mızrak demeti, solda yükselen kalabalık ──
function F_asker2(g, x, y, h, o = {}) { const P = (pts) => () => { g.beginPath(); pts.forEach(([a, b], i) => i ? g.lineTo(a * h, b * h) : g.moveTo(a * h, b * h)); g.closePath(); }, E = (cx, cy, rx, ry, rot = 0, a0 = 0, a1 = TAU) => () => { g.beginPath(); g.ellipse(cx * h, cy * h, rx * h, ry * h, rot, a0, a1); g.closePath(); };
  const dx = -.848, dy = .53, ex = .1, ey = -.6, sp = (t, n) => [ex + dx * t - dy * n, ey + dy * t + dx * n], w = .011;
  const parca = [P([[.02, -.47], [.13, -.47], [.275, 0], [.2, 0]]), P([[-.1, -.47], [.05, -.47], [-.12, -.23], [-.225, 0], [-.3, 0], [-.235, -.25]])];   /* konik bacaklar: biri önde */
  if (o.pel !== false) parca.push(P([[0, -.8], [.14, -.79], [.3, -.47], [.35, -.17], [.2, -.27], [.1, -.5]]));   /* pelerin: arkaya savrulur */
  parca.push(P([[-.2, -.77], [.09, -.83], [.15, -.5], [.15, -.36], [-.17, -.36], [-.12, -.52]]));   /* öne eğik gövde, etek */
  parca.push(E(-.13, -.895, .062, .075), E(-.13, -.905, .08, .105, 0, Math.PI, TAU), P([[-.225, -.915], [-.13, -.915], [-.13, -.895], [-.225, -.895]]), P([[-.07, -.92], [-.03, -.8], [-.1, -.84]]), P([[-.2, -1.0], [-.13, -1.075], [-.03, -1.06], [.03, -.96], [.0, -.9], [-.05, -.97], [-.13, -1.01]]));   /* baş, miğfer, siperlik, ense, sorguç sırtı */
  parca.push(E(-.26, -.6, .13, .22, -.1));   /* kalkan */
  parca.push(P([sp(-.6, w), sp(.78, w), sp(.78, -w), sp(-.6, -w)]), P([[.1, -.76], [.17, -.74], [.13, -.57], [.07, -.6]]));   /* mızrak sapı, kol */
  g.save(); g.translate(x, y); g.lineJoin = 'round'; g.strokeStyle = 'rgba(255,168,72,.95)'; g.lineWidth = o.kontur || 6; for (const p of parca) { p(); g.stroke(); }
  g.fillStyle = 'rgb(12,9,10)'; for (const p of parca) { p(); g.fill(); }
  const uc = P([sp(.77, .04), sp(.98, 0), sp(.77, -.04)]); g.fillStyle = 'rgb(255,246,224)'; uc(); g.fill(); g.fillStyle = 'rgb(176,150,120)'; P([sp(.77, .04), sp(.98, 0), sp(.77, 0)])(); g.fill();   /* uç: sıcak fildişi çelik, alt yüzü gölgeli; dış parlama yok */
  g.strokeStyle = 'rgba(255,214,150,.75)'; g.lineWidth = 2.5; g.beginPath(); g.moveTo(...sp(.42, -w).map(v => v * h)); g.lineTo(...sp(.77, -w).map(v => v * h)); g.stroke(); g.restore(); }
function kapakF1v2(R, st) { R.kat(0, 1, 0); R.tonGrad(YOL.rect(-200, -200, 2400, 1500), .1, .16, 0, 1080);
  const kx0 = 1010, kx1 = 1850, ky = 320, zy = 850, kr = 95, mx = (kx0 + kx1) / 2;   /* kemer tepesi y≈225 (kare yüksekliğinin ~%79'u), sol kenar %52,6 */
  const tepe = x => x <= 520 ? 775 : x < 820 ? lerp(775, 965, (x - 520) / 300) : x < 1060 ? 968 : x < 1200 ? lerp(968, 932, (x - 1060) / 140) : 932;
  R.kat(1, 1, 0); N_boya(R, g => { const r = R_r(9);
    let gr = g.createLinearGradient(0, -40, 0, 120); gr.addColorStop(0, 'rgb(120,20,12)'); gr.addColorStop(1, 'rgb(214,66,22)'); g.fillStyle = gr; g.fillRect(-100, -100, 2200, 260); R_duman(g, -100, 2000, -70, 40, 9, 4, '12,8,8', .75);
    g.fillStyle = 'rgb(32,31,39)'; g.fillRect(-100, 60, 2200, zy - 60);   /* arena duvarı */
    for (let i = 0; i < 3; i++) { const y = 60 + i * 50; g.fillStyle = `rgb(${30 + i * 5},${29 + i * 5},${36 + i * 6})`; g.fillRect(-100, y, 2200, 52); g.fillStyle = 'rgba(255,150,80,.3)'; g.fillRect(-100, y, 2200, 4); }
    g.strokeStyle = 'rgba(12,11,15,.8)'; g.lineWidth = 3; for (let j = 0; j < 7; j++) { const y = 212 + j * 62; g.beginPath(); g.moveTo(940, y); g.lineTo(2100, y); g.stroke(); for (let x = 950 + (j % 2) * 70; x < 2000; x += 140) { g.beginPath(); g.moveTo(x, y); g.lineTo(x, y + 62); g.stroke(); } }
    for (let i = 0; i < 5; i++) { const y = 560 + i * 58, xs = 1000 - i * 30; g.fillStyle = `rgb(${24 + i * 4},${22 + i * 3},${28 + i * 3})`; g.fillRect(-100, y, xs + 100, 300); g.fillStyle = `rgba(255,160,90,${.16 + i * .05})`; g.fillRect(-100, y, xs + 100, 3.5); }   /* rakamın altında tribün basamakları: düşük parlaklık, soluk sıcak üst kenar */
    gr = g.createLinearGradient(0, zy, 0, 1080); gr.addColorStop(0, 'rgb(170,98,46)'); gr.addColorStop(1, 'rgb(80,44,26)'); g.fillStyle = gr; g.fillRect(900, zy, 1200, 300);   /* kum */
    const yol = () => { g.beginPath(); g.moveTo(kx0, zy); g.lineTo(kx0, ky); g.quadraticCurveTo(mx, ky - kr * 2, kx1, ky); g.lineTo(kx1, zy); g.closePath(); };
    g.save(); g.lineWidth = 100; g.strokeStyle = 'rgb(60,56,64)'; g.lineJoin = 'miter'; yol(); g.stroke(); g.lineWidth = 3; g.strokeStyle = 'rgba(14,12,16,.85)'; for (let i = 0; i <= 14; i++) { const u = i / 14, px = kx0 + (kx1 - kx0) * u, py = ky - Math.sin(Math.PI * u) * kr; g.beginPath(); g.moveTo(px, py); g.lineTo(px + (u - .5) * 40, py - 50); g.stroke(); } g.restore();
    yol(); g.save(); g.clip(); g.fillStyle = 'rgb(184,29,19)'; g.fillRect(kx0, ky - kr, kx1 - kx0, zy - ky + kr);   /* içi tek parça ışık: merkezde sarı-beyaz, kenarlarda kızıl */
    gr = g.createRadialGradient(mx - 30, zy - 330, 40, mx - 30, zy - 300, 600); gr.addColorStop(0, 'rgb(255,252,232)'); gr.addColorStop(.36, 'rgb(255,236,150)'); gr.addColorStop(.62, 'rgb(255,164,50)'); gr.addColorStop(.84, 'rgb(240,90,26)'); gr.addColorStop(1, 'rgba(184,29,19,0)'); g.fillStyle = gr; g.fillRect(kx0, ky - kr, kx1 - kx0, zy - ky + kr);
    R_duman(g, kx0, kx1, ky - 90, ky + 20, 5, 12, '110,20,12', .5); g.restore();
    g.save(); g.strokeStyle = 'rgba(255,130,50,.9)'; g.lineWidth = 5; yol(); g.stroke(); g.restore();
    for (const k of [-1, 1]) { const xm = k < 0 ? kx0 : kx1, xu = xm + k * 150; g.beginPath(); g.moveTo(xm, ky - 6); g.lineTo(xu, ky - 64); g.lineTo(xu, zy + 70); g.lineTo(xm, zy); g.closePath(); g.fillStyle = 'rgb(18,11,8)'; g.fill();   /* kanatlar: ışığı kesen koyu siluet */
      g.strokeStyle = 'rgba(60,40,30,.9)'; g.lineWidth = 12; for (const t of [.16, .5, .84]) { g.beginPath(); g.moveTo(xm, lerp(ky - 6, zy, t)); g.lineTo(xu, lerp(ky - 64, zy + 70, t)); g.stroke(); }
      g.strokeStyle = 'rgb(255,150,56)'; g.lineWidth = 4; g.beginPath(); g.moveTo(xm, ky - 6); g.lineTo(xm, zy); g.stroke(); g.strokeStyle = 'rgba(255,150,56,.35)'; g.lineWidth = 2.5; g.beginPath(); g.moveTo(xm, ky - 6); g.lineTo(xu, ky - 64); g.lineTo(xu, zy + 70); g.stroke(); }
    g.save(); g.filter = 'blur(26px)'; g.beginPath(); g.moveTo(kx0 + 20, zy + 6); g.lineTo(kx1 - 20, zy + 6); g.lineTo(kx1 + 120, 1100); g.lineTo(kx0 - 520, 1100); g.closePath(); gr = g.createLinearGradient(0, zy, 0, 1080); gr.addColorStop(0, 'rgba(255,214,120,.95)'); gr.addColorStop(1, 'rgba(250,124,40,.55)'); g.fillStyle = gr; g.fill(); g.restore();
    gr = g.createRadialGradient(mx, 520, 300, mx, 520, 900); gr.addColorStop(0, 'rgba(255,90,30,.26)'); gr.addColorStop(1, 'rgba(255,90,30,0)'); g.fillStyle = gr; g.fillRect(-100, -100, 2200, 1300); });
  R.kat(3, 1, 0); N_boya(R, g => { F_asker2(g, 1770, zy + 4, 350, { pel: false, kontur: 5 }); F_asker2(g, 1590, zy + 10, 400, { pel: false, kontur: 5 });
    g.save(); g.filter = 'blur(16px)'; g.fillStyle = 'rgba(12,9,9,.55)'; g.beginPath(); g.ellipse(1250, 1000, 250, 46, -.12, 0, TAU); g.fill(); g.restore();
    F_asker2(g, 1320, 990, 600, { kontur: 7 }); });
  R.kat(4, 1, 0); N_boya(R, g => { const r = R_r(61), L = [];   /* kalabalık: solda yükselen sıkışık baş-omuz yığını, mızrakların ucunda boşluk, sağda askerlerin bileklerini örten ön siluet; kol yok */
    for (let i = 0; i < 135; i++) { const x = -90 + r() * 2100, t0 = tepe(x), k = Math.pow(r(), .7), y = t0 + 30 + k * (1110 - t0) + (r() - .5) * 26, s = 1.0 + k * .75 + (r() - .5) * .3, p = r(), sol = x < 900;
      L.push([y, x, s, k, { egim: (sol ? -.1 : .08) * r() + (r() - .5) * .16, om: (r() - .5) * .3, bas: p < .45 ? (r() < .5 ? -1 : 1) * (.4 + r() * .6) : 0, yon: p < .3 ? (r() < .6 ? -1 : 1) : 0, kol: 0 }]); }
    L.sort((a, b) => a[0] - b[0]); for (const [y, x, s, k, o] of L) { const isik = clamp(1.15 - Math.abs(x - 1150) / 1100) * (1 - k * .75); if (isik > .08) { g.save(); g.translate(5, -4); F_kisi(g, x, y, s, { ...o, renk: `rgba(255,${Math.round(150 + 40 * isik)},80,${.75 * isik})` }); g.restore(); }
      const c = 30 - k * 19; F_kisi(g, x, y, s, { ...o, renk: `rgb(${Math.round(c)},${Math.round(c * .8)},${Math.round(c * .84)})` }); } });
  R.kat(6, 0, 0); N_boya(R, g => { let gr = g.createRadialGradient(300, 240, 60, 300, 240, 820); gr.addColorStop(0, 'rgba(8,6,8,.9)'); gr.addColorStop(.62, 'rgba(8,6,8,.58)'); gr.addColorStop(1, 'rgba(8,6,8,0)'); g.fillStyle = gr; g.fillRect(-100, -100, 2200, 880);
    gr = g.createLinearGradient(0, 980, 0, 1080); gr.addColorStop(0, 'rgba(6,5,5,0)'); gr.addColorStop(1, 'rgba(6,5,5,.45)'); g.fillStyle = gr; g.fillRect(-100, 980, 2200, 120);
    gr = g.createRadialGradient(1700, 1040, 40, 1700, 1040, 300); gr.addColorStop(0, 'rgba(6,5,5,.7)'); gr.addColorStop(1, 'rgba(6,5,5,0)'); g.fillStyle = gr; g.fillRect(1300, 740, 700, 360); });
}

// F1v3 askeri: basık kubbeli miğfer (sorguç yok), kalın boyun, omuz üstünden saplayan görünür kol ve el; adım, kalkan konumu ve açısı parametreli (üçü kopya değil)
function F_asker3(g, x, y, h, o = {}) { const P = (pts) => () => { g.beginPath(); pts.forEach(([a, b], i) => i ? g.lineTo(a * h, b * h) : g.moveTo(a * h, b * h)); g.closePath(); }, E = (cx, cy, rx, ry, rot = 0, a0 = 0, a1 = TAU) => () => { g.beginPath(); g.ellipse(cx * h, cy * h, rx * h, ry * h, rot, a0, a1); g.closePath(); };
  const dx = -.848, dy = .53, ex = o.alt ? .1 : .13, ey = o.alt ? -.6 : -.93, sp = (t, n) => [ex + dx * t - dy * n, ey + dy * t + dx * n], w = .011, ad = o.adim || 1, kx = o.kx || 0, kyy = o.ky || 0;
  const parca = [P([[.02, -.47], [.13, -.47], [.13 + .145 * ad, 0], [.06 + .14 * ad, 0]]), P([[-.1, -.47], [.05, -.47], [-.05 - .07 * ad, -.23], [-.225 * ad, 0], [-.3 * ad, 0], [-.1 - .135 * ad, -.25]])];
  if (o.pel !== false) parca.push(P([[0, -.8], [.14, -.79], [.3, -.47], [.35, -.17], [.2, -.27], [.1, -.5]]));
  parca.push(P([[-.2, -.77], [.09, -.83], [.15, -.5], [.15, -.36], [-.17, -.36], [-.12, -.52]]));
  parca.push(P([[-.19, -.85], [-.07, -.87], [-.02, -.78], [-.2, -.76]]));   /* boyun: kalın */
  parca.push(E(-.13, -.895, .064, .075), E(-.13, -.9, .083, .088, 0, Math.PI, TAU), P([[-.235, -.912], [-.13, -.912], [-.13, -.89], [-.235, -.89]]), P([[-.065, -.915], [-.02, -.8], [-.1, -.83]]));   /* baş; basık kubbeli miğfer, siperlik, ense */
  parca.push(E(-.26 + kx, -.6 + kyy, .13, .22, -.1 + (o.kr || 0)));   /* kalkan */
  parca.push(P([sp(-(o.arka || .3), w), sp(.8, w), sp(.8, -w), sp(-(o.arka || .3), -w)]));   /* mızrak sapı */
  const kol = () => { g.beginPath(); g.moveTo(.06 * h, -.79 * h); g.lineTo(.25 * h, -.86 * h); g.lineTo(.14 * h, -.935 * h); };   /* kol: dirsek arkada, el omuz üstünde mızrakta (şiş değil, tutulan mızrak) */
  if (o.alt) parca.push(P([[.1, -.76], [.17, -.74], [.13, -.57], [.07, -.6]])); else parca.push(E(.135, -.938, .036, .036));
  g.save(); g.translate(x, y); g.lineJoin = 'round'; g.strokeStyle = 'rgba(255,168,72,.95)'; g.lineWidth = o.kontur || 6; for (const p of parca) { p(); g.stroke(); }
  g.lineCap = 'round'; if (!o.alt) { g.lineWidth = h * .06 + (o.kontur || 6); kol(); g.stroke(); }
  g.fillStyle = 'rgb(12,9,10)'; for (const p of parca) { p(); g.fill(); } if (!o.alt) { g.strokeStyle = 'rgb(12,9,10)'; g.lineWidth = h * .06; kol(); g.stroke(); }
  g.fillStyle = 'rgb(255,246,224)'; P([sp(.79, .04), sp(1.0, 0), sp(.79, -.04)])(); g.fill(); g.fillStyle = 'rgb(176,150,120)'; P([sp(.79, .04), sp(1.0, 0), sp(.79, 0)])(); g.fill();
  g.strokeStyle = 'rgba(255,214,150,.75)'; g.lineWidth = 2.5; g.beginPath(); g.moveTo(...sp(.5, -w).map(v => v * h)); g.lineTo(...sp(.79, -w).map(v => v * h)); g.stroke(); g.restore(); }
function kapakF1v3(R, st) { R.kat(0, 1, 0); R.tonGrad(YOL.rect(-200, -200, 2400, 1500), .1, .16, 0, 1080);
  const kx0 = 1040, kx1 = 1876, ky = 320, zy = 850, kr = 95, mx = (kx0 + kx1) / 2;   /* kemer tepesi y≈225 (kare yüksekliğinin ~%79'u), sol kenar %52,6 */
  const tepe = x => x <= 520 ? 775 : x < 820 ? lerp(775, 965, (x - 520) / 300) : x < 1060 ? 968 : x < 1200 ? lerp(968, 935, (x - 1060) / 140) : x < 1400 ? 935 : x < 1520 ? lerp(935, 862, (x - 1400) / 120) : 862;
  R.kat(1, 1, 0); N_boya(R, g => { const r = R_r(9);
    let gr = g.createLinearGradient(0, -40, 0, 120); gr.addColorStop(0, 'rgb(120,20,12)'); gr.addColorStop(1, 'rgb(214,66,22)'); g.fillStyle = gr; g.fillRect(-100, -100, 2200, 260); R_duman(g, -100, 2000, -70, 40, 9, 4, '12,8,8', .75);
    g.fillStyle = 'rgb(32,31,39)'; g.fillRect(-100, 60, 2200, zy - 60);   /* arena duvarı */
    for (let i = 0; i < 3; i++) { const y = 60 + i * 50; g.fillStyle = `rgb(${30 + i * 5},${29 + i * 5},${36 + i * 6})`; g.fillRect(-100, y, 2200, 52); g.fillStyle = 'rgba(255,150,80,.3)'; g.fillRect(-100, y, 2200, 4); }
    g.strokeStyle = 'rgba(12,11,15,.8)'; g.lineWidth = 3; for (let j = 0; j < 7; j++) { const y = 212 + j * 62; g.beginPath(); g.moveTo(940, y); g.lineTo(2100, y); g.stroke(); for (let x = 950 + (j % 2) * 70; x < 2000; x += 140) { g.beginPath(); g.moveTo(x, y); g.lineTo(x, y + 62); g.stroke(); } }
    for (let i = 0; i < 5; i++) { const y = 560 + i * 58, xs = 1000 - i * 30; g.fillStyle = `rgb(${24 + i * 4},${22 + i * 3},${28 + i * 3})`; g.fillRect(-100, y, xs + 100, 300); g.fillStyle = `rgba(255,160,90,${.16 + i * .05})`; g.fillRect(-100, y, xs + 100, 3.5); }   /* rakamın altında tribün basamakları: düşük parlaklık, soluk sıcak üst kenar */
    gr = g.createLinearGradient(0, zy, 0, 1080); gr.addColorStop(0, 'rgb(170,98,46)'); gr.addColorStop(1, 'rgb(80,44,26)'); g.fillStyle = gr; g.fillRect(900, zy, 1200, 300);   /* kum */
    const yol = () => { g.beginPath(); g.moveTo(kx0, zy); g.lineTo(kx0, ky); g.quadraticCurveTo(mx, ky - kr * 2, kx1, ky); g.lineTo(kx1, zy); g.closePath(); };
    g.save(); g.lineWidth = 100; g.strokeStyle = 'rgb(60,56,64)'; g.lineJoin = 'miter'; yol(); g.stroke(); g.lineWidth = 3; g.strokeStyle = 'rgba(14,12,16,.85)'; for (let i = 0; i <= 14; i++) { const u = i / 14, px = kx0 + (kx1 - kx0) * u, py = ky - Math.sin(Math.PI * u) * kr; g.beginPath(); g.moveTo(px, py); g.lineTo(px + (u - .5) * 40, py - 50); g.stroke(); } g.restore();
    yol(); g.save(); g.clip(); g.fillStyle = 'rgb(184,29,19)'; g.fillRect(kx0, ky - kr, kx1 - kx0, zy - ky + kr);   /* içi tek parça ışık: merkezde sarı-beyaz, kenarlarda kızıl */
    gr = g.createRadialGradient(mx - 30, zy - 330, 40, mx - 30, zy - 300, 600); gr.addColorStop(0, 'rgb(255,252,232)'); gr.addColorStop(.36, 'rgb(255,236,150)'); gr.addColorStop(.62, 'rgb(255,164,50)'); gr.addColorStop(.84, 'rgb(240,90,26)'); gr.addColorStop(1, 'rgba(184,29,19,0)'); g.fillStyle = gr; g.fillRect(kx0, ky - kr, kx1 - kx0, zy - ky + kr);
    R_duman(g, kx0, kx1, ky - 90, ky + 20, 5, 12, '110,20,12', .5); g.restore();
    g.save(); g.strokeStyle = 'rgba(255,130,50,.9)'; g.lineWidth = 5; yol(); g.stroke(); g.restore();
    for (const k of [-1, 1]) { const xm = k < 0 ? kx0 : kx1, xu = xm + k * 150; g.beginPath(); g.moveTo(xm, ky - 6); g.lineTo(xu, ky - 64); g.lineTo(xu, zy + 70); g.lineTo(xm, zy); g.closePath(); gr = g.createLinearGradient(xm, 0, xu, 0); gr.addColorStop(0, 'rgb(110,50,20)'); gr.addColorStop(.22, 'rgb(46,26,16)'); gr.addColorStop(1, 'rgb(22,14,11)'); g.fillStyle = gr; g.fill();   /* kanatlar: kalaslı ağır ahşap, ışığı kesen koyu ton */
      g.strokeStyle = 'rgba(8,6,6,.8)'; g.lineWidth = 3; for (let i = 1; i < 5; i++) { const xx = xm + k * 30 * i; g.beginPath(); g.moveTo(xx, ky - 6 - 58 * i / 5); g.lineTo(xx, zy + 70 * i / 5); g.stroke(); }
      for (const t of [.13, .5, .87]) { const ya = lerp(ky - 6, zy, t), yb = lerp(ky - 64, zy + 70, t); g.strokeStyle = 'rgb(12,10,12)'; g.lineWidth = 18; g.beginPath(); g.moveTo(xm, ya); g.lineTo(xu, yb); g.stroke(); g.fillStyle = 'rgba(214,190,160,.75)'; for (let i = 0; i < 4; i++) { g.beginPath(); g.arc(lerp(xm, xu, .16 + i * .23), lerp(ya, yb, .16 + i * .23), 4, 0, TAU); g.fill(); } }
      g.strokeStyle = 'rgb(255,150,56)'; g.lineWidth = 4; g.beginPath(); g.moveTo(xm, ky - 6); g.lineTo(xm, zy); g.stroke(); }
    g.save(); g.filter = 'blur(60px)'; g.fillStyle = 'rgba(255,120,44,.3)'; g.beginPath(); g.ellipse(560, 900, 620, 150, 0, 0, TAU); g.fill(); g.restore();   /* kapı ışığı soldaki yığının arkasındaki duvara vurur (yığın siluet olarak okunsun) */
    g.save(); g.filter = 'blur(26px)'; g.beginPath(); g.moveTo(kx0 + 20, zy + 6); g.lineTo(kx1 - 20, zy + 6); g.lineTo(kx1 + 120, 1100); g.lineTo(kx0 - 520, 1100); g.closePath(); gr = g.createLinearGradient(0, zy, 0, 1080); gr.addColorStop(0, 'rgba(255,214,120,.95)'); gr.addColorStop(1, 'rgba(250,124,40,.55)'); g.fillStyle = gr; g.fill(); g.restore();
    gr = g.createRadialGradient(mx, 520, 300, mx, 520, 900); gr.addColorStop(0, 'rgba(255,90,30,.26)'); gr.addColorStop(1, 'rgba(255,90,30,0)'); g.fillStyle = gr; g.fillRect(-100, -100, 2200, 1300); });
  R.kat(3, 1, 0); N_boya(R, g => { F_asker3(g, 1772, zy + 2, 345, { pel: false, kontur: 5, adim: .6, kx: .05, ky: .06, kr: .12, arka: .3, alt: 1 }); F_asker3(g, 1596, zy + 12, 405, { pel: false, kontur: 5, adim: 1.25, kx: -.02, ky: -.05, kr: -.22, arka: .34, alt: 1 });
    g.save(); g.filter = 'blur(16px)'; g.fillStyle = 'rgba(12,9,9,.55)'; g.beginPath(); g.ellipse(1260, 1000, 250, 46, -.12, 0, TAU); g.fill(); g.restore();
    F_asker3(g, 1330, 990, 600, { kontur: 7, arka: .3 }); });
  R.kat(4, 1, 0); N_boya(R, g => { const r = R_r(47), L = [];   /* kalabalık (F1'den): halesiz, düz koyu, omuzlu, boy farklı; daha az ve daha iri; solda yükselir, mızrak ucunda boşluk */
    for (let i = 0; i < 96; i++) { const x = -90 + r() * 2100, t0 = tepe(x), k = Math.pow(r(), .75), y = t0 + 36 + k * (1080 - t0) + (r() - .5) * 44, s = 1.25 + k * .7 + (r() - .5) * .5, p = r(), sol = x < 900;
      L.push([y, x, s, k, { egim: (sol ? -.16 : .1) * r() + (r() - .5) * .2, om: (r() - .5) * .34, bas: p < .5 ? (r() < .5 ? -1 : 1) * (.4 + r() * .6) : 0, yon: p < .36 ? (sol ? -1 : (r() < .6 ? 1 : -1)) : 0, kol: 0, el: r() < .07 ? (r() < .5 ? -1 : 1) : 0 }]); }
    L.sort((a, b) => a[0] - b[0]); for (const [y, x, s, k, o] of L) { const c = 40 - k * 28; o.renk = `rgb(${Math.round(c)},${Math.round(c * .76)},${Math.round(c * .74)})`; F_kisi(g, x, y, s, o);
      if (o.el) { const w = 60 * s, hx = x + o.el * w * 1.25, hy = y - w * 1.0; g.save(); g.fillStyle = o.renk; g.strokeStyle = o.renk; g.lineCap = 'round'; g.lineJoin = 'round'; g.lineWidth = w * .3; g.beginPath(); g.moveTo(x + o.el * w * .85, y + w * .9); g.lineTo(x + o.el * w * 1.35, y + w * .1); g.lineTo(hx, hy + w * .25); g.stroke();   /* kol: dirsekten kırık; ucunda açık el */
        g.beginPath(); g.ellipse(hx, hy, w * .2, w * .25, 0, 0, TAU); g.fill(); g.lineWidth = w * .09; for (let q = -2; q <= 2; q++) { g.beginPath(); g.moveTo(hx + q * w * .08, hy - w * .1); g.lineTo(hx + q * w * .14, hy - w * (.52 - Math.abs(q) * .07)); g.stroke(); } g.restore(); } } });
  R.kat(6, 0, 0); N_boya(R, g => { let gr = g.createRadialGradient(300, 240, 60, 300, 240, 820); gr.addColorStop(0, 'rgba(8,6,8,.9)'); gr.addColorStop(.62, 'rgba(8,6,8,.58)'); gr.addColorStop(1, 'rgba(8,6,8,0)'); g.fillStyle = gr; g.fillRect(-100, -100, 2200, 880);
    gr = g.createLinearGradient(0, 980, 0, 1080); gr.addColorStop(0, 'rgba(6,5,5,0)'); gr.addColorStop(1, 'rgba(6,5,5,.45)'); g.fillStyle = gr; g.fillRect(-100, 980, 2200, 120);
    gr = g.createRadialGradient(1700, 1010, 40, 1700, 1010, 340); gr.addColorStop(0, 'rgba(6,5,5,.75)'); gr.addColorStop(1, 'rgba(6,5,5,0)'); g.fillStyle = gr; g.fillRect(1300, 740, 700, 360); });
}

Object.assign(KAPAK_N, {
  F1: { ciz: kapakF1, yazi: [['BİR GÜNDE', null, 250], ['30.000', F_AMBER, 400, '+']], sinir: 1000 },
  F1v2: { ciz: kapakF1v2, yazi: [['BİR GÜNDE', null, 250], ['30.000', 'rgb(255,216,88)', 370, '+']], sinir: 1000 },
  F1v3: { ciz: kapakF1v3, yazi: [['BİR GÜNDE', null, 250], ['30.000', 'rgb(255,216,88)', 385, '+']], sinir: 1000 },
  F1b: { ciz: kapakF1, yazi: [['ÇIKIŞ', null], ['YOKTU', F_AMBER]], sinir: 880 },
  F2: { ciz: kapakF2, son: F2_son, yazi: [['KAÇMAYI', null], ['REDDETTİ', F_ATES]], sinir: 850 },
  F3: { ciz: kapakF3, yazi: [['BİRİ', null, 280], ['KAÇACAKTI', F_ATES, 280]], sinir: 884 },
  F4: { ciz: kapakF4, yazi: [['KAÇAR', F_ATES], ['MIYDIN?', null]], sinir: 800 } });
function F_yazi(ctx, K) { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.textBaseline = 'alphabetic'; ctx.letterSpacing = '6px'; let y = K.y0 ?? 70; const x = 78, sinir = K.sinir || 880;
  for (const [s, renk, ozel, ek] of K.yazi) { let p = ozel || K.px || 330; ctx.font = `400 ${p}px "Bebas Neue"`; let w = ctx.measureText(s).width; if (w > sinir) { p = Math.floor(p * sinir / w); ctx.font = `400 ${p}px "Bebas Neue"`; w = ctx.measureText(s).width; }
    y += p * .7; for (const b of [30, 8]) { ctx.shadowColor = 'rgba(0,0,0,.8)'; ctx.shadowBlur = b; ctx.fillStyle = renk || FILDISI; ctx.font = `400 ${p}px "Bebas Neue"`; ctx.fillText(s, x, y); if (ek) { ctx.font = `400 ${Math.round(p * .5)}px "Bebas Neue"`; ctx.fillText(ek, x + w + 2, y - p * .7 + p * .5 * .74); } }   /* ek: küçük, üst hizalı */
    y += Math.max(p * .28, 80); }
  ctx.restore(); }
(async () => {
  while (!window.READY_R) await new Promise(r => setTimeout(r, 50));
  const eski = window.kapakN;
  window.kapakN = (ad, yazili = true) => { const K = KAPAK_N[ad]; if (!/^F/.test(ad)) return eski(ad, yazili);
    window.KAM_SABIT = { x: 960, y: 540, z: 1, r: 0 }; SHOTS.length = 0; plan('KAPAK_' + ad, 0, 'orta', K.ciz); window.DUR = 10;
    const c = window.renderAt(1), ctx = c.getContext('2d'); if (K.son) K.son(ctx); if (yazili) F_yazi(ctx, K); return c.toDataURL('image/png'); };
  window.READY_F = true;
})();
