// Theodora kapakları (13 Aralık). Filmin kitaplıklarıyla (motor_kolaj, BIZANS seti, theo(), just(), pencere(), G_pencere, GEMI) kendi planı.
// Kapak sistemi: yazı solda ve üstte, figür sağda; Bebas Neue fildişi #F3EAD7; tek vurgu sözcüğü Theodora'nın morunda; sağ alt (x 1440-1874, y 829-1034) boş.
// window.kapak('A'|'B', yazili) → 1920×1080 dataURL (PNG).
'use strict';
const FILDISI = '#F3EAD7';
const MOR_YAZI = 'rgb(176,108,206)';   // VURGU'nun (124,58,150) koyu zeminde okunan açık tonu: aynı renk tonu, daha yüksek değer

// ── A "SÖZ ONDA" (v2, Neon + merkez): tek net Jüstinyen tahtta, başı Theodora'ya dönük, kenar ışıklı koyu dolu siluet; pencerede kehribar yangın;
//    Theodora'nın başı mermer panonun önünde (ışıklı kemerin içinde değil: ikon nişi okunmasın) ──
function kapakA(R, st) { const t = 3.2;
  R.havuz(1180, 520, 620, { kar: .86, isi: .22, renk: '255,214,160', kat: 3, parla: { x: 1330, y: 560, r: 120, a: .35 } });
  R.kenarIsik({ katlar: [3, 4], d: 7, r: 1300, a: 1, x: 1500, y: 420 });
  R.kat(0, .6, 0); BIZANS.oda(R, t, { zy: 1010, tohum: 9 });
  // pencere (sağda, başın ekseninde değil): sıcak gök + kehribar yangın; alt kenarı rozet bölgesinin üstünde biter
  const x0 = 1330, y0 = 110, x1 = 1800, y1 = 800, w = x1 - x0, h = y1 - y0, zy = y0 + h * .62;
  const kl = YOL.P(q => { q.moveTo(x0, y1); q.lineTo(x0, y0 + w / 2); q.arc(x0 + w / 2, y0 + w / 2, w / 2, Math.PI, 0); q.lineTo(x1, y1); q.closePath(); });
  R.kat(1, .6, 0); R.klipYol(kl);
  R.dolgu(YOL.rect(x0 - 40, y0 - 40, w + 80, h + 80), g => { const gr = g.createLinearGradient(0, y0, 0, zy); gr.addColorStop(0, 'rgb(150,136,116)'); gr.addColorStop(.55, 'rgb(198,170,128)'); gr.addColorStop(.85, 'rgb(220,160,92)'); gr.addColorStop(1, 'rgb(232,150,66)'); return gr; });   // dumanlı gök, ufukta kehribar (kırmızı yok); üst açık: ocak gibi okunmasın
  BIZ.duman(R, x0 + w * .7, zy - h * .02, .3, t, 8);
  for (const [a, b, hh, tt] of [[x0 + w * .05, x0 + w * .38, h * .07, 4], [x0 + w * .58, x0 + w * .88, h * .06, 5]]) yanginY(R, a, b, zy - h * .12, hh, t, tt, .7, false);   // alevler çatıların üstünde, uzakta (çatı hattının altında ocak gibi okunuyordu)
  { const r = rng(3); R.koyu(YOL.P(q => { q.moveTo(x0 - 60, zy + h * .1); let x = x0 - 60; while (x < x1 + 60) { const bw = w * (.08 + r() * .12), bh = h * (.04 + r() * .1); q.lineTo(x, zy - bh); if (r() < .5) q.lineTo(x + bw * .5, zy - bh - bw * .12); q.lineTo(x + bw, zy - bh); x += bw; } q.lineTo(x1 + 60, zy + h * .1); q.closePath(); }), { pay: 2, payA: .3 }); }   // düz ve kırma çatılar, kubbe yok
  R.tonGrad(YOL.rect(x0 - 50, zy + h * .08, w + 100, h), .36, .3, zy, y1);
  R.klipBitir(); R.cizgi(kl, 18, .3, 1); R.ton(YOL.rect(x0 - 30, y1, w + 60, 24), .3, 1, { kw: 3 });   // pervaz eşiği
  // sütun solda (başın tam üstünde dikilen sütun küçük boyda uzun başlık okunuyordu); baş mermer panonun önünde
  R.kat(2, .85, .5); BIZANS.sutun(R, 930, 1020, 60, 130);
  // taht ve Jüstinyen: tek, net, dolu koyu siluet, başı ona dönük; arkasında sıcak duvar ışığı (siluet zeminden ayrılsın)
  { const g = R.g(); g.save(); const gr = g.createRadialGradient(560, 760, 20, 560, 760, 330); gr.addColorStop(0, 'rgba(236,196,140,.55)'); gr.addColorStop(1, 'rgba(236,196,140,0)'); g.fillStyle = gr; g.fillRect(200, 420, 720, 660); g.restore(); R.ton(YOL.rect(0, 0, 1, 1), .5, 0); }
  const JS = 470, oy = 1010 - .3 * JS * KISI.yt('boyK', JUST.yas) + 10; BIZANS.taht(R, 560, 1040, .9, oy, 1);
  R.kat(3, .9, .8); D_just(R, { x: 560, y: 1010, boy: JS, f: 1, poz: 'otur', basEgim: -.08 }, { isik: .5 });
  // Theodora: diz üstü, odaya (Jüstinyen'e) dönük; yüz yok
  R.kat(4, 1, .9); theo(R, { x: 1215, y: 1520, boy: 1260, f: -1, basEgim: .03, ruzgar: .12 }, 1, true);
}

// ── B "O KALDI." (v2, yeni vaat: BEDEL). Hipodrom tepeden, kum izlerle dolu (P104 sonu: KAGIT.yat + H_cukur, kan ve yığın yok); dikilitaş kadraj dışında.
//    Sağ üstte saray duvarı kâğıdı ve ışıklı pencerede küçük, mor Theodora: karedeki tek renkli nesne ──
const KAM_B = { x: 1240, y: 650, z: 1.75, r: 0 };
function kapakB(R, st) { const t = 2;
  R.havuz(1180, 620, 300, { kar: .9, isi: .04, renk: '255,226,186', kat: 4 });
  R.kenarIsik({ katlar: [2, 4, 6], d: 3, r: 1400, a: .6, x: 300, y: -300 });
  HIPO.tepe(R, t, { tribun: 'yok', p1: true });   // tribün boş (dolu tribün baş sırası küçük boyda canlı seyirci okunuyordu)
  H_KUM.forEach(K => { KAGIT.yat(R, K.paths, K.taban, 1, { izKat: 1, ustKat: 4, vIz: .5, izCizgi: .2 }); R.kat(1, 1, 0); H_cukur(R, K.paths, 1, .5, 3); });   // iz filmdekinden bir kademe koyu: küçük boyda açık lekeler bulut ya da koyun okunmasın, çöküntü okunsun
  // saray duvarı (ekrana sabit kâğıt, sağ üst; yırtık alt kenar) + dikdörtgen pencere (kemer yok: hale okunmasın)
  R.kat(5, 0, .9); const r = rng(77), alt = []; for (let x = 1920; x >= 1330; x -= 30) alt.push([x, 560 + (r() - .5) * 16 - (1920 - x) * .05]);
  R.ton(YOL.poly([[1360, -20], [1940, -20], [1940, 560], ...alt, [1330, 520]]), .16, 1, { kw: 4 });
  const wx0 = 1520, wy0 = 120, wx1 = 1800, wy1 = 470;
  R.dolgu(YOL.rect(wx0, wy0, wx1 - wx0, wy1 - wy0), g => { const gr = g.createRadialGradient(1700, 230, 20, 1700, 260, 300); gr.addColorStop(0, 'rgb(250,232,196)'); gr.addColorStop(1, 'rgb(196,150,100)'); return gr; });   // içerinin kandil ışığı: karenin en parlak yeri
  R.kat(6, 0, .9); R.klipYol(YOL.rect(wx0, wy0, wx1 - wx0, wy1 - wy0)); theo(R, { x: 1600, y: 820, boy: 560, f: -1, basEgim: .1, ruzgar: .05 }, 1, true); R.klipBitir();   // pencerede bel üstü, sola (kuma) bakar; baş pencerenin ortasında değil
  R.ton(YOL.rect(wx0 - 26, wy1 - 6, wx1 - wx0 + 52, 30), .24, 1, { kw: 3 }); R.cizgi(YOL.rect(wx0, wy0, wx1 - wx0, wy1 - wy0), 16, .22, 1);   // pervaz ve eşik
  // yazı alanı (sol üst) kararır: fildişi ve mor kum üstünde değil gölgede okunsun
  R.kat(5, 0, 0); { const g = R.g(); g.save(); const gr = g.createLinearGradient(0, 0, 0, 470); gr.addColorStop(0, 'rgba(16,11,8,.82)'); gr.addColorStop(.7, 'rgba(16,11,8,.6)'); gr.addColorStop(1, 'rgba(16,11,8,0)'); g.fillStyle = gr; g.fillRect(0, 0, 1360, 470); g.restore(); R.ton(YOL.rect(0, 0, 1, 1), .5, 0); }
}

// ── yazı: iki satır, sol üst; vurgu sözcüğü mor ──
function yazi(ctx, satirlar, px = 330, tek = false) {   // tek: bütün sözcükler aynı satırda
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.font = `400 ${px}px "Bebas Neue"`; ctx.textBaseline = 'alphabetic'; ctx.letterSpacing = '6px';
  const cap = px * .7, ara = px * .98; let y = 70 + cap, x = 78;
  for (const [s, vurgu] of satirlar) { const S = trBuyuk(s);
    ctx.shadowColor = 'rgba(0,0,0,.65)'; ctx.shadowBlur = 26; ctx.fillStyle = vurgu ? MOR_YAZI : FILDISI; ctx.fillText(S, x, y);
    if (tek) x += ctx.measureText(S + ' ').width; else y += ara; }
  ctx.restore(); }

const KAPAK = { A: { ciz: kapakA, yazi: [['SÖZ', false], ['ONDA', true]] }, B: { ciz: kapakB, kam: KAM_B, yazi: [['O', false], ['KALDI.', true]], tek: true } };
(async () => {
  const cv = document.getElementById('c'); kurCekim(cv);
  for (const f of ['400 40px "Bebas Neue"', 'italic 600 40px "Cormorant Garamond"', '600 40px "Cormorant Garamond"']) await document.fonts.load(f, 'AaĞğİıŞşÖöÜüÇç');
  const V = '../../gorsel/varlik/'; window.GORSEL = { gok: V + 'gok_gravur.jpg', harita: V + 'harita_yunanistan.jpg', yazi: V + 'yazi_ornegi.jpg', mozaik: V + 'mozaik_zemin.jpg', tas: V + 'mozaik_tas_altin.jpg' };
  await Promise.all(Object.entries(window.GORSEL).map(([k, v]) => KOLAJ.gorselYukle(k, v)));
    window.kapak = (ad, yazili = true) => { const K = KAPAK[ad]; window.KAM_SABIT = K.kam || { x: 960, y: 540, z: 1, r: 0 }; SHOTS.length = 0; plan('KAPAK_' + ad, 0, 'orta', K.ciz); window.DUR = 10;
    const c = window.renderAt(1); if (yazili) yazi(c.getContext('2d'), K.yazi, K.px || 330, K.tek); return c.toDataURL('image/png'); };
  window.READY = true;
})();
