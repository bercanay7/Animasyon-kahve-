// Theodora: kapak 3. tur, R1–R4 (16 Aralık 2026). Neon'un 2. tur okuması (tehdit yok, çatışma yok, renk cesareti yok) üzerine merkezin listesi:
// az ama cesur dört aday; yangın kırmızısı-turuncusu gerçek renk. yeni2.js'in üstüne biner; kapak.js ve film dosyalarına dokunulmaz.
'use strict';
const R_KIZIL = 'rgb(255,112,38)', R_AMBER = 'rgb(255,176,56)';
const R_r = (s => () => (s = (s * 16807) % 2147483647) / 2147483647);   // tohumlu
function R_duman(g, x0, x1, y0, y1, n, tohum, renk = '14,10,10', a0 = .5) { const r = R_r(tohum); g.save(); g.filter = 'blur(26px)';
  for (let i = 0; i < n; i++) { const cx = x0 + r() * (x1 - x0), cy = y0 + r() * (y1 - y0), w = 180 + r() * 360, h = 60 + r() * 110; g.fillStyle = `rgba(${renk},${a0 * (.5 + r() * .5)})`; g.beginPath(); g.ellipse(cx, cy, w, h, (r() - .5) * .5, 0, TAU); g.fill(); } g.restore(); }

// ── R1: yüz (P3a'dan), %15 büyük, gözler üst üçte birde; koyu duman ve alttan yangın kızıllığı; yazı yanında kırmızı-turuncu kenar ışığı; düşey erime bandı yok (kenar taş taş dağılır) ──
function kapakR1(R, st) { R.kat(0, 1, 0); R.tonGrad(YOL.rect(-200, -200, 2400, 1500), .1, .16, 0, 1080);
  R.kat(1, 1, 0); N_boya(R, g => { g.fillStyle = 'rgba(12,9,10,.7)'; g.fillRect(-200, -200, 2400, 1500);
    let gr = g.createLinearGradient(0, 560, 0, 1100); gr.addColorStop(0, 'rgba(214,44,18,0)'); gr.addColorStop(.55, 'rgba(222,58,20,.55)'); gr.addColorStop(1, 'rgba(255,128,36,.95)'); g.fillStyle = gr; g.fillRect(-200, 560, 2400, 560);   // alttan yükselen yangın kızıllığı
    gr = g.createRadialGradient(820, 1120, 40, 820, 1120, 760); gr.addColorStop(0, 'rgba(255,150,50,.6)'); gr.addColorStop(1, 'rgba(255,90,30,0)'); g.fillStyle = gr; g.fillRect(-200, 300, 2400, 900);
    R_duman(g, -100, 2000, 380, 800, 16, 7, '10,8,9', .62); R_duman(g, -100, 2000, -40, 380, 12, 3, '26,18,18', .5); });
  R.kat(6, 0, 0); N_boya(R, g => { const gr = g.createLinearGradient(0, 0, 0, 330); gr.addColorStop(0, 'rgba(6,5,6,.7)'); gr.addColorStop(1, 'rgba(6,5,6,0)'); g.fillStyle = gr; g.fillRect(-100, -100, 2200, 430); }); }
let R1_TUVAL = null;
function R1_yuz() { if (R1_TUVAL) return R1_TUVAL; const im = KOLAJ.GOR.n_yuz, c = makeCanvas(im.width, im.height), g = c.getContext('2d'); g.drawImage(im, 0, 0);
  const d = g.getImageData(0, 0, c.width, c.height), a = d.data, K = 172, W = c.width, H = c.height, r = R_r(5);
  const gur = new Float32Array(Math.ceil(W / 9) * Math.ceil(H / 9)).map(() => r());   // 9 px'lik taş ızgarası: kenarda taşlar tek tek kaybolur
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const i = (y * W + x) * 4, L = .3 * a[i] + .59 * a[i + 1] + .11 * a[i + 2]; let k = 1; if (L > K) k = (K + (L - K) * .42) / L;
    const u = x / W, v = y / H, isik = clamp(1 - (u - .11) / .3), alt = clamp((v - .5) / .25);   // yazıya bakan (sol) yanda kırmızı-turuncu kenar ışığı
    a[i] = Math.min(255, a[i] * k * (1.04 + isik * .5 + alt * .12) + isik * 70); a[i + 1] = Math.min(255, a[i + 1] * k * (1 + isik * .06 - alt * .1) + isik * 12); a[i + 2] = a[i + 2] * k * (.92 - isik * .45 - alt * .25);
    const golge = clamp((u - .5) / .26); a[i] *= 1 - golge * .86; a[i + 1] *= 1 - golge * .9; a[i + 2] *= 1 - golge * .88;   // öte yanda gölge
    const n = gur[Math.floor(y / 9) * Math.ceil(W / 9) + Math.floor(x / 9)], e = (u - .17 - clamp(v - .57) * 1.25 - .05 * Math.sin(y / 97 + 1) - .035 * Math.sin(y / 41) - .02 * Math.sin(y / 17)) / .12; let al = clamp((e * 1.25 - n) * 5);   // sol kenar: düz bant değil, parlak taşlar önce belirir
    al *= clamp((.77 - u) / .2) * clamp((.8 - y / H) / .1); a[i + 3] *= al; }
  g.putImageData(d, 0, 0); return R1_TUVAL = c; }
function R1_son(ctx) { const c = R1_yuz(), k = 2.65, x = 800, y = -662; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.imageSmoothingQuality = 'high'; ctx.drawImage(c, x, y, c.width * k, c.height * k);
  R_duman(ctx, 850, 1040, -40, 1080, 12, 21, '12,8,8', .55); R_duman(ctx, 900, 1240, 800, 1100, 7, 9, '14,9,8', .6); R_duman(ctx, 860, 1500, 960, 1110, 6, 4, '214,66,20', .34);   // yüzün sol alt kenarını duman keser (düz hat kalmasın)
  const gr = ctx.createRadialGradient(1700, 1120, 60, 1700, 1120, 560); gr.addColorStop(0, 'rgba(8,6,6,.92)'); gr.addColorStop(.5, 'rgba(8,6,6,.8)'); gr.addColorStop(1, 'rgba(8,6,6,0)'); ctx.fillStyle = gr; ctx.fillRect(1000, 500, 940, 600);   // sağ alt: rozet bölgesi koyu
  ctx.restore(); }

// ── R2: Hipodrom'un içinden. Sağda geniş, basık kemerli taş kapı; içi yangın/toz ışığı; ışığın önünde mızraklı asker siluetleri; ön planda sıkışmış kalabalık başları. Kan, beden yok ──
function kapakR2(R, st) { R.kat(0, 1, 0); R.tonGrad(YOL.rect(-200, -200, 2400, 1500), .12, .2, 0, 1080);
  const kx0 = 1010, kx1 = 1730, ky = 300, zy = 830, kr = 70;   // kapı açıklığı; kr: basık kemerin oku
  R.kat(1, 1, 0); N_boya(R, g => { const r = R_r(9);
    let gr = g.createLinearGradient(0, 0, 0, 260); gr.addColorStop(0, 'rgb(120,24,12)'); gr.addColorStop(1, 'rgb(236,84,26)'); g.fillStyle = gr; g.fillRect(-100, -100, 2200, 360);   // gök: yangın kızılı
    R_duman(g, -100, 2000, -60, 60, 8, 4, '12,8,8', .7);
    // tribün basamakları (kapının iki yanında ve üstünde): yatay kademeler, yukarı doğru geri çekilir
    for (let i = 0; i < 5; i++) { const y = 70 + i * 34; g.fillStyle = `rgb(${40 + i * 7},${28 + i * 4},${24 + i * 3})`; g.fillRect(-100, y, 2200, 36); g.fillStyle = 'rgba(255,150,80,.16)'; g.fillRect(-100, y, 2200, 4); }
    // arena duvarı: taş örgü
    g.fillStyle = 'rgb(48,38,34)'; g.fillRect(-100, 240, 2200, zy - 240);
    g.strokeStyle = 'rgba(16,12,11,.8)'; g.lineWidth = 3; for (let j = 0; j < 9; j++) { const y = 240 + j * 66; g.beginPath(); g.moveTo(-100, y); g.lineTo(2100, y); g.stroke(); for (let x = -80 + (j % 2) * 70 + r() * 20; x < 2000; x += 140) { g.beginPath(); g.moveTo(x, y); g.lineTo(x, y + 66); g.stroke(); } }
    g.fillStyle = 'rgb(64,50,42)'; g.fillRect(-100, 228, 2200, 16);   // duvar üst silmesi
    // kum
    gr = g.createLinearGradient(0, zy, 0, 1080); gr.addColorStop(0, 'rgb(74,50,36)'); gr.addColorStop(1, 'rgb(30,20,16)'); g.fillStyle = gr; g.fillRect(-100, zy, 2200, 300);
    // kapı: kalın kemer taşları + açıklık (geniş, basık)
    const yol = () => { g.beginPath(); g.moveTo(kx0, zy); g.lineTo(kx0, ky + kr); g.quadraticCurveTo((kx0 + kx1) / 2, ky - kr, kx1, ky + kr); g.lineTo(kx1, zy); g.closePath(); };
    g.save(); g.lineWidth = 86; g.strokeStyle = 'rgb(82,62,50)'; g.lineJoin = 'miter'; yol(); g.stroke(); g.lineWidth = 3; g.strokeStyle = 'rgba(20,14,12,.8)';
    for (let i = 0; i <= 12; i++) { const u = i / 12, px = kx0 + (kx1 - kx0) * u, py = ky + kr - Math.sin(Math.PI * u) * kr * 1.0; g.beginPath(); g.moveTo(px, py); g.lineTo(px + (u - .5) * 30, py - 44); g.stroke(); }   // kemer taşı derzleri
    g.restore(); yol(); g.save(); g.clip();
    gr = g.createRadialGradient((kx0 + kx1) / 2, zy - 120, 40, (kx0 + kx1) / 2, zy - 160, 560); gr.addColorStop(0, 'rgb(255,250,214)'); gr.addColorStop(.4, 'rgb(255,204,96)'); gr.addColorStop(.8, 'rgb(255,120,36)'); gr.addColorStop(1, 'rgb(214,56,20)'); g.fillStyle = gr; g.fillRect(kx0, ky - kr, kx1 - kx0, zy - ky + kr);   // içi: yangın ve toz ışığı
    R_duman(g, kx0, kx1, ky - 40, ky + 90, 4, 12, '150,40,16', .45);
    // askerler: ışığın önünde koyu siluet; miğfer, oval kalkan, dik mızrak (yatay kol yok)
    g.fillStyle = 'rgb(14,10,10)'; g.strokeStyle = 'rgb(14,10,10)'; g.lineCap = 'butt';
    for (const [x, mz] of [[1090, -.03], [1180, .02], [1322, .05], [1468, -.04], [1600, .03], [1688, -.02]]) { g.lineWidth = 6; g.beginPath(); g.moveTo(x, zy - 60); g.lineTo(x + mz * 300, zy - 470); g.stroke(); g.beginPath(); g.moveTo(x + mz * 300 - 9, zy - 462); g.lineTo(x + mz * 322, zy - 510); g.lineTo(x + mz * 300 + 9, zy - 462); g.closePath(); g.fill(); }   /* arka sıra: yalnız mızraklar */
    for (const [x, s, mz, kal] of [[1108, .95, -.04, 1], [1250, 1.04, .03, 1], [1394, 1.12, -.02, 1], [1536, 1.02, .04, 1], [1664, .93, -.03, 0]]) { const h = 420 * s, y = zy + 6;
      g.beginPath(); g.ellipse(x, y - h * .9, h * .07, h * .085, 0, 0, TAU); g.fill(); g.beginPath(); g.moveTo(x - h * .09, y - h * .9); g.quadraticCurveTo(x - h * .09, y - h * 1.01, x, y - h * 1.02); g.quadraticCurveTo(x + h * .09, y - h * 1.01, x + h * .09, y - h * .9); g.closePath(); g.fill(); g.fillRect(x - h * .012, y - h * 1.08, h * .024, h * .08);   /* baş, miğfer, tepelik */
      g.beginPath(); g.moveTo(x - h * .15, y - h * .79); g.lineTo(x + h * .15, y - h * .79); g.lineTo(x + h * .1, y - h * .5); g.lineTo(x + h * .13, y - h * .3); g.lineTo(x - h * .13, y - h * .3); g.lineTo(x - h * .1, y - h * .5); g.closePath(); g.fill();   /* gövde ve etek */
      g.fillRect(x - h * .095, y - h * .32, h * .065, h * .32); g.fillRect(x + h * .03, y - h * .32, h * .065, h * .32);   /* bacaklar */
      if (kal) { g.beginPath(); g.ellipse(x - h * .13, y - h * .52, h * .1, h * .17, 0, 0, TAU); g.fill(); }
      g.lineWidth = Math.max(8, h * .022); const sx = x + h * .19; g.beginPath(); g.moveTo(sx, y - h * .05); g.lineTo(sx + mz * h, y - h * 1.42); g.stroke();
      g.beginPath(); g.moveTo(sx + mz * h - h * .035, y - h * 1.4); g.lineTo(sx + mz * h * 1.08, y - h * 1.56); g.lineTo(sx + mz * h + h * .035, y - h * 1.4); g.closePath(); g.fill();
      g.lineWidth = h * .05; g.beginPath(); g.moveTo(x + h * .13, y - h * .74); g.lineTo(sx + mz * h * .45, y - h * .62); g.stroke(); }   /* mızrağı tutan kol: aşağı eğik, yatay değil */
    g.restore();
    // kapıdan kuma düşen ışık ve asker gölgeleri
    g.save(); g.beginPath(); g.moveTo(kx0, zy); g.lineTo(kx1, zy); g.lineTo(kx1 + 260, 1100); g.lineTo(kx0 - 700, 1100); g.closePath(); gr = g.createLinearGradient(0, zy, 0, 1080); gr.addColorStop(0, 'rgba(255,196,90,.95)'); gr.addColorStop(1, 'rgba(250,110,36,.6)'); g.fillStyle = gr; g.fill();
    g.fillStyle = 'rgba(14,10,10,.6)'; for (const x of [1108, 1250, 1394, 1536, 1664]) { g.beginPath(); g.moveTo(x - 40, zy); g.lineTo(x + 40, zy); g.lineTo(x + 60 + (x - 1380) * .5, 1100); g.lineTo(x - 80 + (x - 1380) * .5, 1100); g.closePath(); g.fill(); } g.restore();
    gr = g.createRadialGradient((kx0 + kx1) / 2, 560, 300, (kx0 + kx1) / 2, 560, 900); gr.addColorStop(0, 'rgba(255,120,40,.38)'); gr.addColorStop(1, 'rgba(255,120,40,0)'); g.fillStyle = gr; g.fillRect(-100, -100, 2200, 1300);   // ışık taşması
  });
  // ön planda kalabalık: sıkışmış, düzensiz baş ve omuzlar (sıra değil), kapıya dönük; tepelerinde ince kızıl kenar ışığı
  R.kat(4, 1, 0); N_boya(R, g => { const r = R_r(31);
    for (const [y0, sc, kc] of [[905, .8, 30], [965, 1, 20], [1040, 1.25, 12]]) { let x = -60 + r() * 40; while (x < 1990) { const s = sc * (.85 + r() * .4), y = y0 + (r() - .5) * 46, w = 62 * s;
        g.fillStyle = `rgb(${kc},${kc - 6},${kc - 6})`; g.beginPath(); g.ellipse(x, y, w * .5, w * .62, (r() - .5) * .3, 0, TAU); g.fill(); g.beginPath(); g.moveTo(x - w * 1.05, y + w * 2.6); g.quadraticCurveTo(x - w * 1.0, y + w * .7, x - w * .3, y + w * .6); g.lineTo(x + w * .3, y + w * .6); g.quadraticCurveTo(x + w * 1.0, y + w * .7, x + w * 1.05, y + w * 2.6); g.closePath(); g.fill();
        
        x += w * (1.25 + r() * .7); } } });
  R.kat(6, 0, 0); N_boya(R, g => { let gr = g.createRadialGradient(300, 260, 60, 300, 260, 860); gr.addColorStop(0, 'rgba(8,6,6,.9)'); gr.addColorStop(.6, 'rgba(8,6,6,.6)'); gr.addColorStop(1, 'rgba(8,6,6,0)'); g.fillStyle = gr; g.fillRect(-100, -100, 2200, 1300);
    gr = g.createLinearGradient(0, 940, 0, 1080); gr.addColorStop(0, 'rgba(6,5,5,0)'); gr.addColorStop(1, 'rgba(6,5,5,.7)'); g.fillStyle = gr; g.fillRect(-100, 940, 2200, 160); });
}

// ── R3: düz lentolu, kalın taş söveli saray penceresi (iki sütunlu), kadrajın sağ yarısı; içinde kızıl gök, duman sütunları, yanan şehir (kubbesiz), kıyıda küçük kürekli fenerli gemi ──
function kapakR3(R, st) { P_duvar(R, .9); const x0 = 980, x1 = 1830, y0 = 96, y1 = 806, w = x1 - x0, dz = 600;
  R.kat(2, 1, 0); N_boya(R, g => { const gr = g.createRadialGradient(x0 + w / 2, 480, 300, x0 + w / 2, 480, 1150); gr.addColorStop(0, 'rgba(244,84,28,.62)'); gr.addColorStop(1, 'rgba(240,84,30,0)'); g.fillStyle = gr; g.fillRect(-100, -300, 2200, 1500); });   // odaya taşan kızıl ışık
  R.kat(3, 1, 0); N_boya(R, g => { const r = R_r(17); g.save(); g.beginPath(); g.rect(x0, y0, w, y1 - y0); g.clip();
    let gr = g.createLinearGradient(0, y0, 0, dz); gr.addColorStop(0, 'rgb(96,18,12)'); gr.addColorStop(.45, 'rgb(206,52,20)'); gr.addColorStop(.85, 'rgb(250,128,36)'); gr.addColorStop(1, 'rgb(255,206,110)'); g.fillStyle = gr; g.fillRect(x0, y0, w, dz - y0);
    // duman sütunları: ufuktan yükselir, rüzgârla sağa yatar
    g.save(); g.filter = 'blur(12px)'; for (const [bx, bw, eg] of [[x0 + w * .17, 34, 150], [x0 + w * .5, 46, 230], [x0 + w * .84, 30, 120]]) for (let i = 0; i <= 26; i++) { const t = i / 26, cx = bx + eg * Math.pow(t, 1.5) + (r() - .5) * 26 * t, cy = dz - 40 - t * (dz - y0 + 40), rad = bw * (.55 + 3.2 * t) * (.8 + r() * .4);
      g.fillStyle = `rgba(${18 + Math.round(40 * (1 - t))},${10 + Math.round(8 * (1 - t))},10,.9)`; g.beginPath(); g.arc(cx, cy, rad, 0, TAU); g.fill(); } g.restore();   /* duman sütunları: ufuktan kabararak yükselir, rüzgârla yatar */
    g.save(); g.filter = 'blur(16px)'; for (let i = 0; i < 12; i++) { g.fillStyle = r() < .5 ? 'rgba(255,226,130,.9)' : 'rgba(255,150,44,.9)'; g.beginPath(); g.ellipse(x0 + r() * w, dz - 30, 50 + r() * 70, 30 + r() * 60, 0, 0, TAU); g.fill(); } g.restore();   /* çatıların ardında kor */
    g.save(); g.filter = 'blur(2.5px)'; for (let i = 0; i < 13; i++) { const cx = x0 + (i + r()) * w / 13, hh = 70 + r() * 130, ww = 22 + r() * 26, eg = 14 + r() * 22; g.fillStyle = r() < .45 ? 'rgb(255,226,130)' : 'rgb(255,146,40)'; g.beginPath(); g.moveTo(cx - ww, dz - 16); g.bezierCurveTo(cx - ww * 1.2, dz - hh * .5, cx + eg * .2, dz - hh * .6, cx + eg, dz - 16 - hh); g.bezierCurveTo(cx + eg * .6 + ww * .5, dz - hh * .55, cx + ww * 1.3, dz - hh * .3, cx + ww, dz - 16); g.closePath(); g.fill(); } g.restore();   /* alev dilleri: eğri, rüzgârla aynı yana */
    g.fillStyle = 'rgb(20,12,11)'; g.beginPath(); g.moveTo(x0, dz + 6); let x = x0; while (x < x1) { const bw = 50 + r() * 80, bh = 26 + r() * 60; g.lineTo(x, dz - bh); if (r() < .5) g.lineTo(x + bw / 2, dz - bh - bw * .2); g.lineTo(x + bw, dz - bh); x += bw; } g.lineTo(x1, dz + 6); g.closePath(); g.fill();
    // deniz: kızıl yansıma
    gr = g.createLinearGradient(0, dz, 0, y1); gr.addColorStop(0, 'rgb(170,56,24)'); gr.addColorStop(1, 'rgb(50,16,12)'); g.fillStyle = gr; g.fillRect(x0, dz, w, y1 - dz);
    for (let i = 0; i < 16; i++) { g.fillStyle = `rgba(255,${150 + Math.round(r() * 60)},70,${.25 + r() * .4})`; g.beginPath(); g.ellipse(x0 + r() * w, dz + 16 + r() * (y1 - dz - 30), 30 + r() * 80, 2.4, 0, 0, TAU); g.fill(); }
    g.restore(); });
  // gemi: kıyıda, küçük; kürekli ve fenerli (koyu siluet, fener sarı nokta)
  R.kat(4, 1, 0); R.klipYol(YOL.rect(x0, y0, w, y1 - y0)); { const q = P_gemiYol(x0 + w * .49, 728, 40), { X, Y } = q;
    for (let i = 0; i < 6; i++) { const u = -1.75 + i * .5; R.cizgi(YOL.poly([[X(u), Y(.25)], [X(u - .5), Y(-.8)]], false), 3, .06, 1); }
    for (const p of [q.govde, q.direk, q.seren]) R.dolgu(p, 'rgb(16,10,10)'); R.dolgu(q.yel, 'rgb(64,30,22)');
    N_boya(R, g => { const fx = X(2.98), fy = Y(1.32); const gr = g.createRadialGradient(fx, fy, 2, fx, fy, 70); gr.addColorStop(0, 'rgba(255,240,170,.9)'); gr.addColorStop(1, 'rgba(255,220,120,0)'); g.fillStyle = gr; g.fillRect(fx - 80, fy - 80, 160, 160); g.fillStyle = 'rgb(255,248,210)'; g.fillRect(fx - 6, fy - 9, 12, 18); }); } R.klipBitir();
  // söve: kalın taş çerçeve, düz lento, ortada iki sütun; eşik
  R.kat(5, 1, 0); N_boya(R, g => { g.fillStyle = 'rgb(44,34,32)'; g.fillRect(x0 - 70, y0 - 76, w + 140, 76); g.fillRect(x0 - 70, y0, 70, y1 - y0); g.fillRect(x1, y0, 70, y1 - y0); g.fillStyle = 'rgb(58,44,40)'; g.fillRect(x0 - 96, y1, w + 192, 44);
    g.strokeStyle = 'rgba(14,10,10,.8)'; g.lineWidth = 3; for (let i = 1; i < 6; i++) { const xx = x0 - 70 + (w + 140) * i / 6; g.beginPath(); g.moveTo(xx, y0 - 76); g.lineTo(xx, y0); g.stroke(); } for (let i = 1; i < 5; i++) for (const xx of [x0 - 70, x1]) { g.beginPath(); g.moveTo(xx, y0 + (y1 - y0) * i / 5); g.lineTo(xx + 70, y0 + (y1 - y0) * i / 5); g.stroke(); }
    for (const cx of [x0 + w * .34, x0 + w * .67]) { g.fillStyle = 'rgb(30,22,22)'; g.fillRect(cx - 17, y0 + 34, 34, y1 - y0 - 62); g.fillRect(cx - 30, y0, 60, 36); g.fillRect(cx - 30, y1 - 30, 60, 30); g.fillStyle = 'rgba(255,130,60,.5)'; g.fillRect(cx - 17, y0 + 34, 5, y1 - y0 - 62); }
    g.fillStyle = 'rgba(255,140,60,.55)'; g.fillRect(x0 - 96, y1, w + 192, 5); g.fillRect(x0 - 6, y0, 6, y1 - y0); g.fillRect(x1, y0, 6, y1 - y0);   // sövenin iç kenarı ışık alır
    R_duman(g, x0 + 100, x1 + 200, y0 - 110, y0 + 10, 5, 8, '14,10,10', .55); });   // duman lentonun üstünden içeri taşar
  P_solKarart(R, .62); P_altKarart(R, 860, .8);
  R.kat(7, 0, 0); N_boya(R, g => { g.save(); g.globalCompositeOperation = 'lighter'; g.filter = 'blur(50px)'; const gr = g.createLinearGradient(x0 - 96, 0, 300, 0); gr.addColorStop(0, 'rgba(255,96,30,.3)'); gr.addColorStop(1, 'rgba(255,96,30,0)'); g.fillStyle = gr; g.beginPath(); g.moveTo(x0 - 96, y1 + 44); g.lineTo(x0 - 96, y1 + 4); g.lineTo(200, 800); g.lineTo(200, 1200); g.lineTo(x1 + 96, 1200); g.lineTo(x1 + 96, y1 + 44); g.closePath(); g.fill(); g.restore(); });   /* pencereden odaya düşen kızıl ışık */
}

// ── R4 (serbest, şartlı): iki gücün çarpışması, kanalın siluet diliyle. Kare çaprazdan ikiye bölünür: solda gece denizi ve bekleyen gemi (kaçış), sağda yangın (kalış);
// iki hükümdar yüz yüze: Jüstinyen'in arkası gemide, Theodora'nın arkası yangında ──
function kapakR4(R, st) { R.kat(0, 1, 0); R.tonGrad(YOL.rect(-200, -200, 2400, 1500), .1, .16, 0, 1080);
  R.kenarIsik({ katlar: [3, 4], d: 8, r: 1500, a: 1, x: 1480, y: 560, renk: '255,170,80' });
  const bol = g => { g.beginPath(); g.moveTo(1590, -100); g.lineTo(2100, -100); g.lineTo(2100, 1200); g.lineTo(1370, 1200); g.closePath(); };
  R.kat(1, 1, 0); N_boya(R, g => { const r = R_r(23);
    let gr = g.createLinearGradient(0, 0, 0, 1080); gr.addColorStop(0, 'rgb(8,26,40)'); gr.addColorStop(.72, 'rgb(20,78,98)'); gr.addColorStop(.74, 'rgb(12,46,60)'); gr.addColorStop(1, 'rgb(6,20,28)'); g.fillStyle = gr; g.fillRect(-100, -100, 2200, 1300);   /* sol: gece, deniz */
    for (let i = 0; i < 14; i++) { g.fillStyle = `rgba(120,190,200,${.1 + r() * .2})`; g.beginPath(); g.ellipse(200 + r() * 1200, 820 + r() * 220, 40 + r() * 90, 2.6, 0, 0, TAU); g.fill(); }
    g.save(); bol(g); g.clip(); gr = g.createLinearGradient(0, 0, 0, 1080); gr.addColorStop(0, 'rgb(120,20,12)'); gr.addColorStop(.5, 'rgb(226,58,20)'); gr.addColorStop(.85, 'rgb(255,140,40)'); gr.addColorStop(1, 'rgb(255,206,104)'); g.fillStyle = gr; g.fillRect(1300, -100, 800, 1300);   /* sağ: yangın */
    g.filter = 'blur(2.5px)'; for (let i = 0; i < 12; i++) { const cx = 1380 + (i + r()) * 46, hh = 240 + r() * 420, ww = 34 + r() * 36, eg = -(20 + r() * 50); g.fillStyle = r() < .45 ? 'rgb(255,226,130)' : 'rgb(255,150,44)'; g.beginPath(); g.moveTo(cx - ww, 1100); g.bezierCurveTo(cx - ww * 1.3, 1100 - hh * .5, cx + eg * .2, 1100 - hh * .6, cx + eg, 1100 - hh); g.bezierCurveTo(cx + eg * .5 + ww * .5, 1100 - hh * .55, cx + ww * 1.3, 1100 - hh * .3, cx + ww, 1100); g.closePath(); g.fill(); }
    g.filter = 'none'; R_duman(g, 1400, 2100, -60, 200, 8, 6, '14,9,9', .8); g.restore();
    g.save(); g.filter = 'blur(14px)'; g.strokeStyle = 'rgba(255,214,130,.9)'; g.lineWidth = 16; g.beginPath(); g.moveTo(1590, -100); g.lineTo(1370, 1200); g.stroke(); g.restore();   /* dikiş: iki dünyanın sınırı */
    gr = g.createLinearGradient(1520, 0, 1250, 0); gr.addColorStop(0, 'rgba(255,110,36,.2)'); gr.addColorStop(1, 'rgba(255,110,36,0)'); g.fillStyle = gr; g.fillRect(800, -100, 760, 1300); });   /* yangının ışığı denizin tarafına taşar */
  R.kat(2, 1, 0); { const q = P_gemiYol(470, 890, 50), { X, Y } = q;
    for (let i = 0; i < 6; i++) { const u = -1.75 + i * .5; R.cizgi(YOL.poly([[X(u), Y(.25)], [X(u - .5), Y(-.8)]], false), 3, .05, 1); }
    for (const p of [q.govde, q.direk, q.seren]) R.dolgu(p, 'rgb(6,10,14)'); R.dolgu(q.yel, 'rgb(196,180,150)');
    N_boya(R, g => { const fx = X(2.98), fy = Y(1.32); const gr = g.createRadialGradient(fx, fy, 2, fx, fy, 80); gr.addColorStop(0, 'rgba(255,240,170,.9)'); gr.addColorStop(1, 'rgba(255,220,120,0)'); g.fillStyle = gr; g.fillRect(fx - 90, fy - 90, 180, 180); g.fillStyle = 'rgb(255,248,210)'; g.fillRect(fx - 6, fy - 9, 12, 18);
      const k = g.createRadialGradient(300, 160, 60, 300, 160, 900); k.addColorStop(0, 'rgba(4,8,12,.8)'); k.addColorStop(1, 'rgba(4,8,12,0)'); g.fillStyle = k; g.fillRect(-100, -100, 1500, 1200); }); }
  const B = 2100;
  R.kat(3, 1, .9); D_just(R, { x: 1100, y: 150 + B, boy: B, f: 1, basEgim: .03 }, { isik: .3 });
  R.kat(4, 1, .9); theo(R, { x: 1775, y: 205 + B, boy: B * .95, f: -1, basEgim: -.02, ruzgar: .1 }, 1, true);
  R.kat(7, 0, 0); N_boya(R, g => { let gr = g.createLinearGradient(0, 800, 0, 1080); gr.addColorStop(0, 'rgba(8,6,6,0)'); gr.addColorStop(1, 'rgba(8,6,6,.92)'); g.fillStyle = gr; g.fillRect(1340, 800, 800, 300);
    gr = g.createLinearGradient(0, 960, 0, 1080); gr.addColorStop(0, 'rgba(8,6,6,0)'); gr.addColorStop(1, 'rgba(8,6,6,.7)'); g.fillStyle = gr; g.fillRect(-100, 960, 1500, 140); });
}

Object.assign(KAPAK_N, {
  R1: { ciz: kapakR1, son: R1_son, yazi: [['KAÇMAYI', null], ['REDDETTİ', 'rgb(255,138,40)']], sinir: 850, y0: 285 },
  R2a: { ciz: kapakR2, yazi: [['BİR GÜNDE', null, 250], ['30.000', R_AMBER, 400]], sinir: 880 },
  R2b: { ciz: kapakR2, yazi: [['KAPILAR', null], ['KAPANDI', R_AMBER]], sinir: 880 },
  R3: { ciz: kapakR3, yazi: [['KAÇAR', R_KIZIL], ['MIYDIN?', null]], sinir: 840 },
  R4: { ciz: kapakR4, yazi: [['BİRİ', null], ['KAÇACAKTI', 'rgb(255,128,40)']], sinir: 700 } });
function R_yazi(ctx, K) { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.textBaseline = 'alphabetic'; ctx.letterSpacing = '6px'; let y = K.y0 ?? 70; const x = 78, sinir = K.sinir || 880;
  for (const [s, renk, ozel] of K.yazi) { let p = ozel || K.px || 330; ctx.font = `400 ${p}px "Bebas Neue"`; const w = ctx.measureText(s).width; if (w > sinir) { p = Math.floor(p * sinir / w); ctx.font = `400 ${p}px "Bebas Neue"`; }
    y += p * .7; ctx.shadowColor = 'rgba(0,0,0,.8)'; ctx.shadowBlur = 30; ctx.fillStyle = renk || FILDISI; ctx.fillText(s, x, y); ctx.shadowBlur = 8; ctx.fillText(s, x, y); y += Math.max(p * .28, 80); }
  ctx.restore(); }
(async () => {
  while (!window.READY_P) await new Promise(r => setTimeout(r, 50));
  const eski = window.kapakN;
  window.kapakN = (ad, yazili = true) => { const K = KAPAK_N[ad]; if (!/^R/.test(ad)) return eski(ad, yazili);
    window.KAM_SABIT = { x: 960, y: 540, z: 1, r: 0 }; SHOTS.length = 0; plan('KAPAK_' + ad, 0, 'orta', K.ciz); window.DUR = 10;
    const c = window.renderAt(1), ctx = c.getContext('2d'); if (K.son) K.son(ctx); if (yazili) R_yazi(ctx, K); return c.toDataURL('image/png'); };
  window.READY_R = true;
})();
