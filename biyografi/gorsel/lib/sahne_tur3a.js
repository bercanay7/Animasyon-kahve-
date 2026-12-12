// sahne_tur3a.js: Tur 3a, 6. yüzyıl Konstantinopolis üslup sınaması (Theodora serisi için dönem). Ses: ran A01–A02 (hazır kayıt, kredisiz):
// "Bir kale yanıyor. İçinden yaşlı bir adam çıkıyor: kılıcı yok, adamları yok, yanında kimse yok. Bir ömür boyunca kurduğu her şeyi, birkaç gün önce kendi eliyle oğullarına vermişti."
// Anlatım Ran'ındır; burada yalnız dönem dili, ilk 30 sn kuralları ve vurgu rengi (imparatorluk moru) sınanır. Hikâye Theodora değildir.
// İlk kare = ilk cümlenin nesnesi (yanan şehir), ilk 3 sn'de hareket, tek odak, levha yok, yer/yıl tek damga.
'use strict';
const fT = t => (RESSAM && RESSAM.pozT ? RESSAM.pozT(t) : t);
const once = (at, d = .35) => at + '-' + d;
const IMP = { cins: 'e', donem: '532', sapka: 'tac532', imza: 'pelerin', baston: false };   // v3: Bizans diademi

// R1 geniş: şehir yanıyor (ilk kare alev). v3 (Tur 7): gece paleti, gravür gök (kamu malı Hollar taraması, çarpma), ışık havuzu yangında,
// ikinci sıcak ton alev + kıvılcım, düzensiz duman sütunları, kalın Konstantin sütunu (minare okuması kalktı), koyu teras ön planı.
plan('R1', 0, 'genis', (R, st) => {
  const t = st.t, b = .6 + .4 * EY(st, 'alev', .4);
  R.palet('gece'); R.havuz(1150, 600, 760 * (1 + .04 * Math.sin(t * 9)), { kar: .5, isi: .28 + .1 * b, renk: '255,150,70', kat: 4 });   // v4: havuz meydana kadar; kalabalık kademeleri karanlıkta kalır
  R.kenarIsik({ katlar: [3, 4, 5, 6], d: 6, r: 1500, renk: '255,150,70', a: .95 });   // v5 (Tur 11): yangına bakan kenarlar (başların tepesi, bina kenarları) ateşle çizilir
  // gök: yukarıda gece, ufukta yangının turuncusu (arkadan ışık: şehir siluet okunur)
  R.kat(0, .15, 0); R.dolgu(YOL.rect(-600, -600, 3200, 1400), g => { const gr = g.createLinearGradient(0, -100, 0, 720); gr.addColorStop(0, 'rgb(16,15,22)'); gr.addColorStop(.55, 'rgb(74,42,32)'); gr.addColorStop(.85, `rgb(${Math.round(170 + 40 * b)},${Math.round(84 + 20 * b)},40)`); gr.addColorStop(1, 'rgb(220,120,52)'); return gr; });
  R.resim('gok', [0, 0, 1600, 760], YOL.rect(-600, -600, 3200, 1330), [-600, -620, 3200, 1500], { mod: 'multiply', a: .5 });
  // v4 (Tur 9): dört derinlik katmanı + atmosferik açılma: uzak tepe kubbeleri (yangın sisi), duman, ana şehir, alev; önde Nika kalabalığı (iki kademe), su, çatı sırtı çerçevesi
  R.kat(1, .25, 0); BIZ.uzak(R, t, 650); R.sis(.62, '150,78,44');
  R.kat(2, .35, .3); for (const [x, s, k] of [[380, 1.1, 1], [1120, 1.5, 2], [1620, 1.0, 3]]) BIZ.duman(R, x, 600, s * (.8 + .2 * b), t, k);
  R.kat(3, .7, .8); BIZ.sehir(R, t, { sutunX: 1440, sutunH: 380, hipX: 1540, siluet: true });   // sütun sağda: damga ile çakışmasın
  for (const [x, s, k] of [[300, .8, 4], [1070, 1.35 * b, 6], [1250, 1.0 * b, 7], [1760, .7, 8]]) BIZ.alev(R, x, 590, s, t, k);
  // zemin: yangının aydınlattığı meydan (sahneye bağlı zemin değeri: ufukta sıcak, öne doğru kararır)
  R.kat(4, .9, .4); R.dolgu(YOL.rect(-600, 716, 3200, 700), g => { const gr = g.createLinearGradient(0, 716, 0, 1080); gr.addColorStop(0, `rgb(${Math.round(150 + 30 * b)},78,38)`); gr.addColorStop(.5, 'rgb(92,48,28)'); gr.addColorStop(1, 'rgb(34,20,16)'); return gr; });
  KALABALIK.serit(R, { y: 790, s: 11, tohum: 11, t, dalga: .5, mesale: .1, sopa: .12, yj: 2.5, alt: 6, payA: .3 });   // uzak kademe: meydanda Nika kalabalığı
  R.kat(5, 1.05, .6); KALABALIK.serit(R, { y: 900, s: 17, tohum: 12, t, dalga: .8, mesale: .1, sopa: .14, yj: 4, alt: 8, payA: .35, renk: 'rgb(30,18,13)' });   // orta kademe
  R.kat(6, 1.35, 0); KALABALIK.serit(R, { y: 1070, s: 30, x0: -300, x1: 2200, tohum: 13, t, dalga: 1, mesale: .08, sopa: .1, yj: 3, alt: 4, payA: .25, renk: 'rgb(12,8,7)' });   // ön kademe: çerçeve
  R.kat(7, 0, .6); BSET.damga(R, 'KONSTANTİNOPOLİS · 532', 640, 170, t, E_(st, 'damga'), { px: 96, v: .9 });
}, { eylem: [{ at: 'A01@kale', ad: 'damga', roi: [100, 80, 1080, 180] }, { at: 'A01@yanıyor', ad: 'alev', roiW: [960, 330, 420, 330], p: .7 }],
  kam: [[0, { x: 1000, y: 540, z: 1.06 }], ['A01@içinden', { x: 980, y: 530, z: 1.12 }]] });

// R2 orta: yaşlı imparator kapıdan çıkar; "kılıcı"nda boş elini açar; "adamları"nda iki yandaki muhafız kesikleri düşer; "kimse"de kamera geri çekilir
plan('R2', 'A01@içinden-0.15', 'orta', (R, st) => {
  const t = st.t, ft = fT(t), s2 = { ...st, t: ft };
  R.palet('gece'); R.havuz(960, 560, 620, { kar: .6, isi: .3, renk: '255,150,70' });
  R.kat(0, .4, 0); R.tonGrad(YOL.rect(-800, -600, 3600, 1800), .05, .22, -100, 800); R.resim('gok', [0, 0, 1600, 760], YOL.rect(-800, -600, 3600, 1100), [-800, -620, 3600, 1600], { mod: 'multiply', a: .45 });
  for (const [x, k] of [[300, 1], [1600, 2]]) { BIZ.duman(R, x, 500, 1.2, t, k); BIZ.alev(R, x, 600, 1.0, t, k + 3); }
  R.kat(1, .8, .8); BIZ.kapi(R, 960, 900, 380, 580); R.ton(YOL.rect(-800, 900, 3600, 700), .28);
  // muhafızlar: adamları'nda kesik kâğıt sayfanın dışına YANA çekilir (ayaklar zeminde kalır; Tur 7: kaldırma "asılı figür" okunuyordu)
  const d = EY(s2, 'adam', .55, E.in2);
  R.kat(3, 1, 1); for (const [x, f] of [[640, 1], [1280, -1]]) { if (d >= 1) continue; R.kisi({ cins: 'e', yas: .45, donem: '532', x: x - f * d * 900, y: 900, boy: 470, f, kolO: [.15, .35], kolA: [.1, .3] }); }
  R.kat(2, 1, 1);
  const t0 = E_(st, 'cik'), u = Math.max(0, ft - t0), x = 960 - u * 70, el = EY(s2, 'kilic', .35);
  R.kisi({ ...IMP, yas: .9, x, y: 900 + Math.min(1, u) * 30, boy: 600 + Math.min(1, u * .5) * 60, f: -1, poz: ft > t0 ? 'yuru' : 'dur', surun: true, faz: u * 1.1, go: clamp(u / .4), kolO: [lerp(-.08, .12, el), .45], kolA: [lerp(-.1, .1, el), .4] });   // v3: kollar aşağıda, bedenden biraz açılır (boş eller); öne uzanan kol yok (selam riski)
}, { eylem: [{ at: 'A01@çıkıyor', ad: 'cik', roiW: [780, 300, 360, 640] }, { at: 'A01@kılıcı', ad: 'kilic', roiW: [620, 500, 300, 260] }, { at: 'A01@adamları', ad: 'adam', roiW: [500, 400, 300, 600], p: .8 }, { at: 'A01@kimse', ad: 'geri', roi: [0, 0, 1920, 1080], kamera: true }],
  kam: [['lt:0', { x: 960, y: 560, z: 1.12 }], [once('A01@kimse', .05), { x: 900, y: 560, z: 1.16 }], ['A01@kimse+0.7', { x: 900, y: 520, z: .82 }], ['A02', { x: 900, y: 520, z: .8 }]] });

// R3 ayrıntı: mor yastıkta taç; "eliyle"de yaşlı eller kaldırır, "oğullarına"da sağdan gelen genç ellere geçer
plan('R3', 'A02-0.4', 'ayrinti', (R, st) => {
  const t = st.t, ft = fT(t), s2 = { ...st, t: ft };
  R.palet('altin'); R.havuz(780, 380, 900, { kar: .5, isi: .25, renk: '255,214,150' });   // v2: saray ışığı
  R.kat(0, .5, 0); R.ton(YOL.rect(-400, -400, 2800, 1800), .74, 1, { kenar: false }); for (let i = 0; i < 9; i++) for (let j = 0; j < 6; j++) R.resim('mozaik', null, YOL.rect(-400, -400, 2800, 1800), [-400 + i * 360 - (j % 2) * 120, -400 + j * 282, 362, 284], { mod: 'multiply', a: .5 });   // mozaik taşları gerçek ölçekte döşenir   // gerçek mozaik taş dokusu (kamu malı), açık zemin: siyah taç okunur
  R.ton(YOL.P(q => q.roundRect(560, 640, 800, 220, 24)), .2, 1, { tram: .3 });   // koyu kadife masa örtüsü
  R.kat(1, 1, 1); R.vurgu(YOL.P(q => q.roundRect(640, 690, 640, 120, 40))); R.ic({ l: [YOL.P(q => q.roundRect(660, 706, 600, 88, 30)), YOL.poly([[680, 750], [1240, 750]], false)] }, 2.4);   // mor yastık + dikiş kesiği
  const kal = EY(s2, 'kaldir', .45), ver = EY(s2, 'ver', .6, E.out2);
  const tx = 960 + ver * 520, ty = 640 - kal * 120 - ver * 20;
  // v2 (Tur 8): diadem halka olarak (3/4 görünüş: dış elips − iç elips), dikdörtgen ve oval taşlar, üst kenarda küçük inci; kısa sarkan inciler.
  // El yok: soldan yaşlı imparatorun yeni (mor şeritli), sağdan genç yen girer; diadem yen ağızları arasında
  R.kat(2, 1, .9);
  R.koyu({ l: [YOL.P(q => { q.ellipse(tx, ty - 40, 170, 70, 0, 0, TAU); q.ellipse(tx, ty - 52, 140, 48, 0, 0, TAU, true); })] });
  for (let i = 0; i < 9; i++) { const u = Math.PI * (.05 + i * .9 / 8), x = tx - Math.cos(u) * 155, y = ty - 40 + Math.sin(u) * 62; R.acik(i % 2 ? YOL.ell(x, y, 11, 13) : YOL.rect(x - 10, y - 12, 20, 24), 2.5); }
  for (let i = 0; i < 16; i++) { const u = Math.PI * (1.04 + i * .92 / 15), x = tx + Math.cos(u) * 168, y = ty - 40 + Math.sin(u) * 70; R.koyu({ l: [YOL.ell(x, y - 6, 6, 6)] }, { pay: 4 }); }
  for (const sx of [-166, 166]) for (let k = 0; k < 2; k++) R.koyu({ l: [YOL.ell(tx + sx, ty - 18 + k * 28, 11, 13)] }, { pay: 5 });
  if (ver < .95) BSET.parca(R, KISI.yen({ x: tx - 196, y: ty - 10, s: 120, a: Math.PI + .12, kenar: 1 }));
  if (ver > 0) BSET.parca(R, KISI.yen({ x: lerp(2300, tx + 196, E.out3(clamp(ver * 1.4))), y: ty - 10, s: 110, a: -.1 }));
}, { eylem: [{ at: 'A02@kurduğu', ad: 'yaklas', roi: [0, 0, 1920, 1080], kamera: true }, { at: 'A02@eliyle', ad: 'kaldir', roiW: [720, 380, 480, 360] }, { at: 'A02@oğullarına', ad: 'ver', roiW: [1150, 300, 600, 500] }],
  kam: [['lt:0', { x: 960, y: 640, z: 1.0 }], ['A02@kurduğu', { x: 960, y: 630, z: 1.05 }, E.lin], [once('A02@eliyle'), { x: 1000, y: 600, z: 1.18 }], ['A02@oğullarına+0.8', { x: 1200, y: 600, z: 1.12 }]] });
