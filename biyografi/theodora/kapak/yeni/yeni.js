// Theodora: yeni kapak adayları N1–N3 (16 Aralık 2026). kapak.js'in üstüne biner (kapak.js'e dokunulmaz): filmin kolaj motoru, liman levhası, BIZANS tahtı.
// Ortak: sakin koyu zemin, TEK parlak/renkli nesne sağda, 2 kelime sol üstte (Bebas Neue, fildişi; vurgu kelimesi nesnenin renginde), sağ alt rozet bölgesi boş/sade.
//   N1 "GEMİ / HAZIRDI"  : figürsüz; iskelede bekleyen boş gemi, fenerle aydınlanan yelken; şehir ufukta kısık kor.
//   N2 "HAYIR / DEDİ"    : Ravenna mozaiğinden yüz (hale maskeli; kapak_M.jpg'den geri kesildi), düz koyu zemin, tek ince kor çizgisi.  N2b: "KAÇMADI"
//   N3 "KEFENİ / SEÇTİ"  : figürsüz; boş tahta atılmış mor manto ve diadem (Prokopios, Savaşlar I.24: "hükümdarlık güzel bir kefendir"; tırnak yok).
// window.kapakN('N1'|'N2'|'N2b'|'N3', yazili) → 1920×1080 dataURL (PNG).
'use strict';
const N_KEHRIBAR = 'rgb(244,170,66)', N_ALTIN = 'rgb(226,176,79)', N_MOR = 'rgb(178,112,208)';
const N_kir = R => R.ton(YOL.rect(0, 0, 1, 1), .5, 0);   // R.g() ile doğrudan çizimden sonra katmanı "kirli" işaretler (kapak.js'teki yol)
function N_boya(R, f) { const g = R.g(); g.save(); f(g); g.restore(); N_kir(R); }

// ── N1 ──
const N1_LV = { p: 1, x: -60, y: 190, s: 1920 / 1344 };
function N_gemi(R, x, y, s, iskele) { const X = v => x + v * s, Y = v => y - v * s;   // C_gemi'nin kopyası: pruva solda (açık deniz), kıç sağda (rıhtım); yelken yarı açık (çıplak direk-seren kesişimi haç okunur)
  const govde = YOL.sp([[X(-2.75), Y(.95)], [X(-2.35), Y(.25)], [X(-1.6), Y(-.32)], [X(0), Y(-.42)], [X(1.5), Y(-.3)], [X(2.3), Y(.15)], [X(2.55), Y(.75)], [X(2.2), Y(.62)], [X(1.2), Y(.48)], [X(-1.2), Y(.5)], [X(-2.3), Y(.62)]], true, .7);
  const direk = YOL.poly([[X(-.3) - s * .05, Y(.45)], [X(-.3) + s * .05, Y(.45)], [X(-.28) + s * .035, Y(3.3)], [X(-.28) - s * .035, Y(3.3)]]);
  const seren = YOL.poly([[X(1.5), Y(2.25) + s * .05], [X(-2.1), Y(4.55) + s * .05], [X(-2.1), Y(4.55) - s * .05], [X(1.5), Y(2.25) - s * .05]]);
  R.kat(2, 1, .5); N_boya(R, g => { for (let i = 0; i < 9; i++) { g.fillStyle = `rgba(250,188,96,${.5 - i * .05})`; g.beginPath(); g.ellipse(x - s * .5 + Math.sin(i * 2.1) * s * .35, y + s * (.62 + i * .2), s * (1.7 - i * .15), 3.2, 0, 0, TAU); g.fill(); } });   // yelkenin sudaki sıcak yansıması
  R.ton(govde, .2, 1, { kw: 3 }); R.ton(direk, .3, 1, { kenar: false }); R.ton(seren, .34, 1, { kenar: false });   // tur 2: gövde koyu zeminde eriyordu → bir ton açık, küpeştede fener ışığı
  R.dolgu(govde, g => { const gr = g.createRadialGradient(X(.35), Y(.6), s * .1, X(.35), Y(.6), s * 2.6); gr.addColorStop(0, 'rgba(240,170,84,.6)'); gr.addColorStop(1, 'rgba(240,170,84,0)'); return gr; });
  R.cizgi(YOL.sp([[X(-2.7), Y(.93)], [X(-2.3), Y(.62)], [X(-1.2), Y(.5)], [X(1.2), Y(.48)], [X(2.2), Y(.62)], [X(2.53), Y(.75)]], false, .7), Math.max(3, s * .045), .82, .85);   // küpeşte: ışık alan kenar
  R.cizgi(YOL.sp([[X(-2.3), Y(.2)], [X(0), Y(-.12)], [X(2.2), Y(.12)]], false, .8), Math.max(2, s * .03), .34, .7);
  const yp = [[X(1.45), Y(2.2)], [X(.4), Y(2.95)], [X(-.6), Y(3.6)], [X(-2.05), Y(4.5)], [X(-1.95), Y(3.4)], [X(-1.5), Y(2.2)], [X(-.7), Y(1.35)], [X(.3), Y(1.15)], [X(1.1), Y(1.55)]], yel = YOL.sp(yp, true, .8);
  R.kat(3, 1, .6); R.ton(yel, .8, 1, { kw: 3 });
  R.dolgu(yel, g => { const gr = g.createRadialGradient(X(-.1), Y(1.0), s * .2, X(-.4), Y(2.2), s * 3.3); gr.addColorStop(0, 'rgb(255,226,150)'); gr.addColorStop(.45, 'rgb(246,176,78)'); gr.addColorStop(1, 'rgb(176,104,44)'); return gr; });   // fener aşağıdan vurur: etek açık sarı, tepe koyu kehribar
  for (const [a, b] of [[[X(.3), Y(2.85)], [X(.0), Y(1.3)]], [[X(-.9), Y(3.75)], [X(-1.0), Y(1.7)]]]) R.cizgi(YOL.sp([a, [(a[0] + b[0]) / 2 - s * .25, (a[1] + b[1]) / 2], b], false, .8), Math.max(1.5, s * .025), .3, .45);
  if (iskele) R.ton(YOL.poly([[X(2.05), Y(.55)], [iskele[0], iskele[1] - 11], [iskele[0], iskele[1] + 11], [X(2.05), Y(.55) + 22]]), .5, 1, { kw: 3 });   // iskele tahtası rıhtımda: binen yok
  // güverte feneri (direğin dibinde): küçük sıcak nokta + yumuşak ışık
  N_boya(R, g => { const fx = X(.35), fy = Y(.78); let gr = g.createRadialGradient(fx, fy, 2, fx, fy, s * 1.5); gr.addColorStop(0, 'rgba(255,214,130,.55)'); gr.addColorStop(1, 'rgba(255,180,90,0)'); g.fillStyle = gr; g.fillRect(fx - s * 2, fy - s * 2, s * 4, s * 4);
    g.fillStyle = 'rgb(255,236,180)'; g.beginPath(); g.ellipse(fx, fy, s * .09, s * .13, 0, 0, TAU); g.fill(); });
}
function kapakN1(R, st) { const o = N1_LV, yu = lvXY(o, 0, 330)[1], ys = lvXY(o, 0, 410)[1];   // yu: surların tepesi, ys: kıyı çizgisi
  if (!levha(R, st, 'liman', o)) { R.kat(0, 1, 0); R.tonGrad(YOL.rect(-200, -200, 2400, 1500), .2, .44, 0, 1080); }
  R.kat(1, 1, 0); N_boya(R, g => {
    g.fillStyle = 'rgba(13,11,12,.74)'; g.fillRect(-200, -200, 2400, 1500);   // gece: levha bastırılır (sakin koyu zemin)
    let gr;   // uzak şehir: surların ardında kısık kor (alev dili yok); sağa doğru söner (odak gemide). Dikey şeritlerle: kutu kenarı kalmaz
    for (let xx = -200; xx < 1500; xx += 4) { const a = .36 * clamp((1350 - xx) / 700) ; gr = g.createLinearGradient(0, yu - 120, 0, yu + 40); gr.addColorStop(0, 'rgba(226,120,44,0)'); gr.addColorStop(.8, `rgba(226,120,44,${a})`); gr.addColorStop(1, 'rgba(226,120,44,0)'); g.fillStyle = gr; g.fillRect(xx, yu - 120, 4, 160); }
    for (let i = 0; i < 7; i++) { g.fillStyle = `rgba(214,120,52,${.2 - i * .022})`; g.beginPath(); g.ellipse(360 + Math.sin(i * 1.7) * 150, ys + 26 + i * 20, 240 - i * 22, 2.6, 0, 0, TAU); g.fill(); }   // korun sudaki soluk izi
  });
  N_gemi(R, 1410, 796, 132, [1800, 905]);   // tur 2: gemi %8 büyüdü
  // rıhtım: sağ altta koyu, sade taş (rozet bölgesi)
  R.kat(4, 1, .5); R.ton(YOL.poly([[1560, 1100], [1640, 900], [2000, 900], [2000, 1100]]), .2, 1, { kw: 3 }); R.ton(YOL.poly([[1640, 900], [2000, 900], [2000, 916], [1634, 916]]), .3, 1, { kenar: false });
  R.kat(6, 0, 0); N_boya(R, g => { let gr = g.createRadialGradient(380, 140, 60, 380, 140, 1000); gr.addColorStop(0, 'rgba(10,8,8,.6)'); gr.addColorStop(.6, 'rgba(10,8,8,.3)'); gr.addColorStop(1, 'rgba(10,8,8,0)'); g.fillStyle = gr; g.fillRect(-100, -100, 2200, 1300);
    gr = g.createLinearGradient(0, 860, 0, 1080); gr.addColorStop(0, 'rgba(8,6,6,0)'); gr.addColorStop(1, 'rgba(8,6,6,.75)'); g.fillStyle = gr; g.fillRect(-100, 860, 2200, 240); });
}

// ── N2: motor yalnız kâğıt zemini verir; yüz ve kor çizgisi sonradan düz tuvale ──
function kapakN2(R, st) { R.kat(0, 1, 0); R.tonGrad(YOL.rect(-200, -200, 2400, 1500), .17, .1, 0, 1080);
  R.kat(1, 1, 0); N_boya(R, g => { g.fillStyle = 'rgba(16,12,14,.5)'; g.fillRect(-200, -200, 2400, 1500);
    const gr = g.createRadialGradient(1500, 480, 80, 1500, 480, 900); gr.addColorStop(0, 'rgba(120,84,60,.3)'); gr.addColorStop(1, 'rgba(120,84,60,0)'); g.fillStyle = gr; g.fillRect(400, -200, 1700, 1500); }); }   // yüzün arkasında çok hafif sıcaklık (disk değil: geniş, kenarsız)
function N2_son(ctx) { const im = KOLAJ.GOR.n_yuz; if (!im) { console.log('HATA yuz.png yok'); return; }
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
  // tek ince kor çizgisi: sol altta uzak ufuk (bina yok, alev yok); uçları söner, üstünde elips biçimli çok hafif ışıma (kutu yok)
  const y = 900; let gr = ctx.createLinearGradient(40, 0, 1150, 0); gr.addColorStop(0, 'rgba(240,146,56,0)'); gr.addColorStop(.25, 'rgba(240,146,56,.95)'); gr.addColorStop(.7, 'rgba(240,146,56,.8)'); gr.addColorStop(1, 'rgba(240,146,56,0)');
  ctx.fillStyle = gr; ctx.fillRect(40, y, 1110, 4);
  ctx.save(); ctx.translate(560, y); ctx.scale(1, .16); gr = ctx.createRadialGradient(0, 0, 10, 0, 0, 520); gr.addColorStop(0, 'rgba(232,128,48,.3)'); gr.addColorStop(1, 'rgba(232,128,48,0)'); ctx.fillStyle = gr; ctx.fillRect(-540, -540, 1080, 540); ctx.restore();
  // yüz: sağda, büyük (kapak M'dekinin ~1,2 katı); taç üstte kadraja değer, omuzlar altta genişler; kâğıt kolaj gölgesi
  const k = 1.42, w = im.width * k, h = im.height * k, x = 1150, yy = -66;
  ctx.shadowColor = 'rgba(0,0,0,.7)'; ctx.shadowBlur = 40; ctx.shadowOffsetX = -14; ctx.shadowOffsetY = 12; ctx.drawImage(im, x, yy, w, h);
  ctx.restore(); }

// ── N3 ──
function kapakN3(R, st) {
  R.havuz(1400, 520, 620, { kar: .9, isi: .22, renk: '255,206,150', kat: 2 });
  R.kat(0, 1, 0); R.tonGrad(YOL.rect(-200, -200, 2400, 1500), .2, .3, 0, 1080);
  R.kat(1, 1, 0); N_boya(R, g => { g.fillStyle = 'rgba(14,11,13,.5)'; g.fillRect(-200, -200, 2400, 1500); });
  // alçak sehpa (yaldızlı ahşap, doygunluksuz): tabla + iki ayak; uzun sandık değil (sanduka okunmasın)
  R.kat(3, 1, .8); const ty = 800; R.ton(YOL.rect(1120, ty, 600, 34), .5, 1, { kw: 3 }); R.ton(YOL.rect(1150, ty + 34, 540, 18), .36, 1, { kenar: false });
  for (const x of [1170, 1630]) R.ton(YOL.poly([[x - 22, ty + 52], [x + 22, ty + 52], [x + 14, 1100], [x - 14, 1100]]), .4, 1, { kw: 3 });
  // katlanmış mor manto: üç kat, kat yerleri solda yuvarlak; her katın kenarında okre şerit; bir ucu tabladan sarkar (giysi olduğu okunsun)
  R.kat(4, 1, .9);
  const kat = (x0, x1, y0, y1, c0, c1) => { const r = (y1 - y0) / 2, q = YOL.P(p => { p.moveTo(x0 + r, y0); p.lineTo(x1 - 8, y0); p.quadraticCurveTo(x1, y0, x1, y0 + 8); p.lineTo(x1, y1 - 8); p.quadraticCurveTo(x1, y1, x1 - 8, y1); p.lineTo(x0 + r, y1); p.arc(x0 + r, y0 + r, r, Math.PI / 2, -Math.PI / 2); p.closePath(); });
    R.dolgu(q, g => { const gr = g.createLinearGradient(0, y0, 0, y1); gr.addColorStop(0, c0); gr.addColorStop(1, c1); return gr; }); return q; };
  const sark = YOL.sp([[1500, ty - 8], [1716, ty - 10], [1742, ty + 70], [1730, ty + 190], [1650, ty + 236], [1560, ty + 170], [1516, ty + 60]], true, .7);   // tur 2: sarkan uç büyüdü, geniş okre şerit ve kıvrım (havlu değil giysi)
  R.dolgu(sark, 'rgb(104,46,128)'); R.cizgi(YOL.sp([[1742, ty + 70], [1730, ty + 190], [1650, ty + 236], [1560, ty + 170], [1516, ty + 60]], false, .7), 20, .8, .95);
  for (const p of [[[1600, ty + 10], [1610, ty + 150]], [[1670, ty + 10], [1672, ty + 190]]]) R.cizgi(YOL.poly(p, false), 5, .1, .45);
  kat(1180, 1690, ty - 78, ty, 'rgb(118,54,144)', 'rgb(92,40,114)');
  kat(1214, 1664, ty - 150, ty - 76, 'rgb(134,64,162)', 'rgb(104,46,128)');
  kat(1196, 1690, ty - 226, ty - 148, 'rgb(156,80,188)', 'rgb(122,56,150)');
  for (const yy of [ty - 12, ty - 88, ty - 160]) R.cizgi(YOL.poly([[1260, yy], [1680, yy]], false), 9, .8, .9);   // okre kenar şeritleri
  // diadem: katların üstünde; okre çember (önü kalın bant), üstünde inci sırası, iki yanda sarkan inci dizileri (prependoulia)
  N_boya(R, g => { const cx = 1436, cy = ty - 268, rx = 150, ry = 44;
    g.strokeStyle = 'rgb(150,112,58)'; g.lineWidth = 16; g.beginPath(); g.ellipse(cx, cy - 34, rx, ry, 0, Math.PI, TAU); g.stroke();   // arka yay
    g.fillStyle = 'rgb(222,178,98)'; g.beginPath(); g.ellipse(cx, cy - 34, rx + 8, ry + 4, 0, 0, Math.PI); g.lineTo(cx - rx - 8, cy + 34); g.ellipse(cx, cy + 34, rx + 8, ry + 4, 0, Math.PI, 0, true); g.closePath(); g.fill();   // ön bant
    g.fillStyle = 'rgb(246,236,210)'; for (let i = -3; i <= 3; i++) { const a = Math.PI / 2 + i * .36, px = cx + Math.cos(a) * rx * .98, py = cy + Math.sin(a) * ry; g.beginPath(); g.arc(px, py + 2, 15, 0, TAU); g.fill(); }
    g.fillStyle = 'rgb(150,78,182)'; g.beginPath(); g.ellipse(cx, cy + ry + 2, 24, 19, 0, 0, TAU); g.fill();   // alın taşı (mor: tek renk)
    for (let i = -2; i <= 2; i++) { const a = Math.PI / 2 + i * .5, px = cx + Math.cos(a) * rx, py = cy - 34 + Math.sin(a) * ry - 8; g.beginPath(); g.arc(px, py, 12, 0, TAU); g.fill(); } });   // üst kenarda inci sırası (tur 2: sarkan diziler kumaşın üstünde boncuk okunuyordu, kalktı)
  R.kat(6, 0, 0); N_boya(R, g => { const gr = g.createRadialGradient(380, 140, 60, 380, 140, 1000); gr.addColorStop(0, 'rgba(10,8,9,.6)'); gr.addColorStop(.6, 'rgba(10,8,9,.3)'); gr.addColorStop(1, 'rgba(10,8,9,0)'); g.fillStyle = gr; g.fillRect(-100, -100, 2200, 1300); });
}

// ── yazı: iki satır, sol üst; [sözcük, renk] ──
function N_yazi(ctx, satirlar, px = 330, golge = .6) { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.font = `400 ${px}px "Bebas Neue"`; ctx.textBaseline = 'alphabetic'; ctx.letterSpacing = '6px';
  const cap = px * .7, ara = px * .98; let y = 70 + cap; const x = 78;
  for (const [s, renk] of satirlar) { ctx.shadowColor = `rgba(0,0,0,${golge})`; ctx.shadowBlur = 26; ctx.fillStyle = renk || FILDISI; ctx.fillText(s, x, y); y += ara; }
  ctx.restore(); }

const KAPAK_N = {
  N1: { ciz: kapakN1, yazi: [['GEMİ', N_KEHRIBAR], ['HAZIRDI', null]] },
  N2: { ciz: kapakN2, son: N2_son, yazi: [['HAYIR', N_ALTIN], ['DEDİ', null]], px: 380 },
  N2b: { ciz: kapakN2, son: N2_son, yazi: [['KAÇMADI', null]], px: 300 },
  N3: { ciz: kapakN3, yazi: [['KEFENİ', N_MOR], ['SEÇTİ', null]] } };
(async () => {
  while (!window.READY) await new Promise(r => setTimeout(r, 50));
  await KOLAJ.gorselYukle('n_yuz', 'yeni/yuz.png');
  window.kapakN = (ad, yazili = true) => { const K = KAPAK_N[ad]; window.KAM_SABIT = { x: 960, y: 540, z: 1, r: 0 }; SHOTS.length = 0; plan('KAPAK_' + ad, 0, 'orta', K.ciz); window.DUR = 10;
    const c = window.renderAt(1), ctx = c.getContext('2d'); if (K.son) K.son(ctx); if (yazili) N_yazi(ctx, K.yazi, K.px || 330, K.golge ?? .6); return c.toDataURL('image/png'); };
  window.READY_N = true;
})();
