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
  R.koyu({ l: [govde, direk, seren] }, { pay: 3, payA: .35 });
  R.cizgi(YOL.sp([[X(-2.3), Y(.5)], [X(0), Y(.18)], [X(2.2), Y(.48)]], false, .8), Math.max(2, s * .04), .34, .8);
  const yp = [[X(1.45), Y(2.2)], [X(.4), Y(2.95)], [X(-.6), Y(3.6)], [X(-2.05), Y(4.5)], [X(-1.95), Y(3.4)], [X(-1.5), Y(2.2)], [X(-.7), Y(1.35)], [X(.3), Y(1.15)], [X(1.1), Y(1.55)]], yel = YOL.sp(yp, true, .8);
  R.kat(3, 1, .6); R.ton(yel, .8, 1, { kw: 3 });
  R.dolgu(yel, g => { const gr = g.createRadialGradient(X(-.1), Y(1.0), s * .2, X(-.4), Y(2.2), s * 3.3); gr.addColorStop(0, 'rgb(255,226,150)'); gr.addColorStop(.45, 'rgb(246,176,78)'); gr.addColorStop(1, 'rgb(176,104,44)'); return gr; });   // fener aşağıdan vurur: etek açık sarı, tepe koyu kehribar
  for (const [a, b] of [[[X(.3), Y(2.85)], [X(.0), Y(1.3)]], [[X(-.9), Y(3.75)], [X(-1.0), Y(1.7)]]]) R.cizgi(YOL.sp([a, [(a[0] + b[0]) / 2 - s * .25, (a[1] + b[1]) / 2], b], false, .8), Math.max(1.5, s * .025), .3, .45);
  if (iskele) R.ton(YOL.poly([[X(2.05), Y(.55)], [iskele[0], iskele[1] - 8], [iskele[0], iskele[1] + 8], [X(2.05), Y(.55) + 16]]), .4, 1, { kw: 3 });   // iskele tahtası rıhtımda: binen yok
  // güverte feneri (direğin dibinde): küçük sıcak nokta + yumuşak ışık
  N_boya(R, g => { const fx = X(.35), fy = Y(.78); let gr = g.createRadialGradient(fx, fy, 2, fx, fy, s * 1.5); gr.addColorStop(0, 'rgba(255,214,130,.55)'); gr.addColorStop(1, 'rgba(255,180,90,0)'); g.fillStyle = gr; g.fillRect(fx - s * 2, fy - s * 2, s * 4, s * 4);
    g.fillStyle = 'rgb(255,236,180)'; g.beginPath(); g.ellipse(fx, fy, s * .09, s * .13, 0, 0, TAU); g.fill(); });
}
function kapakN1(R, st) { const o = N1_LV, yu = lvXY(o, 0, 330)[1], ys = lvXY(o, 0, 410)[1];   // yu: surların tepesi, ys: kıyı çizgisi
  if (!levha(R, st, 'liman', o)) { R.kat(0, 1, 0); R.tonGrad(YOL.rect(-200, -200, 2400, 1500), .2, .44, 0, 1080); }
  R.kat(1, 1, 0); N_boya(R, g => {
    g.fillStyle = 'rgba(13,11,12,.74)'; g.fillRect(-200, -200, 2400, 1500);   // gece: levha bastırılır (sakin koyu zemin)
    let gr = g.createLinearGradient(0, yu - 120, 0, yu + 40); gr.addColorStop(0, 'rgba(226,120,44,0)'); gr.addColorStop(.8, 'rgba(226,120,44,.34)'); gr.addColorStop(1, 'rgba(226,120,44,0)');   // uzak şehir: surların ardında kısık kor (alev dili yok)
    g.fillStyle = gr; g.fillRect(-200, yu - 120, 1500, 160);
    gr = g.createLinearGradient(900, 0, 1300, 0); gr.addColorStop(0, 'rgba(13,11,12,0)'); gr.addColorStop(1, 'rgba(13,11,12,.9)'); g.fillStyle = gr; g.fillRect(900, yu - 130, 1200, 180);   // kor sağa doğru söner (odak gemide)
    for (let i = 0; i < 7; i++) { g.fillStyle = `rgba(214,120,52,${.2 - i * .022})`; g.beginPath(); g.ellipse(360 + Math.sin(i * 1.7) * 150, ys + 26 + i * 20, 240 - i * 22, 2.6, 0, 0, TAU); g.fill(); }   // korun sudaki soluk izi
  });
  N_gemi(R, 1400, 800, 122, [1790, 905]);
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
  // tek ince kor çizgisi: sol altta ufuk (bina yok, alev yok)
  const y = 868; let gr = ctx.createLinearGradient(0, 0, 1180, 0); gr.addColorStop(0, 'rgba(238,140,52,.0)'); gr.addColorStop(.12, 'rgba(238,140,52,.9)'); gr.addColorStop(.75, 'rgba(238,140,52,.75)'); gr.addColorStop(1, 'rgba(238,140,52,0)');
  ctx.fillStyle = gr; ctx.fillRect(0, y, 1180, 5);
  gr = ctx.createLinearGradient(0, y - 70, 0, y); gr.addColorStop(0, 'rgba(226,120,44,0)'); gr.addColorStop(1, 'rgba(226,120,44,.22)'); ctx.fillStyle = gr; ctx.globalAlpha = 1; ctx.fillRect(120, y - 70, 900, 70);
  ctx.fillStyle = 'rgba(8,6,7,.55)'; ctx.fillRect(0, y + 5, 1920, 1080 - y);
  // yüz: 1920 tabanında büyük, sağda; kâğıt kolaj gölgesi
  const k = 1.5 * 1.18, w = im.width * k, h = im.height * k, x = 1090, yy = -52;
  ctx.shadowColor = 'rgba(0,0,0,.7)'; ctx.shadowBlur = 40; ctx.shadowOffsetX = -14; ctx.shadowOffsetY = 12; ctx.drawImage(im, x, yy, w, h);
  ctx.restore(); }

// ── N3 ──
function kapakN3(R, st) { const t = 2;
  R.havuz(1330, 560, 700, { kar: .9, isi: .2, renk: '255,206,150', kat: 2 });
  R.kat(0, 1, 0); R.tonGrad(YOL.rect(-200, -200, 2400, 1500), .2, .3, 0, 1080); R.ton(YOL.rect(-200, 1000, 2400, 300), .16, 1, { kenar: false });
  R.kat(1, 1, 0); N_boya(R, g => { g.fillStyle = 'rgba(14,11,13,.45)'; g.fillRect(-200, -200, 2400, 1500); });
  const x = 1420, y = 1010, s = 1.55, oy = 690;
  R.kat(3, 1, .8); BIZANS.taht(R, x, y, s, oy, 1);
  // mor manto: arkalığın sağ köşesinden çapraz atılmış, oturağa ve yere dökülüyor (içinde beden yok: arkalığın sol üst köşesi ve düz tepesi açıkta)
  R.kat(4, 1, .9);
  const M = YOL.sp([[1300, 250], [1420, 215], [1530, 262], [1552, 420], [1560, 600], [1640, 700], [1700, 820], [1760, 960], [1730, 1040], [1560, 1050], [1440, 1010], [1330, 900], [1270, 760], [1240, 690], [1262, 560], [1250, 400]], true, .75);
  R.dolgu(M, g => { const gr = g.createLinearGradient(1240, 0, 1760, 0); gr.addColorStop(0, 'rgb(104,46,128)'); gr.addColorStop(.45, 'rgb(142,70,172)'); gr.addColorStop(1, 'rgb(112,50,138)'); return gr; });
  for (const p of [[[1340, 270], [1320, 480], [1300, 690]], [[1440, 250], [1430, 470], [1420, 700], [1500, 1000]], [[1510, 300], [1520, 520], [1600, 760], [1680, 1010]], [[1290, 720], [1380, 880], [1470, 990]]]) R.cizgi(YOL.sp(p, false, .8), 5, .1, .5);   // kıvrımlar
  R.cizgi(YOL.sp([[1250, 400], [1262, 560], [1240, 690], [1270, 760], [1330, 900], [1440, 1010], [1560, 1050], [1730, 1040]], false, .75), 13, .78, .9);   // etek şeridi (okre)
  // diadem: mantonun üstünde, oturakta (küçük okre bant, üç taş)
  N_boya(R, g => { g.fillStyle = 'rgb(214,170,96)'; g.beginPath(); g.ellipse(1400, 672, 78, 24, -.06, 0, TAU); g.fill(); g.fillStyle = 'rgb(88,40,110)'; g.beginPath(); g.ellipse(1400, 668, 60, 13, -.06, 0, TAU); g.fill();
    g.fillStyle = 'rgb(240,226,196)'; for (const dx of [-52, 0, 52]) { g.beginPath(); g.arc(1400 + dx, 686 - Math.abs(dx) * .08, 9, 0, TAU); g.fill(); } });
  R.kat(6, 0, 0); N_boya(R, g => { const gr = g.createRadialGradient(380, 140, 60, 380, 140, 1000); gr.addColorStop(0, 'rgba(10,8,9,.6)'); gr.addColorStop(.6, 'rgba(10,8,9,.3)'); gr.addColorStop(1, 'rgba(10,8,9,0)'); g.fillStyle = gr; g.fillRect(-100, -100, 2200, 1300); });
}

// ── yazı: iki satır, sol üst; [sözcük, renk] ──
function N_yazi(ctx, satirlar, px = 330, golge = .6) { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.font = `400 ${px}px "Bebas Neue"`; ctx.textBaseline = 'alphabetic'; ctx.letterSpacing = '6px';
  const cap = px * .7, ara = px * .98; let y = 70 + cap; const x = 78;
  for (const [s, renk] of satirlar) { ctx.shadowColor = `rgba(0,0,0,${golge})`; ctx.shadowBlur = 26; ctx.fillStyle = renk || FILDISI; ctx.fillText(s, x, y); y += ara; }
  ctx.restore(); }

const KAPAK_N = {
  N1: { ciz: kapakN1, yazi: [['GEMİ', N_KEHRIBAR], ['HAZIRDI', null]] },
  N2: { ciz: kapakN2, son: N2_son, yazi: [['HAYIR', N_ALTIN], ['DEDİ', null]] },
  N2b: { ciz: kapakN2, son: N2_son, yazi: [['KAÇMADI', null]], px: 300 },
  N3: { ciz: kapakN3, yazi: [['KEFENİ', N_MOR], ['SEÇTİ', null]] } };
(async () => {
  while (!window.READY) await new Promise(r => setTimeout(r, 50));
  await KOLAJ.gorselYukle('n_yuz', 'yeni/yuz.png');
  window.kapakN = (ad, yazili = true) => { const K = KAPAK_N[ad]; window.KAM_SABIT = { x: 960, y: 540, z: 1, r: 0 }; SHOTS.length = 0; plan('KAPAK_' + ad, 0, 'orta', K.ciz); window.DUR = 10;
    const c = window.renderAt(1), ctx = c.getContext('2d'); if (K.son) K.son(ctx); if (yazili) N_yazi(ctx, K.yazi, K.px || 330, K.golge ?? .6); return c.toDataURL('image/png'); };
  window.READY_N = true;
})();
