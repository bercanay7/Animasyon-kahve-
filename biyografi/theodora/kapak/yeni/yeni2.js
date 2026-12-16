// Theodora: kapak 2. tur, P1–P10 (16 Aralık 2026). Neon ve Carbon'un N1–N3 okumasından (tartisma/tur1_*.md) sonra merkezin listesi.
// yeni.js'in üstüne biner (KAPAK_N'ye ekler); kapak.js ve film dosyalarına dokunulmaz. Hepsi motor katmanında çizilir (kâğıt dokusu ortak), yüz sonradan düz tuvale.
'use strict';
const P_SU = 'rgba(11,14,21,.86)';   // soğuk koyu arduvaz örtü
const P_duvar = (R, a = .8) => { if (!lvDuvar(R)) { R.kat(0, 1, 0); R.tonGrad(YOL.rect(-200, -200, 2400, 1500), .2, .3, 0, 1080); } R.kat(1, 1, 0); N_boya(R, g => { g.fillStyle = `rgba(12,12,16,${a})`; g.fillRect(-200, -200, 2400, 1500); }); };
const P_solKarart = (R, a = .55) => { R.kat(6, 0, 0); N_boya(R, g => { const gr = g.createRadialGradient(380, 140, 60, 380, 140, 1000); gr.addColorStop(0, `rgba(8,8,10,${a})`); gr.addColorStop(.6, `rgba(8,8,10,${a / 2})`); gr.addColorStop(1, 'rgba(8,8,10,0)'); g.fillStyle = gr; g.fillRect(-100, -100, 2200, 1300); }); };

// ── P1: kaçış gemisi (N1'in düzeltilmişi): büyük gövde, kürek sırası, kıç direğinde fener, soğuk zemin / sıcak yelken, ufukta sağda ölçülü kor; rıhtım ve iskele yok ──
const P1_LV = { p: 1, x: -60, y: 120, s: 1920 / 1344 };
function P_gemiYol(x, y, s) { const X = v => x + v * s, Y = v => y - v * s;
  return { X, Y,
    govde: YOL.sp([[X(-3.0), Y(1.45)], [X(-2.75), Y(.55)], [X(-2.0), Y(-.35)], [X(0), Y(-.55)], [X(1.7), Y(-.4)], [X(2.5), Y(.3)], [X(2.85), Y(1.6)], [X(2.6), Y(1.5)], [X(2.25), Y(.72)], [X(1.2), Y(.55)], [X(-1.2), Y(.57)], [X(-2.45), Y(.8)], [X(-2.8), Y(1.4)]], true, .7),
    direk: YOL.poly([[X(-.3) - s * .055, Y(.5)], [X(-.3) + s * .055, Y(.5)], [X(-.28) + s * .035, Y(3.3)], [X(-.28) - s * .035, Y(3.3)]]),
    seren: YOL.poly([[X(1.5), Y(2.25) + s * .05], [X(-2.1), Y(4.55) + s * .05], [X(-2.1), Y(4.55) - s * .05], [X(1.5), Y(2.25) - s * .05]]),
    yel: YOL.sp([[X(1.45), Y(2.2)], [X(.4), Y(2.95)], [X(-.6), Y(3.6)], [X(-2.05), Y(4.5)], [X(-1.95), Y(3.4)], [X(-1.5), Y(2.2)], [X(-.7), Y(1.35)], [X(.3), Y(1.15)], [X(1.1), Y(1.55)]], true, .8) }; }
function P_gemi(R, x, y, s, k0 = 2) { const q = P_gemiYol(x, y, s), { X, Y } = q, fx = X(2.98), fy = Y(1.32);
  R.kat(k0, 1, .5); N_boya(R, g => { for (let i = 0; i < 9; i++) { g.fillStyle = `rgba(250,190,96,${.5 - i * .05})`; g.beginPath(); g.ellipse(x - s * .4 + Math.sin(i * 2.1) * s * .35, y + s * (.78 + i * .2), s * (1.8 - i * .15), Math.max(1.6, s * .021), 0, 0, TAU); g.fill(); } });
  // kürek sırası: gövdeden suya inen paralel ince çizgiler (kadırga; gezinti sandalı okunmasın)
  for (let i = 0; i < 6; i++) { const u = -1.75 + i * .5; R.cizgi(YOL.poly([[X(u), Y(.25)], [X(u - .55), Y(-.72)]], false), Math.max(2, s * .035), .5, .9); }
  R.ton(q.govde, .2, 1, { kw: 3 }); R.ton(q.direk, .3, 1, { kenar: false }); R.ton(q.seren, .34, 1, { kenar: false });
  R.dolgu(q.govde, g => { const gr = g.createRadialGradient(fx, fy, s * .1, fx, fy, s * 3.6); gr.addColorStop(0, 'rgba(244,176,88,.75)'); gr.addColorStop(1, 'rgba(244,176,88,0)'); return gr; });
  R.cizgi(YOL.sp([[X(-2.8), Y(1.4)], [X(-2.45), Y(.8)], [X(-1.2), Y(.57)], [X(1.2), Y(.55)], [X(2.25), Y(.72)], [X(2.6), Y(1.5)]], false, .7), Math.max(2, s * .045), .84, .9);   // küpeşte: ışık alan kenar
  N_boya(R, g => { g.fillStyle = 'rgba(14,12,12,.9)'; for (let i = 0; i < 7; i++) { g.beginPath(); g.arc(X(-1.75 + i * .5), Y(.22), s * .05, 0, TAU); g.fill(); } });   // kürek delikleri
  R.kat(k0 + 1, 1, .6); R.ton(q.yel, .8, 1, { kw: 3 });
  R.dolgu(q.yel, g => { const gr = g.createRadialGradient(X(1.6), Y(1.2), s * .2, X(.2), Y(2.0), s * 3.6); gr.addColorStop(0, 'rgb(255,232,160)'); gr.addColorStop(.45, 'rgb(248,184,82)'); gr.addColorStop(1, 'rgb(170,100,42)'); return gr; });
  for (const v of [1.9, 2.6, 3.3]) R.cizgi(YOL.sp([[X(-1.7 - (v - 1.9) * .12), Y(v + .35)], [X(-.6), Y(v + .1)], [X(.95 - (v - 1.9) * .75), Y(v + .32 - (v - 1.9) * .1)]], false, .8), Math.max(1.5, s * .022), .36, .5);   // yatay bez dikişleri
  // kıç direğinde asılı gemi feneri: gövde + kapak + askı; çevresinde ışık
  N_boya(R, g => { let gr = g.createRadialGradient(fx, fy, 2, fx, fy, s * 1.3); gr.addColorStop(0, 'rgba(255,220,140,.6)'); gr.addColorStop(1, 'rgba(255,190,100,0)'); g.fillStyle = gr; g.fillRect(fx - s * 2, fy - s * 2, s * 4, s * 4);
    g.strokeStyle = 'rgb(60,44,30)'; g.lineWidth = s * .035; g.beginPath(); g.moveTo(X(2.78), Y(1.62)); g.lineTo(fx, Y(1.72)); g.lineTo(fx, fy - s * .2); g.stroke();
    g.fillStyle = 'rgb(255,240,190)'; g.fillRect(fx - s * .1, fy - s * .16, s * .2, s * .32); g.fillStyle = 'rgb(60,44,30)'; g.fillRect(fx - s * .14, fy - s * .22, s * .28, s * .07); g.fillRect(fx - s * .14, fy + s * .15, s * .28, s * .06); });
}
function P_deniz(R, st, kor) { const o = P1_LV, yu = lvXY(o, 0, 330)[1];
  if (!levha(R, st, 'liman', o)) { R.kat(0, 1, 0); R.tonGrad(YOL.rect(-200, -200, 2400, 1500), .2, .44, 0, 1080); }
  R.kat(1, 1, 0); N_boya(R, g => { g.fillStyle = P_SU; g.fillRect(-200, -200, 2400, 1500);
    if (kor) for (let xx = 700; xx < 2100; xx += 4) { const a = kor * clamp(1 - Math.abs(xx - 1560) / 760); const gr = g.createLinearGradient(0, yu - 170, 0, yu + 40); gr.addColorStop(0, 'rgba(214,84,36,0)'); gr.addColorStop(.82, `rgba(226,96,40,${a})`); gr.addColorStop(1, 'rgba(226,96,40,0)'); g.fillStyle = gr; g.fillRect(xx, yu - 170, 4, 210); } }); }   // sağ ufukta kızıl kor (ölçülü; alev dili yok)
function P_altKarart(R, y0 = 880, a = .8) { R.kat(7, 0, 0); N_boya(R, g => { const gr = g.createLinearGradient(0, y0, 0, 1080); gr.addColorStop(0, 'rgba(6,8,12,0)'); gr.addColorStop(1, `rgba(6,8,12,${a})`); g.fillStyle = gr; g.fillRect(-100, y0, 2200, 1100 - y0); }); }
function kapakP1(R, st) { P_deniz(R, st, .62); P_gemi(R, 1372, 742, 150); P_solKarart(R, .5); P_altKarart(R); }

// ── P2: koyu saray duvarı, tek parlak nesne = pencere; içinde yangın göğü önünde koyu gemi silueti ──
function kapakP2(R, st) { P_duvar(R, .84);
  const x0 = 1150, x1 = 1650, y0 = 96, y1 = 720, w = x1 - x0, dz = y1 - 150;
  const kl = YOL.P(q => { q.moveTo(x0, y1); q.lineTo(x0, y0 + w / 2); q.arc(x0 + w / 2, y0 + w / 2, w / 2, Math.PI, 0); q.lineTo(x1, y1); q.closePath(); });
  R.kat(2, 1, 0); N_boya(R, g => { const gr = g.createRadialGradient(x0 + w / 2, 430, 200, x0 + w / 2, 430, 760); gr.addColorStop(0, 'rgba(240,150,60,.3)'); gr.addColorStop(1, 'rgba(240,150,60,0)'); g.fillStyle = gr; g.fillRect(300, -300, 1900, 1500); });   // duvara sızan sıcaklık
  R.kat(3, 1, 0); R.klipYol(kl);
  R.dolgu(YOL.rect(x0 - 20, y0 - 20, w + 40, y1 - y0 + 40), g => { const gr = g.createLinearGradient(0, y0, 0, dz); gr.addColorStop(0, 'rgb(196,104,40)'); gr.addColorStop(.55, 'rgb(244,160,62)'); gr.addColorStop(1, 'rgb(255,222,136)'); return gr; });
  R.dolgu(YOL.rect(x0 - 20, dz, w + 40, y1 - dz + 20), g => { const gr = g.createLinearGradient(0, dz, 0, y1); gr.addColorStop(0, 'rgb(206,128,54)'); gr.addColorStop(1, 'rgb(120,66,30)'); return gr; });   // deniz: yangının yansıması
  { const q = P_gemiYol(x0 + w * .52, dz + 8, 70); for (const p of [q.govde, q.direk, q.seren, q.yel]) R.dolgu(p, 'rgb(22,15,12)'); }
  R.klipBitir(); R.cizgi(kl, 20, .16, 1); R.cizgi(kl, 5, .46, .8); R.ton(YOL.rect(x0 - 34, y1, w + 68, 28), .3, 1, { kw: 3 });   // söve ve eşik
  P_solKarart(R); P_altKarart(R, 800, .75);
}

// ── P3 / P8 / P10: yüz, yakın kırpım. Yüz sonradan düz tuvale (inci parlaklığı kısık, yazı yanında kehribar kenar ışığı, öte yanda gölge, altta koyuya erime) ──
function kapakP3(R, st) { P_duvar(R, .9); R.kat(2, 1, 0); N_boya(R, g => { const gr = g.createRadialGradient(900, 620, 60, 900, 620, 800); gr.addColorStop(0, 'rgba(226,120,44,.16)'); gr.addColorStop(1, 'rgba(226,120,44,0)'); g.fillStyle = gr; g.fillRect(-100, -200, 2200, 1500); }); }
let P3_TUVAL = null;
function P3_yuz() { if (P3_TUVAL) return P3_TUVAL; const im = KOLAJ.GOR.n_yuz, c = makeCanvas(im.width, im.height), g = c.getContext('2d'); g.drawImage(im, 0, 0);
  const d = g.getImageData(0, 0, c.width, c.height), a = d.data, K = 172;
  for (let i = 0; i < a.length; i += 4) { const L = .3 * a[i] + .59 * a[i + 1] + .11 * a[i + 2]; if (L > K) { const k = (K + (L - K) * .42) / L; a[i] *= k; a[i + 1] *= k; a[i + 2] *= k; }   // inciler: parlak uç ~%20 kısılır (gözler öne çıksın)
    a[i] = Math.min(255, a[i] * 1.06 + 4); a[i + 2] *= .93; }   // hafif sıcaklık
  g.putImageData(d, 0, 0); g.globalCompositeOperation = 'source-atop';
  let gr = g.createLinearGradient(0, 0, c.width, 0); gr.addColorStop(0, 'rgba(255,160,60,.6)'); gr.addColorStop(.3, 'rgba(255,160,60,.16)'); gr.addColorStop(.5, 'rgba(255,160,60,0)'); g.fillStyle = gr; g.fillRect(0, 0, c.width, c.height);   // yazıya bakan yanda kehribar kenar ışığı
  gr = g.createLinearGradient(c.width * .52, 0, c.width, 0); gr.addColorStop(0, 'rgba(8,7,10,0)'); gr.addColorStop(1, 'rgba(8,7,10,.84)'); g.fillStyle = gr; g.fillRect(0, 0, c.width, c.height);   // öte yanda gölge
  gr = g.createLinearGradient(0, c.height * .6, 0, c.height * .73); gr.addColorStop(0, 'rgba(10,9,12,0)'); gr.addColorStop(1, 'rgba(10,9,12,1)'); g.globalCompositeOperation = 'destination-out'; g.fillStyle = gr; g.fillRect(0, c.height * .6, c.width, c.height);
  gr = g.createLinearGradient(c.width * .04, 0, c.width * .3, 0); gr.addColorStop(0, 'rgba(0,0,0,1)'); gr.addColorStop(.4, 'rgba(0,0,0,.55)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(0, 0, c.width * .3, c.height);   // tur 2: sol kenar da erir (sert kemer hattı 'niş içinde yüz' okunuyordu)
  gr = g.createLinearGradient(c.width * .66, 0, c.width * .95, 0); gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(1, 'rgba(0,0,0,1)'); g.fillStyle = gr; g.fillRect(c.width * .66, 0, c.width * .34, c.height);   // çene-boyun hizasında koyuya erir
  return P3_TUVAL = c; }
function P3_son(ctx) { const c = P3_yuz(), k = 2.3, x = 890, y = -450;   // tur 2: daha yakın (taç kemeri kadraj dışında) ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.imageSmoothingQuality = 'high';
  ctx.drawImage(c, x, y, c.width * k, c.height * k); ctx.restore(); }
// P8: yüz + gemi aynı karede: koyu deniz, solda yazının altında küçük ama net fenerli gemi; yüz sağda, gemiye bakmıyor
function kapakP8(R, st) { P_deniz(R, st, 0); P_gemi(R, 500, 900, 96); P_solKarart(R, .35); }

// ── P4: bölünmüş kare. Sol: gece ve yanan şehir (kubbesiz). Sağ: tepeden açık Hipodrom kumu, üç uzun insan gölgesi (beden ve kan yok) ──
function P_kum(g, x, y, w, h) { const im = KOLAJ.GOR.lv_kum; if (im) { const f = im.width / 1344; g.drawImage(im, 200 * f, 340 * f, 940 * f, 416 * f, x, y, w, h); } else { g.fillStyle = 'rgb(214,196,160)'; g.fillRect(x, y, w, h); } }
function kapakP4(R, st) { const t = 2.6, bx = 930;
  R.kat(0, 1, 0); R.tonGrad(YOL.rect(-200, -200, 2400, 1500), .12, .2, 0, 1080);
  R.kat(1, 1, 0); N_boya(R, g => { g.fillStyle = 'rgba(11,13,19,.6)'; g.fillRect(-200, -200, 2400, 1500); const gr = g.createLinearGradient(0, 560, 0, 900); gr.addColorStop(0, 'rgba(236,130,46,0)'); gr.addColorStop(1, 'rgba(236,130,46,.5)'); g.fillStyle = gr; g.fillRect(-200, 560, bx + 200, 340); });
  R.kat(2, 1, 0); R.klipYol(YOL.rect(-200, -200, bx + 200, 1500));
  for (const [a, b, hh, tt] of [[-40, 330, 250, 2], [280, 660, 330, 3], [600, 960, 230, 5]]) C_alev(R, a, b, 900, hh, t, tt);
  { const r = rng(5); R.dolgu(YOL.P(q => { q.moveTo(-60, 1100); let x = -60; while (x < bx + 40) { const bw = 110 + r() * 120, bh = 120 + r() * 110; q.lineTo(x, 1010 - bh); if (r() < .55) q.lineTo(x + bw * .5, 1010 - bh - bw * .16); q.lineTo(x + bw, 1010 - bh); x += bw; } q.lineTo(bx + 40, 1100); q.closePath(); }), 'rgb(16,12,11)'); }   // düz ve kırma çatılar; kubbe, kule yok
  R.klipBitir();
  R.kat(3, 1, 0); R.klipYol(YOL.rect(bx, -200, 1200, 1500));
  N_boya(R, g => { P_kum(g, bx, 0, 1000, 1080); g.fillStyle = 'rgba(240,206,150,.22)'; g.fillRect(bx, 0, 1000, 1080);
    // üç uzun gölge: sağ üstten girer, sola-aşağı uzar (ayaklar kadraj dışında); ayrı boy ve aralık, sıra değil
    g.filter = 'blur(4px)'; g.fillStyle = 'rgb(92,74,56)';
    for (const [sx, sy, L, w] of [[1990, 230, 900, 84], [1990, 560, 700, 74], [1800, -60, 760, 78]]) { g.save(); g.translate(sx, sy); g.rotate(Math.PI - .4);   // tur 2: kaşık gibi okunuyordu → ayrık bacak, omuz, boyun, baş
      g.beginPath(); g.moveTo(0, -w * .62); g.lineTo(L * .46, -w * .5); g.lineTo(L * .46, -w * .08); g.lineTo(0, -w * .12); g.closePath(); g.fill();   // bacak
      g.beginPath(); g.moveTo(0, w * .62); g.lineTo(L * .46, w * .5); g.lineTo(L * .46, w * .08); g.lineTo(0, w * .12); g.closePath(); g.fill();
      g.beginPath(); g.moveTo(L * .44, -w * .52); g.lineTo(L * .7, -w * .82); g.lineTo(L * .76, -w * .78); g.lineTo(L * .78, -w * .2); g.lineTo(L * .82, -w * .18); g.lineTo(L * .82, w * .18); g.lineTo(L * .78, w * .2); g.lineTo(L * .76, w * .78); g.lineTo(L * .7, w * .82); g.lineTo(L * .44, w * .52); g.closePath(); g.fill();   // gövde ve omuz, boyun
      g.beginPath(); g.ellipse(L * .88, 0, L * .075, w * .42, 0, 0, TAU); g.fill(); g.restore(); }
    g.filter = 'none'; const gr = g.createLinearGradient(0, 780, 0, 1080); gr.addColorStop(0, 'rgba(60,40,24,0)'); gr.addColorStop(1, 'rgba(60,40,24,.4)'); g.fillStyle = gr; g.fillRect(bx, 780, 1000, 300); });
  R.klipBitir();
  R.kat(5, 0, 0); N_boya(R, g => { g.fillStyle = 'rgb(255,236,190)'; g.fillRect(bx - 4, -20, 8, 1120); const gr = g.createLinearGradient(bx - 40, 0, bx + 40, 0); gr.addColorStop(0, 'rgba(255,220,150,0)'); gr.addColorStop(.5, 'rgba(255,220,150,.35)'); gr.addColorStop(1, 'rgba(255,220,150,0)'); g.fillStyle = gr; g.fillRect(bx - 40, -20, 80, 1120); });
  P_solKarart(R, .5);
}

// ── diadem (P5): okre çember, ön bant, inci sırası, alın taşı. don: eğim; alt: alttan ateş ışığı ──
function P_diadem(g, cx, cy, rx, don, tas, alt) { const ry = rx * .3, h = rx * .7; g.save(); g.translate(cx, cy); g.rotate(don);
  const bant = alt ? ['rgb(150,84,36)', 'rgb(244,150,60)'] : ['rgb(236,196,112)', 'rgb(176,132,66)'];
  g.strokeStyle = alt ? 'rgb(110,66,34)' : 'rgb(140,104,54)'; g.lineWidth = rx * .1; g.beginPath(); g.ellipse(0, -h / 2, rx, ry, 0, Math.PI, TAU); g.stroke();
  const gr = g.createLinearGradient(0, -h / 2, 0, h / 2 + ry); gr.addColorStop(0, bant[0]); gr.addColorStop(1, bant[1]); g.fillStyle = gr;
  g.beginPath(); g.ellipse(0, -h / 2, rx * 1.05, ry + 3, 0, 0, Math.PI); g.lineTo(-rx * 1.05, h / 2); g.ellipse(0, h / 2, rx * 1.05, ry + 3, 0, Math.PI, 0, true); g.closePath(); g.fill();
  g.shadowColor = 'transparent'; g.fillStyle = alt ? 'rgb(255,214,150)' : 'rgb(246,236,210)'; for (let i = -3; i <= 3; i++) { const a = Math.PI / 2 + i * .36; g.beginPath(); g.arc(Math.cos(a) * rx * .98, h / 2 - ry * .9 + Math.sin(a) * ry - h * .45, rx * .1, 0, TAU); g.fill(); }
  for (let i = -4; i <= 4; i++) { const a = Math.PI / 2 + i * .3; g.beginPath(); g.arc(Math.cos(a) * rx * 1.02, -h / 2 + Math.sin(a) * ry - rx * .04, rx * .075, 0, TAU); g.fill(); }   // üst kenarda inci sırası
  g.fillStyle = bant[0]; g.beginPath(); g.moveTo(-rx * .2, -h / 2 + ry); g.lineTo(-rx * .2, -h / 2 + ry - rx * .2); g.arc(0, -h / 2 + ry - rx * .2, rx * .2, Math.PI, 0); g.lineTo(rx * .2, -h / 2 + ry); g.closePath(); g.fill();   // alında yükselen kemerli plaka
  if (tas) { g.fillStyle = tas; g.beginPath(); g.ellipse(0, ry * .2, rx * .17, rx * .2, 0, 0, TAU); g.fill(); }
  g.restore(); }
function kapakP5(R, st) { P_duvar(R, .88);
  R.kat(2, 1, 0); N_boya(R, g => { let gr = g.createRadialGradient(1450, 860, 40, 1450, 860, 620); gr.addColorStop(0, 'rgba(240,130,44,.42)'); gr.addColorStop(1, 'rgba(240,130,44,0)'); g.fillStyle = gr; g.fillRect(600, 200, 1500, 900);   // alttan ateş ışığı
    g.fillStyle = 'rgb(20,16,16)'; g.fillRect(-200, 690, 2400, 500); gr = g.createLinearGradient(900, 0, 1250, 0); gr.addColorStop(0, 'rgba(200,140,80,0)'); gr.addColorStop(1, 'rgba(200,140,80,.5)'); g.fillStyle = gr; g.fillRect(900, 690, 1100, 5); });   // koyu yüzey, kenarı ışık alıyor
  R.kat(4, 1, 0); N_boya(R, g => { g.shadowColor = 'rgba(0,0,0,.6)'; g.shadowBlur = 30; g.shadowOffsetY = 10;
    P_diadem(g, 1650, 470, 215, .42, 'rgb(96,56,40)', true);     // eğik, yaslı; alttan ateş ışığı, taşı sönük
    g.shadowColor = 'rgba(0,0,0,.6)'; P_diadem(g, 1300, 470, 250, 0, 'rgb(150,78,182)', false); });   // dik, mor taşlı
  P_solKarart(R);
}

// ── P6: altın gerdanlık (boyun zinciri), cepheden: damla biçimli halka, yassı dikdörtgen plakalar, altta büyük madalyon; püskül, boncuk, kuyruk yok ──
function kapakP6(R, st) { P_duvar(R, .9);
  R.kat(2, 1, 0); N_boya(R, g => { const gr = g.createRadialGradient(1400, 430, 60, 1400, 430, 640); gr.addColorStop(0, 'rgba(240,180,96,.3)'); gr.addColorStop(1, 'rgba(240,180,96,0)'); g.fillStyle = gr; g.fillRect(500, -300, 1700, 1500); });
  R.kat(4, 1, 0); N_boya(R, g => { const cx = 1400, y0 = 110;
    const P = (s, v) => [cx + s * (46 + 250 * Math.sin(v * Math.PI * .5) ** .75 * (1 - .32 * v * v)), y0 + 520 * v ** 1.25];   // v: 0 üst (kopça) → 1 alt (madalyon)
    g.shadowColor = 'rgba(0,0,0,.6)'; g.shadowBlur = 26; g.shadowOffsetY = 10;
    const N = 15; for (const s of [-1, 1]) for (let i = 0; i < N; i++) { const a = P(s, i / N), b = P(s, (i + .78) / N), ang = Math.atan2(b[1] - a[1], b[0] - a[0]), L = Math.hypot(b[0] - a[0], b[1] - a[1]);
      g.save(); g.translate(a[0], a[1]); g.rotate(ang); const gr = g.createLinearGradient(0, -20, 0, 20); gr.addColorStop(0, 'rgb(255,226,140)'); gr.addColorStop(1, 'rgb(206,146,60)'); g.fillStyle = gr; g.fillRect(0, -19, L, 38); g.restore(); }
    g.fillStyle = 'rgb(214,160,72)'; g.fillRect(cx - 50, y0 - 16, 100, 26);   // kopça
    const my = P(1, 1)[1] + 74; const gr = g.createRadialGradient(cx - 26, my - 28, 8, cx, my, 100); gr.addColorStop(0, 'rgb(255,240,180)'); gr.addColorStop(.6, 'rgb(244,186,84)'); gr.addColorStop(1, 'rgb(190,128,50)'); g.fillStyle = gr; g.beginPath(); g.arc(cx, my, 96, 0, TAU); g.fill();
    g.shadowColor = 'transparent'; g.strokeStyle = 'rgba(150,96,36,.9)'; g.lineWidth = 7; g.beginPath(); g.arc(cx, my, 66, 0, TAU); g.stroke(); });
  P_solKarart(R);
}

// ── P7 (serbest): kesit. Üstte bugünün meydanı (Dikilitaş silueti, yapı yok), altta toprak ve iki metre derinde parlak kum şeridi. Senaryo L03 ──
function kapakP7(R, st) { const zy = 520, ky = 690, kh = 120;
  R.kat(0, 1, 0); R.tonGrad(YOL.rect(-200, -200, 2400, 1500), .16, .24, 0, 1080);
  R.kat(1, 1, 0); N_boya(R, g => { g.fillStyle = 'rgba(11,13,19,.62)'; g.fillRect(-200, -200, 2400, 1500);
    const gr = g.createLinearGradient(0, zy - 260, 0, zy); gr.addColorStop(0, 'rgba(96,110,140,0)'); gr.addColorStop(1, 'rgba(96,110,140,.34)'); g.fillStyle = gr; g.fillRect(860, zy - 260, 1300, 260); });   // bugünün göğü: soğuk alacakaranlık (yalnız sağda)
  R.kat(2, 1, 0); N_boya(R, g => { g.fillStyle = 'rgb(20,17,16)'; g.fillRect(-200, zy, 2400, 800);   // toprak
    g.fillStyle = 'rgb(54,50,50)'; g.fillRect(940, zy, 1100, 12);   // bugünün zemini
    const r = rng(3); for (let i = 0; i < 40; i++) { const x = 960 + r() * 960, y = zy + 30 + r() * 120; g.fillStyle = 'rgba(70,58,48,.5)'; g.fillRect(x, y, 14 + r() * 30, 5); }   // dolgu toprağı
    let gr = g.createLinearGradient(0, ky, 0, ky + kh); gr.addColorStop(0, 'rgb(255,226,160)'); gr.addColorStop(1, 'rgb(226,170,92)'); g.fillStyle = gr; g.fillRect(940, ky, 1100, kh);   // kum şeridi: tek parlak nesne
    gr = g.createLinearGradient(0, ky - 70, 0, ky); gr.addColorStop(0, 'rgba(240,180,96,0)'); gr.addColorStop(1, 'rgba(240,180,96,.22)'); g.fillStyle = gr; g.fillRect(1000, ky - 70, 1000, 70);
    gr = g.createLinearGradient(860, 0, 1080, 0); gr.addColorStop(0, 'rgba(20,17,16,1)'); gr.addColorStop(1, 'rgba(20,17,16,0)'); g.fillStyle = gr; g.fillRect(850, zy - 4, 240, 700);   // sol uçta söner
    g.strokeStyle = 'rgba(243,234,215,.85)'; g.lineWidth = 4; g.beginPath(); g.moveTo(1130, zy + 22); g.lineTo(1130, ky - 10); g.moveTo(1112, zy + 22); g.lineTo(1148, zy + 22); g.moveTo(1112, ky - 10); g.lineTo(1148, ky - 10); g.stroke(); });
  R.kat(3, 1, 0); const ox = 1540; N_boya(R, g => {   // Dikilitaş (tur 2: ince ve koyuydu, minare gibi sivri okunmasın diye kalın, kare kesitli, iki yüzü ayrı tonda): kaide + dört ayak + gövde + kısa piramit uç
    g.fillStyle = 'rgb(74,78,92)'; g.fillRect(ox - 120, zy - 120, 240, 120); g.fillStyle = 'rgb(96,100,116)'; g.fillRect(ox - 92, zy - 190, 184, 70); g.fillStyle = 'rgb(40,40,46)'; for (const dx of [-70, 50]) g.fillRect(ox + dx, zy - 208, 20, 18);
    g.fillStyle = 'rgb(112,116,134)'; g.beginPath(); g.moveTo(ox - 66, zy - 208); g.lineTo(ox - 46, zy - 440); g.lineTo(ox, zy - 478); g.lineTo(ox + 46, zy - 440); g.lineTo(ox + 66, zy - 208); g.closePath(); g.fill();
    g.fillStyle = 'rgb(58,60,72)'; g.beginPath(); g.moveTo(ox + 8, zy - 208); g.lineTo(ox + 6, zy - 440); g.lineTo(ox, zy - 478); g.lineTo(ox + 46, zy - 440); g.lineTo(ox + 66, zy - 208); g.closePath(); g.fill(); g.fillRect(ox + 30, zy - 120, 90, 120); });
  P_solKarart(R, .5); P_altKarart(R, 800, .7);
}
function P7_son(ctx) { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.font = '400 74px "Bebas Neue"'; ctx.fillStyle = 'rgba(243,234,215,.92)'; ctx.fillText('2 M', 1164, 634); ctx.restore(); }

// ── P9: yukarıdan boş Hipodrom kumu, geç ışık; yerde kalmış küçük nesneler (terlik, pelerin, kurdele); beden ve kan yok. Tek renk: kehribar ışık şeridi ──
function kapakP9(R, st) { R.kat(0, 1, 0); N_boya(R, g => { P_kum(g, -40, -20, 2000, 1120);
    g.fillStyle = 'rgba(40,28,22,.72)'; g.fillRect(-100, -100, 2200, 1300);   // akşam: kum gölgede
    g.save(); g.translate(1420, 560); g.rotate(-.5); const gr = g.createLinearGradient(0, -210, 0, 210); gr.addColorStop(0, 'rgba(255,176,70,0)'); gr.addColorStop(.3, 'rgba(255,186,84,.62)'); gr.addColorStop(.7, 'rgba(255,186,84,.62)'); gr.addColorStop(1, 'rgba(255,176,70,0)'); g.fillStyle = gr; g.fillRect(-1400, -210, 2800, 420); g.restore(); });   // kapıdan giren geç ışık şeridi
  R.kat(3, 1, 0); N_boya(R, g => { const r = rng(11); g.shadowColor = 'rgba(20,12,8,.55)'; g.shadowBlur = 6; g.shadowOffsetX = 14; g.shadowOffsetY = 9;
    const terlik = (x, y, a, s) => { g.save(); g.translate(x, y); g.rotate(a); g.fillStyle = 'rgb(150,112,70)'; g.beginPath(); g.ellipse(-14 * s, 0, 30 * s, 15 * s, 0, 0, TAU); g.ellipse(26 * s, 0, 22 * s, 18 * s, 0, 0, TAU); g.fill(); g.shadowColor = 'transparent'; g.strokeStyle = 'rgb(50,34,26)'; g.lineWidth = 6 * s; g.beginPath(); g.moveTo(30 * s, -17 * s); g.lineTo(30 * s, 17 * s); g.moveTo(8 * s, -15 * s); g.lineTo(8 * s, 15 * s); g.moveTo(-34 * s, -12 * s); g.quadraticCurveTo(-48 * s, 0, -34 * s, 12 * s); g.stroke(); /* çapraz bantlı sandalet (parmak arası terlik okunmasın) */ g.restore(); };
    const kurdele = (x, y, a, L, c) => { g.save(); g.translate(x, y); g.rotate(a); g.strokeStyle = c; g.lineWidth = 15; g.lineCap = 'butt'; g.beginPath(); g.moveTo(0, 0); g.bezierCurveTo(L * .3, -26, L * .6, 30, L, -6); g.stroke(); g.restore(); };
    const pelerin = (x, y, a, s) => { g.save(); g.translate(x, y); g.rotate(a); g.fillStyle = 'rgb(58,44,40)'; g.beginPath(); g.moveTo(-90 * s, -20 * s); g.lineTo(-20 * s, -58 * s); g.lineTo(70 * s, -36 * s); g.lineTo(96 * s, 14 * s); g.lineTo(30 * s, 50 * s); g.lineTo(-60 * s, 40 * s); g.closePath(); g.fill(); g.shadowColor = 'transparent'; g.strokeStyle = 'rgba(160,130,90,.8)'; g.lineWidth = 5; g.beginPath(); g.moveTo(-20 * s, -58 * s); g.lineTo(70 * s, -36 * s); g.lineTo(96 * s, 14 * s); g.stroke(); g.strokeStyle = 'rgba(20,14,12,.5)'; g.beginPath(); g.moveTo(-50 * s, -10 * s); g.lineTo(40 * s, 10 * s); g.stroke(); g.restore(); };
    terlik(1260, 500, .5, 2.5); terlik(1620, 300, -1.0, 2.1); terlik(1090, 760, 2.3, 1.7);   // tur 2: az ve büyük (168'de çekirdek gibi okunuyordu)
    g.shadowColor = 'rgba(20,12,8,.55)'; pelerin(1560, 640, .2, 1.5);
    g.shadowColor = 'rgba(20,12,8,.4)'; g.lineWidth = 16; kurdele(1340, 250, .3, 190, 'rgb(74,112,150)'); kurdele(1760, 470, -.8, 170, 'rgb(84,128,84)'); });   // bir mavi, bir yeşil kurdele (kısık)
  P_solKarart(R, .7); P_altKarart(R, 820, .6);
}

// ── yazı (2. tur): satır genişliği sınıra sığacak kadar küçülür; satır aralığı o satırın boyuna göre ──
function P_yazi(ctx, satirlar, px = 330, sinir = 880, golge = .6) { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.textBaseline = 'alphabetic'; ctx.letterSpacing = '6px'; let y = 70; const x = 78;
  for (const [s, renk, ozel] of satirlar) { let p = ozel || px; ctx.font = `400 ${p}px "Bebas Neue"`; const w = ctx.measureText(s).width; if (w > sinir) { p = Math.floor(p * sinir / w); ctx.font = `400 ${p}px "Bebas Neue"`; }
    y += p * .7; ctx.shadowColor = `rgba(0,0,0,${golge})`; ctx.shadowBlur = 26; ctx.fillStyle = renk || FILDISI; ctx.fillText(s, x, y); y += Math.max(p * .28, 80); }
  ctx.restore(); }
Object.assign(KAPAK_N, {
  P1: { ciz: kapakP1, yazi: [['GEMİYE', N_KEHRIBAR], ['BİNMEDİ', null]], sinir: 830 },
  P1b: { ciz: kapakP1, yazi: [['GEMİ', N_KEHRIBAR], ['HAZIRDI', null]], sinir: 830 },
  P1c: { ciz: kapakP1, yazi: [['KAÇAR', N_KEHRIBAR], ['MIYDIN?', null]], sinir: 830 },
  P2: { ciz: kapakP2, yazi: [['KAÇAR', N_KEHRIBAR], ['MIYDIN?', null]], sinir: 960 },
  P3a: { ciz: kapakP3, son: P3_son, yazi: [['KAÇMAYI', null], ['REDDETTİ', N_KEHRIBAR]], sinir: 850 },
  P3b: { ciz: kapakP3, son: P3_son, yazi: [['İMPARATORU', null], ['DURDURDU', N_KEHRIBAR]], sinir: 850 },
  P3c: { ciz: kapakP3, son: P3_son, yazi: [['KAÇMADI', null]], sinir: 850, px: 380 },
  P4: { ciz: kapakP4, yazi: [['GÜN', null], ['BİTMEDEN', N_KEHRIBAR]], sinir: 800 },
  P5: { ciz: kapakP5, yazi: [['İKİ', N_ALTIN], ['İMPARATOR', null]], sinir: 900 },
  P6: { ciz: kapakP6, yazi: [['TAÇ', N_ALTIN], ['YOKTU', null]], sinir: 900, px: 390 },
  P7: { ciz: kapakP7, son: P7_son, yazi: [['İKİ METRE', null], ['ALTINDA', 'rgb(246,196,112)']], sinir: 800 },
  P8: { ciz: kapakP8, son: P3_son, yazi: [['BİNMEDİ', N_KEHRIBAR]], sinir: 850, px: 380 },
  P9: { ciz: kapakP9, yazi: [['BİR GÜNDE', null], ['30.000', N_KEHRIBAR]], sinir: 860 },
  P10: { ciz: kapakP3, son: P3_son, yazi: [['KAÇ', N_KEHRIBAR], ['DEDİLER', null]], sinir: 850 } });
(async () => {
  while (!window.READY_N) await new Promise(r => setTimeout(r, 50));
  await KOLAJ.gorselYukle('lv_kum', '../levha/x2/kum.jpg');
  const eski = window.kapakN;
  window.kapakN = (ad, yazili = true) => { const K = KAPAK_N[ad]; if (!/^P/.test(ad)) return eski(ad, yazili);
    window.KAM_SABIT = { x: 960, y: 540, z: 1, r: 0 }; SHOTS.length = 0; plan('KAPAK_' + ad, 0, 'orta', K.ciz); window.DUR = 10;
    const c = window.renderAt(1), ctx = c.getContext('2d'); if (K.son) K.son(ctx); if (yazili) P_yazi(ctx, K.yazi, K.px || 330, K.sinir || 880); return c.toDataURL('image/png'); };
  window.READY_P = true;
})();
