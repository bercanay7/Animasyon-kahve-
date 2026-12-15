// Theodora kapakları (13 Aralık). Filmin kitaplıklarıyla (motor_kolaj, BIZANS seti, theo(), just(), pencere(), G_pencere, GEMI) kendi planı.
// Kapak sistemi: yazı solda ve üstte, figür sağda; Bebas Neue fildişi #F3EAD7; tek vurgu sözcüğü Theodora'nın morunda; sağ alt (x 1440-1874, y 829-1034) boş.
// window.kapak('A'|'B', yazili) → 1920×1080 dataURL (PNG).
'use strict';
const FILDISI = '#F3EAD7';
const MOR_YAZI = 'rgb(176,108,206)';   // VURGU'nun (124,58,150) koyu zeminde okunan açık tonu: aynı renk tonu, daha yüksek değer

// ── Banana levhası (merkez, 15 Aralık): A'da oda.jpg yalnız duvar olarak. Levhanın sütun-pencere-perde düzeni kapağın penceresiyle çakışır ve sütun
//    başın arkasına düşer; bu yüzden levhanın sütunsuz sol duvar parçası (iki pano, u 95-501) yatayda döşenir: friz, mermer panolar, duvar dibi.
//    Ölçek 1,5 (x2 tabanında etkin 0,75); duvar dibi (v 690) zy 1010'da. ?levha=0: eski oda ──
const A_LV = { s: 1.5, x0: -40, y: 1010 - 690 * 1.5, u0: 95, u1: 501 };
function lvDuvar(R) { const im = LEVHA_ACIK && KOLAJ.GOR.lv_oda; if (!im) return false; const f = im.width / 1344, o = A_LV, tw = (o.u1 - o.u0) * o.s;
  R.kat(0, .6, 0); for (let x = o.x0; x < 1960; x += tw) R.resim('lv_oda', [o.u0 * f, 0, (o.u1 - o.u0) * f, 756 * f], YOL.rect(x, o.y, tw + 1, 756 * o.s), [x, o.y, tw + 1, 756 * o.s]);
  R.ton(YOL.rect(-200, o.y + 756 * o.s - 2, 2400, 400), .46, 1, { kenar: false });   // levhanın altında kalan döşeme
  return true; }

// ── A "SÖZ ONDA" (v2, Neon + merkez): tek net Jüstinyen tahtta, başı Theodora'ya dönük, kenar ışıklı koyu dolu siluet; pencerede kehribar yangın;
//    Theodora'nın başı mermer panonun önünde (ışıklı kemerin içinde değil: ikon nişi okunmasın) ──
function kapakA(R, st) { const t = 3.2;
  R.havuz(1180, 520, 620, { kar: .86, isi: .22, renk: '255,214,160', kat: 2,   /* kat 2: taht ve Jüstinyen (kat 3) havuzla kararmaz */ parla: { x: 1330, y: 560, r: 120, a: .35 } });
  R.kenarIsik({ katlar: [3, 4], d: 7, r: 1300, a: 1, x: 1500, y: 420 });
  if (!lvDuvar(R)) { R.kat(0, .6, 0); BIZANS.oda(R, t, { zy: 1010, tohum: 9 }); }   // levha: oda.jpg yalnız duvar ve doku (sütunsuz pano dizisi); pencere, sütun ve ışık kapağın kendisi
  // pencere (sağda, başın ekseninde değil): sıcak gök + kehribar yangın; alt kenarı rozet bölgesinin üstünde biter
  const x0 = 1330, y0 = 110, x1 = 1800, y1 = 800, w = x1 - x0, h = y1 - y0, zy = y0 + h * .62;
  const kl = YOL.P(q => { q.moveTo(x0, y1); q.lineTo(x0, y0 + w / 2); q.arc(x0 + w / 2, y0 + w / 2, w / 2, Math.PI, 0); q.lineTo(x1, y1); q.closePath(); });
  R.kat(1, .6, 0); R.klipYol(kl);
  R.dolgu(YOL.rect(x0 - 40, y0 - 40, w + 80, h + 80), g => { const gr = g.createLinearGradient(0, y0, 0, zy); gr.addColorStop(0, 'rgb(150,136,116)'); gr.addColorStop(.55, 'rgb(198,170,128)'); gr.addColorStop(.85, 'rgb(220,160,92)'); gr.addColorStop(1, 'rgb(232,150,66)'); return gr; });   // dumanlı gök, ufukta kehribar (kırmızı yok); üst açık: ocak gibi okunmasın
  { const g = R.g(); g.save(); const gr = g.createLinearGradient(0, zy - h * .3, 0, zy); gr.addColorStop(0, 'rgba(255,150,50,0)'); gr.addColorStop(.6, 'rgba(255,146,46,.45)'); gr.addColorStop(1, 'rgba(255,138,40,.8)'); g.fillStyle = gr; g.fillRect(x0 - 40, zy - h * .3, w + 80, h * .3 + 4); g.restore(); R.ton(YOL.rect(0, 0, 1, 1), .5, 0); }   // v3: ufkun üstünde turuncu yangın parıltısı (alev dili yok, kırmızı yok)
  BIZ.duman(R, x0 + w * .7, zy - h * .02, .45, t, 8); BIZ.duman(R, x0 + w * .3, zy - h * .02, .35, t, 9); BIZ.duman(R, x0 + w * .5, zy - h * .08, .3, t, 10);   // v3: duman yoğun
  { const r = rng(3); R.koyu(YOL.P(q => { q.moveTo(x0 - 60, zy + h * .1); let x = x0 - 60; while (x < x1 + 60) { const bw = w * (.08 + r() * .12), bh = h * (.04 + r() * .1); q.lineTo(x, zy - bh); if (r() < .5) q.lineTo(x + bw * .5, zy - bh - bw * .12); q.lineTo(x + bw, zy - bh); x += bw; } q.lineTo(x1 + 60, zy + h * .1); q.closePath(); }), { pay: 2, payA: .3 }); }   // düz ve kırma çatılar, kubbe yok
  R.tonGrad(YOL.rect(x0 - 50, zy + h * .08, w + 100, h), .36, .3, zy, y1);
  R.klipBitir(); R.cizgi(kl, 18, .3, 1); R.ton(YOL.rect(x0 - 30, y1, w + 60, 24), .3, 1, { kw: 3 });   // pervaz eşiği
  // sütun solda (başın tam üstünde dikilen sütun küçük boyda uzun başlık okunuyordu); baş mermer panonun önünde
  R.kat(2, .85, .5); BIZANS.sutun(R, 930, 1020, 60, 130);
  // taht ve Jüstinyen: tek, net, dolu koyu siluet, başı ona dönük; arkasında sıcak duvar ışığı (siluet zeminden ayrılsın)
  { const g = R.g(); g.save(); const gr = g.createRadialGradient(560, 760, 20, 560, 760, 330); gr.addColorStop(0, 'rgba(240,206,156,.8)'); gr.addColorStop(.6, 'rgba(236,196,140,.4)'); gr.addColorStop(1, 'rgba(236,196,140,0)'); g.fillStyle = gr; g.fillRect(140, 380, 840, 700);   /* v3: duvar yarım ton açık (Jüstinyen 120 px'te eriyordu) */ g.restore(); R.ton(YOL.rect(0, 0, 1, 1), .5, 0); }
  const JS = 470, oy = 1010 - .3 * JS * KISI.yt('boyK', JUST.yas) + 10; R.kat(3, .9, .8); BIZANS.taht(R, 560, 1040, .9, oy, 1);   // taht da kat 3'te: arkalık ve kolçak kararmadan seçilsin
  D_just(R, { x: 560, y: 1010, boy: JS, f: 1, poz: 'otur', basEgim: -.08 }, { isik: .5 });
  // Theodora: diz üstü, odaya (Jüstinyen'e) dönük; yüz yok
  R.kat(4, 1, .9); theo(R, { x: 1215, y: 1520, boy: 1260, f: -1, basEgim: .03, ruzgar: .12 }, 1, true);
}

// ── B "SARAY / KALDI" (v4; v3: "O KALDI", yeni vaat: BEDEL). Hipodrom tepeden, ıssız kum; dik küme yok (cemaat okunuyordu): yere yatmış beden biçiminde, alçak ve geniş
//    az sayıda büyük iz (KISI siluetinin yatırılmış boşluğu, H_cukur çöküntüsü; farklı açılarda, sıra yok). Kan ve yığın yok; dikilitaş kadraj dışında.
//    Sağ üstte saray duvarı, büyük dikdörtgen pencere (kemer yok); içinde mor mantolu Theodora profilde, başı aşağıda: bakışı izlere düşer. Mor tek renk ──
const KAM_B = { x: 1240, y: 650, z: 1.75, r: 0 };
// ekran → dünya (KAM_B): yerleşimi ekranda düşünmek için
const BW = (sx, sy) => [KAM_B.x + (sx - 960) / KAM_B.z, KAM_B.y + (sy - 540) / KAM_B.z];
function izYatan(R, sx, sy, L, aci, tohum) { const [x, y] = BW(sx, sy), boy = L / KAM_B.z;
  // v5 (merkez kararı b): filmin iz dili: koyu çöküntü, kontursuz, yumuşak kenar; dolgu kumun .82'si (.74 × .82 ≈ .61; H_IZV ile aynı aile).
  // Siluet 532 tuniği; yürüyüş adımı küçük: etek ucu hafif yarık, iki ayak ucu seçilir (kefen ya da kalıp okunmasın). Açık dolgu + kontur (v4) tebeşir/olay yeri okunuyordu
  const k = KISI.yap({ cins: 'e', yas: .5 + tohum * .06, donem: '532', x: 0, y: 0, boy, f: 1, poz: 'yuru', faz: .25, go: .55, ruzgar: 0 });
  const m = new DOMMatrix().translate(x, y).scale(1, .84).rotate(aci).rotate(-90).translate(0, boy / 2);
  const P = new Path2D(); for (const q of k.koyu.l) P.addPath(yolMat(q, m));
  const g = R.g(); R.ton(YOL.rect(0, 0, 1, 1), .5, 0); g.save();
  // kumun kendi tonunu .82'ye indirir (siyahı %18 örtme: sonuç = .82 × kum); motorun düz tonu dokulu kumdan açık çıkıyordu
  g.filter = 'blur(3px)'; g.save(); g.translate(0, -4); g.fillStyle = 'rgba(20,13,8,.12)'; g.fill(P); g.restore();   // üst kenarda yumuşak gölge payı (çöküntü derinliği)
  g.filter = 'blur(1.5px)'; g.fillStyle = 'rgba(20,13,8,.18)'; g.fill(P); g.restore(); }
function kapakB(R, st) { const t = 2;
  R.havuz(1180, 640, 360, { kar: .88, isi: .04, renk: '255,226,186', kat: 4 });
  R.kenarIsik({ katlar: [2, 4, 6], d: 3, r: 1400, a: .6, x: 300, y: -300 });
  if (typeof LV_tepe === 'function') LV_tepe(R, st, t, { tribun: 'yok', p1: true }); else HIPO.tepe(R, t, { tribun: 'yok', p1: true });   // tribün boş; levha: hipodrom.jpg (x2), ?levha=0 eski set
  R.kat(1, 1, 0); izYatan(R, 300, 800, 470, 6, 1); izYatan(R, 900, 690, 500, -12, 2); izYatan(R, 1100, 900, 440, 18, 3);   // birbirine değmez   // v4: büyütüldü   // üç iz, üç ayrı açı (sıra ya da saf değil)
  R.kat(5, 1, 0); HIPO.dumanPerde(R, t, 380, 760, .35, 21);   // şehrin yangınından arenaya düşen duman (P007a dili)
  // saray duvarı (ekrana sabit kâğıt, sağ üst; yırtık alt kenar) + büyük dikdörtgen pencere
  R.kat(5, 0, .9); const r = rng(77), alt = []; for (let x = 1920; x >= 1300; x -= 30) alt.push([x, 760 + (r() - .5) * 16 - (1920 - x) * .06]);
  R.ton(YOL.poly([[1330, -20], [1940, -20], [1940, 760], ...alt, [1300, 720]]), .16, 1, { kw: 4 });
  const wx0 = 1390, wy0 = 70, wx1 = 1850, wy1 = 640;
  // pencerenin içi: düz duvar değil, oda derinliği (sağ arkada kandil ışığı, solda vela gölgesi)
  R.dolgu(YOL.rect(wx0, wy0, wx1 - wx0, wy1 - wy0), g => { const gr = g.createRadialGradient(1760, 300, 30, 1700, 340, 520); gr.addColorStop(0, 'rgb(252,234,198)'); gr.addColorStop(.45, 'rgb(170,124,78)'); gr.addColorStop(1, 'rgb(52,36,26)'); return gr; });
  R.ton(YOL.sp([[wx1 - 90, wy0], [wx1 - 70, wy0 + 200], [wx1 - 100, wy0 + 400], [wx1 - 80, wy1], [wx1, wy1], [wx1, wy0]], true, .6), .2, 1, { kw: 2 });   // içte vela (sağ): oda derinliği, düz duvar okunmasın
  R.kat(6, 0, .9); R.klipYol(YOL.rect(wx0, wy0, wx1 - wx0, wy1 - wy0));
  theo(R, { x: 1660, y: 1240, boy: 1000, f: -1, egim: .22, basEgim: .6, ruzgar: .05 }, 1, true); R.klipBitir();   // profil, sola (arenaya), öne eğik, başı aşağıda
  R.ton(YOL.rect(wx0 - 30, wy1 - 8, wx1 - wx0 + 60, 36), .24, 1, { kw: 3 }); R.cizgi(YOL.rect(wx0, wy0, wx1 - wx0, wy1 - wy0), 18, .22, 1);   // pervaz ve eşik
  // yazı alanı (sol üst) kararır
  R.kat(5, 0, 0); { const g = R.g(); g.save(); const gr = g.createLinearGradient(0, 0, 0, 700); gr.addColorStop(0, 'rgba(16,11,8,.82)'); gr.addColorStop(.75, 'rgba(16,11,8,.55)'); gr.addColorStop(1, 'rgba(16,11,8,0)'); g.fillStyle = gr; g.fillRect(0, 0, 1300, 700); g.restore(); R.ton(YOL.rect(0, 0, 1, 1), .5, 0); }
}

// ── C "KAÇMADI" (merkez, 15 Aralık; önerilenlerde TO %1,58): karar vaadi, filmin ilk 5 saniyesi (yanan şehir + limanda bekleyen gemiler).
//    Liman levhası (x2) zemin; gemiler iskelede bekliyor (eğik seren, yelken sarılı); şehir surların ARKASINDA yanıyor (kehribar, kırmızı yok; tek sıcak odak);
//    sağda rıhtımda Theodora: mor mantolu koyu siluet, sırtı bize, gemilere değil yanan şehre dönük (yüz yok). Kaynak: Prokopios, Savaşlar I.24 (konseyde kaçışa karşı çıkar); tırnak yok ──
const C_LV = { p: 1, x: -60, y: 20, s: 1920 / 1344 };
function kapakC(R, st) { const t = 2.6, o = C_LV, yb = lvXY(o, 0, 345)[1];
  R.havuz(1380, 430, 760, { kar: .8, isi: .3, renk: '255,170,80', kat: 3 });
  R.kenarIsik({ katlar: [4], d: 7, r: 1200, a: 1, x: 1420, y: 380 });
  if (!levha(R, st, 'liman', o)) { R.kat(0, 1, 0); R.tonGrad(YOL.rect(-200, -200, 2400, 1500), .2, .44, 0, 1080); }
  // gök: üstte dumanla kararır, surların üstünde kehribar parıltı (sağda yoğun: figürün arkası)
  R.kat(1, 1, 0); { const g = R.g(); g.save(); let gr = g.createLinearGradient(0, 0, 0, yb); gr.addColorStop(0, 'rgba(18,12,8,.85)'); gr.addColorStop(.7, 'rgba(30,20,12,.35)'); gr.addColorStop(1, 'rgba(30,20,12,0)'); g.fillStyle = gr; g.fillRect(-100, -100, 2200, yb + 100);
    gr = g.createRadialGradient(1420, yb, 40, 1420, yb, 760); gr.addColorStop(0, 'rgba(255,160,60,.85)'); gr.addColorStop(.45, 'rgba(240,130,40,.45)'); gr.addColorStop(1, 'rgba(240,130,40,0)'); g.fillStyle = gr; g.fillRect(-100, -100, 2200, yb + 100); g.restore(); R.ton(YOL.rect(0, 0, 1, 1), .5, 0); }
  R.klipYol(YOL.rect(-200, -200, 2400, yb + 200));
  for (const [a, b, hh, tt] of [[980, 1340, 240, 2], [1300, 1720, 330, 3], [1680, 2000, 220, 5]]) yanginY(R, a, b, yb + 10, hh, t, tt);
  { const g = R.g(); g.save(); g.globalCompositeOperation = 'multiply'; g.fillStyle = 'rgb(255,168,84)'; g.fillRect(-200, -200, 2400, yb + 220); g.restore(); R.ton(YOL.rect(0, 0, 1, 1), .5, 0); }   // krem alev dilleri kehribara (kırmızı yok)
  BIZ.duman(R, 1150, yb, .55, t, 8); BIZ.duman(R, 1560, yb - 20, .7, t, 9); BIZ.duman(R, 1880, yb, .5, t, 10);
  R.klipBitir();
  // deniz ve rıhtım bir ton kararır (gece değil, dumanlı gündüz); yangının sudaki yansıması
  R.kat(2, 1, 0); R.ton(YOL.rect(-200, yb + 60, 2400, 900), .2, .35, { kenar: false }); for (let i = 0; i < 9; i++) okre(R, YOL.ell(1380 + Math.sin(i * 1.7) * 60, yb + 110 + i * 26 + i * i, Math.max(8, 110 - i * 9), 2.6), .8 - i * .07);
  // kaçış gemileri: iskeleye yanaşmış, yelken sarılı, iskele tahtası kıyıda (bekliyor)
  R.kat(3, 1, .6); GEMI.ciz(R, 200, 700, 44, t, { f: 1, pay: 2 }); GEMI.ciz(R, 420, 740, 44, t, { f: 1, pay: 2 }); GEMI.ciz(R, 640, 930, 72, t, { f: 1, pay: 2, iskele: 1, iskeleX: 250, iskeleL: 150 });   // seren uçları yazının altında kalır
  // Theodora: rıhtımda, sırtı bize, sağa (yanan şehre) dönük; tam değer manto, diadem
  R.kat(4, 1, .9); theo(R, { x: 1290, y: 1230, boy: 1080, f: 1, basEgim: -.04, ruzgar: .2 }, 1, true);   // ayaklar kadraj altında (tek odak: baş ve omuz yangının önünde)
  R.kat(6, 0, 0); { const g = R.g(); g.save(); const gr = g.createLinearGradient(0, 640, 0, 1080); gr.addColorStop(0, 'rgba(14,10,7,0)'); gr.addColorStop(1, 'rgba(14,10,7,.8)'); g.fillStyle = gr; g.fillRect(-100, 640, 2200, 460); g.restore(); R.ton(YOL.rect(0, 0, 1, 1), .5, 0); }   // alt kenar kararır (ikinci odak olmasın)
  // yazı alanı (sol üst) karanlık kalır
  R.kat(5, 0, 0); { const g = R.g(); g.save(); const gr = g.createRadialGradient(380, 120, 60, 380, 120, 980); gr.addColorStop(0, 'rgba(14,10,7,.72)'); gr.addColorStop(.6, 'rgba(14,10,7,.4)'); gr.addColorStop(1, 'rgba(14,10,7,0)'); g.fillStyle = gr; g.fillRect(-100, -100, 2200, 1300);   /* kenarsız: dikey dikiş okunmasın */ g.restore(); R.ton(YOL.rect(0, 0, 1, 1), .5, 0); }
}

// ── yazı: iki satır, sol üst; vurgu sözcüğü mor ──
function yazi(ctx, satirlar, px = 330, tek = false) {   // tek: bütün sözcükler aynı satırda
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.font = `400 ${px}px "Bebas Neue"`; ctx.textBaseline = 'alphabetic'; ctx.letterSpacing = '6px';
  const cap = px * .7, ara = px * .98; let y = 70 + cap, x = 78;
  for (const [s, vurgu] of satirlar) { const S = trBuyuk(s);
    ctx.shadowColor = 'rgba(0,0,0,.65)'; ctx.shadowBlur = 26; ctx.fillStyle = vurgu ? MOR_YAZI : FILDISI;
    ctx.fillText(S, x, y);
    if (tek) x += ctx.measureText(S + ' ').width; else y += ara; }
  ctx.restore(); }

const KAPAK = { A: { ciz: kapakA, yazi: [['SÖZ', false], ['ONDA', true]] }, B: { ciz: kapakB, kam: KAM_B, yazi: [['SARAY', false], ['KALDI', true]] },
  C: { ciz: kapakC, yazi: [['KAÇMADI', false]], px: 375 } };
(async () => {
  const cv = document.getElementById('c'); kurCekim(cv);
  for (const f of ['400 40px "Bebas Neue"', 'italic 600 40px "Cormorant Garamond"', '600 40px "Cormorant Garamond"']) await document.fonts.load(f, 'AaĞğİıŞşÖöÜüÇç');
  const V = '../../gorsel/varlik/'; window.GORSEL = { gok: V + 'gok_gravur.jpg', harita: V + 'harita_yunanistan.jpg', yazi: V + 'yazi_ornegi.jpg', mozaik: V + 'mozaik_zemin.jpg', tas: V + 'mozaik_tas_altin.jpg' };
  if (LEVHA_ACIK) { window.GORSEL.lv_oda = '../levha/x2/oda.jpg'; window.GORSEL.lv_hipodrom = '../levha/x2/hipodrom.jpg'; window.GORSEL.lv_liman = '../levha/x2/liman.jpg'; }   // Banana levhaları (film.html:34 gibi); ?levha=0 eski kapak
  await Promise.all(Object.entries(window.GORSEL).map(([k, v]) => KOLAJ.gorselYukle(k, v)));
    window.kapak = (ad, yazili = true) => { const K = KAPAK[ad]; window.KAM_SABIT = K.kam || { x: 960, y: 540, z: 1, r: 0 }; SHOTS.length = 0; plan('KAPAK_' + ad, 0, 'orta', K.ciz); window.DUR = 10;
    const c = window.renderAt(1); if (yazili) yazi(c.getContext('2d'), K.yazi, K.px || 330, K.tek); return c.toDataURL('image/png'); };
  window.READY = true;
})();
