// Theodora kapakları (13 Aralık). Filmin kitaplıklarıyla (motor_kolaj, BIZANS seti, theo(), just(), pencere(), G_pencere, GEMI) kendi planı.
// Kapak sistemi: yazı solda ve üstte, figür sağda; Bebas Neue fildişi #F3EAD7; tek vurgu sözcüğü Theodora'nın morunda; sağ alt (x 1440-1874, y 829-1034) boş.
// window.kapak('A'|'B', yazili) → 1920×1080 dataURL (PNG).
'use strict';
const FILDISI = '#F3EAD7';
const MOR_YAZI = 'rgb(176,108,206)';   // VURGU'nun (124,58,150) koyu zeminde okunan açık tonu: aynı renk tonu, daha yüksek değer

// ── A "SÖZ ONDA": konsey odası; sağda ¾ duruşta Theodora (mor tam değer, diadem), arkasında pencerede solmuş yanan şehir; solda derinde tahtta Jüstinyen ve iki danışman ona dönük ──
function kapakA(R, st) { const t = 3.2;
  R.havuz(1370, 470, 760, { kar: .82, isi: .2, renk: '255,222,170', kat: 2, parla: { x: 1395, y: 560, r: 150, a: .5 } });
  R.kenarIsik({ katlar: [3], d: 6, r: 1100, a: 1, x: 1520, y: 330 });
  R.kat(0, .6, 0); BIZANS.oda(R, t, { zy: 1010, tohum: 9 });
  pencere(R, t, 1170, 150, 1690, 1010, { kat: 1, p: .6, atesA: .42, duman: true, dumanX: .2 });
  R.kat(2, .85, .5); BIZANS.sutun(R, 1110, 1020, 120, 120); BIZANS.sutun(R, 1760, 1020, 120, 120);
  // derinde: taht + Jüstinyen (küçük, koyu; tablion yanda), iki danışman başları ona dönük
  const JS = 300, oy = 1000 - .3 * JS * KISI.yt('boyK', JUST.yas) + 10; BIZANS.taht(R, 330, 1030, .6, oy, 1);
  R.kat(3, .85, .7); just(R, { x: 330, y: 1000, boy: JS, f: 1, poz: 'otur', basEgim: -.06 }, .2);
  for (const [x, i] of [[560, 0], [770, 1]]) R.kisi({ ...DAN, yas: .6 + i * .15, x, y: 1030, boy: 330 - i * 14, f: 1, basEgim: .05, golge: false });
  // Theodora: diz üstü, kare yüksekliğinin ~3/4'ü, sola (odaya) dönük ¾ siluet; yüz yok
  R.kat(4, 1, .9); theo(R, { x: 1400, y: 1520, boy: 1260, f: -1, basEgim: .03, ruzgar: .12 }, 1, true);
}

// ── B "KAÇIŞ HAZIR": büyük pencere; limanda iskelesi inmiş gemi, ufukta duman ve sıcak gri yangın; sağda mor mantolu sırt silueti pencereye bakıyor ──
function kapakB(R, st) { const t = 2.4;
  R.havuz(1080, 600, 820, { kar: .8, isi: .22, renk: '255,214,160', kat: 2, parla: { x: 1210, y: 690, r: 120, a: .55 } });
  R.kenarIsik({ katlar: [3], d: 6, r: 1000, a: 1, x: 1000, y: 520 });
  R.kat(0, .6, 0); BIZANS.oda(R, t, { zy: 1120, tohum: 4 });
  const x0 = 700, y0 = 90, x1 = 1460, y1 = 1100, w = x1 - x0, h = y1 - y0;
  G_pencere(R, t, x0, y0, x1, y1, { kat: 1, p: .55, gemi: false, duman: true, dumanX: .3, atesA: .4, gIsik: .55, pervaz: 22 });
  // pencerenin içinde: limanda iskelesi inmiş öndeki gemi + arkada iki gemi (yelkenler sarılı)
  const kl = YOL.P(q => { q.moveTo(x0, y1); q.lineTo(x0, y0 + w / 2); q.arc(x0 + w / 2, y0 + w / 2, w / 2, Math.PI, 0); q.lineTo(x1, y1); q.closePath(); });
  const zy = y0 + h * .62;
  R.kat(2, .6, 0); R.klipYol(kl);
  GEMI.ciz(R, x0 + w * .2, zy + h * .12, 70, t, { f: 1, pay: 2 }); GEMI.ciz(R, x0 + w * .5, zy + h * .14, 80, t, { f: 1, pay: 2 });
  R.ton(YOL.poly([[x0 + w * .5, zy + h * .34], [x1 + 40, zy + h * .3], [x1 + 40, y1 + 40], [x0 + w * .42, y1 + 40]]), .3, 1, { kw: 4 });   // taş rıhtım (sağ alt)
  GEMI.ciz(R, x0 + w * .3, zy + h * .31, 150, t, { f: 1, pay: 2, iskele: 1, iskeleX: 140, iskeleL: 240 });
  R.klipBitir(); R.cizgi(kl, 22, .3, 1);
  // Theodora sırttan: mor manto, diadem bandı; baş pencereye (sola) dönük
  R.kat(4, 1, .9); theo(R, { x: 1500, y: 1560, boy: 1240, f: -1, basEgim: .02, ruzgar: .1 }, 1, true);
}

// ── yazı: iki satır, sol üst; vurgu sözcüğü mor ──
function yazi(ctx, satirlar, px = 330) {
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.font = `400 ${px}px "Bebas Neue"`; ctx.textBaseline = 'alphabetic'; ctx.letterSpacing = '6px';
  const cap = px * .7, ara = px * .86; let y = 70 + cap;
  for (const [s, vurgu] of satirlar) { const S = trBuyuk(s);
    ctx.shadowColor = 'rgba(0,0,0,.65)'; ctx.shadowBlur = 26; ctx.fillStyle = vurgu ? MOR_YAZI : FILDISI; ctx.fillText(S, 78, y); y += ara; }
  ctx.restore(); }

const KAPAK = { A: { ciz: kapakA, yazi: [['SÖZ', false], ['ONDA', true]] }, B: { ciz: kapakB, yazi: [['KAÇIŞ', false], ['HAZIR', true]] } };
(async () => {
  const cv = document.getElementById('c'); kurCekim(cv);
  for (const f of ['400 40px "Bebas Neue"', 'italic 600 40px "Cormorant Garamond"', '600 40px "Cormorant Garamond"']) await document.fonts.load(f, 'AaĞğİıŞşÖöÜüÇç');
  const V = '../../gorsel/varlik/'; window.GORSEL = { gok: V + 'gok_gravur.jpg', harita: V + 'harita_yunanistan.jpg', yazi: V + 'yazi_ornegi.jpg', mozaik: V + 'mozaik_zemin.jpg', tas: V + 'mozaik_tas_altin.jpg' };
  await Promise.all(Object.entries(window.GORSEL).map(([k, v]) => KOLAJ.gorselYukle(k, v)));
  window.KAM_SABIT = { x: 960, y: 540, z: 1, r: 0 };
  window.kapak = (ad, yazili = true) => { const K = KAPAK[ad]; SHOTS.length = 0; plan('KAPAK_' + ad, 0, 'orta', K.ciz); window.DUR = 10;
    const c = window.renderAt(1); if (yazili) yazi(c.getContext('2d'), K.yazi); return c.toDataURL('image/png'); };
  window.READY = true;
})();
