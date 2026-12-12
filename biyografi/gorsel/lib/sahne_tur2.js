// sahne_tur2.js: Tur 2 (olumsuzluk B01–B05 sesi: yaşlanan imparator, tarif, "önce kızında dene", Elina on altı yaşında, bir haftalık ateş).
// Sınanan: karakter kiti (yaş geçişi, oturma, uzanma, el yakın planı), kolaj kimliği (kâğıt kenarı, belge zemini, damga), Tur 1 tempo kuralları:
// eylem eğrisi hızlı başlar (out3), eylem kadrajın içinde olur, kamera eylemden ≥ 0,3 sn önce yavaşlar, bir kelime bir eylem (aralık ≥ 0,6 sn).
// İlk 30 sn dersleri (biyografi/ILK30_DERSLER.md): ilk kare ilk cümlenin nesnesi (saray), ilk 3 sn'de hareket ve tek odak, levha yok;
// ad ilk geçtiğinde siluet + tek ayırt edici nesne (Rudolf: taç; Makropulos: bere + tüy kalem; Elina: kehribar toka).
// Plan sırası: Q1 geniş · Q2 orta · Q3 geniş · Q4 ayrıntı · Q5 orta · Q6 yakın · Q7 geniş
'use strict';
const fT = t => (RESSAM && RESSAM.pozT ? RESSAM.pozT(t) : t);
const ELINA = { cins: 'k', yas: .3, imza: 'toka', donem: '1600' };
const RUDOLF = { cins: 'e', donem: '1600', sapka: 'tac', baston: false };
const HEKIM = { cins: 'e', yas: .72, donem: 'cubbe', sapka: 'bere', baston: false };
// kamera durağı: eylemden 0,3 sn önce varış (Tur 1 bulgusu 3)
const once = (at, d = .35) => at + '-' + d;

// ── Q1 geniş: Prag sarayı; pencereler sözcükte yanar, damga ──
plan('Q1', 0, 'genis', (R, st) => {
  const t = st.t;
  R.kat(0, .2, 0); BSET.gok(R, t, .58, .82); BSET.belge(R, -300, -200, 2500, 700, { a: .16, tohum: 2 }); SET.bulutlar(R, t, 60, 7, .88, 16);
  R.kat(1, .45, .4); R.ton(YOL.sp([[-400, 700], [100, 560], [500, 620], [900, 540], [1400, 600], [1900, 520], [2400, 610], [2400, 900], [-400, 900]]), .42);
  R.kat(2, .8, .8); const k = SET.prag(R, {});
  // pencere sırası soldan sağa yanar (sarayı)
  const t0 = E_(st, 'pencere'); for (let i = 0; i < 16; i++) { R.ton(YOL.rect(410 + i * 46, k.zy - 220, 14, 26), .08, 1, { kenar: false }); const a = E.out3(clamp((t - t0 - i * .035) / .2)); if (a > 0) R.vurgu(YOL.rect(410 + i * 46, k.zy - 220, 14, 26), a); }   // karanlıktan ışığa (Tur 2 bulgu 1)
  R.kat(4, 1.3, .9); R.ton(YOL.sp([[-200, 1140], [160, 930], [360, 990], [560, 1110], [640, 1300], [-200, 1300]]), .12);
  R.kat(5, 0, .6); BSET.damga(R, 'PRAG · 1601', 300, 170, t, E_(st, 'damga'), { px: 76 });
}, { eylem: [{ at: 'B01@sarayı', ad: 'pencere', roiW: [400, 470, 760, 60], p: .8 }, { at: 'B01@bin', ad: 'damga', roi: [100, 90, 520, 160] }],
  kam: [[0, { x: 900, y: 500, z: 1.0 }], ['B01@imparator', { x: 960, y: 470, z: 1.1 }]] });

// ── Q2 orta: İmparator yaşlanır (sürekli yaş geçişi); duvardaki gölgesi genç kalır ──
plan('Q2', 'B01@imparator-0.3', 'orta', (R, st) => {
  const t = st.t, ft = fT(t);
  R.kat(0, .5, 0); BSET.sarayIc(R, t, {});
  // genç gölge: duvarda, sağda (başın arkasında değil: hale okunmasın); gençliğini kelimesinde belirir
  const g = EY(st, 'golge', .4);
  if (g > 0) { const k = KISI.yap({ ...RUDOLF, yas: .45, x: 1380, y: 900, boy: 860, f: -1, kolO: [.15, .2] }); for (const p of k.koyu.l) R.ton(p, lerp(.48, .3, g), 1, { kenar: false }); }
  R.kat(1, 1, 1); BSET.taht(R, 720, 900, 1.05);
  const yas = lerp(.5, .97, EY({ ...st, t: ft }, 'yaslan', 1.3, E.out2));
  const don = EY({ ...st, t: ft }, 'golge', .35), uz = EY({ ...st, t: ft }, 'uzan', .45);
  R.kisi({ ...RUDOLF, yas, x: 700, y: 900, boy: 640, f: 1, poz: 'otur', kolO: [lerp(.5, 1.0, uz), lerp(1.2, .55, uz)], kolA: [.4, 1.1], basEgim: lerp(.05, -.12, don) });
}, { eylem: [{ at: 'B01@yaşlanıyor', ad: 'yaslan', roiW: [600, 280, 300, 360] }, { at: 'B01@gençliğini', ad: 'golge', roiW: [1150, 60, 460, 840], p: .5 }, { at: 'B01@geri', ad: 'uzan', roiW: [780, 380, 300, 260] }],
  kam: [['lt:0', { x: 980, y: 560, z: 1.06 }], [once('B01@yaşlanıyor'), { x: 880, y: 520, z: 1.14 }], [once('B01@gençliğini'), { x: 1000, y: 520, z: 1.08 }], ['B02', { x: 1040, y: 520, z: 1.06 }]] });

// ── Q3 geniş: Saray hekimi Makropulos (bere + tüy kalem): masada yazmaya başlar ──
plan('Q3', 'B02-0.3', 'genis', (R, st) => {
  const t = st.t, ft = fT(t);
  R.kat(0, .5, 0); R.ton(YOL.rect(-400, -400, 2800, 1800), .6, 1, { kenar: false }); BSET.belge(R, -200, -100, 2400, 1000, { a: .12, tohum: 9, lh: 60 });
  BSET.pencere(R, 1300, 190, 260, 360, .2); R.ton(YOL.rect(-400, 860, 2800, 600), .4);
  R.ton(YOL.rect(140, 220, 420, 16), .26); for (let i = 0; i < 12; i++) R.ton(YOL.rect(150 + i * 33, 220 - 70 - (i % 4) * 12, 26, 70 + (i % 4) * 12), .18 + (i % 3) * .06);
  R.kat(1, .9, .8); BSET.masa(R, 980, 610, 520); R.acik(YOL.rect(880, 594, 160, 14), 2); SET.mum(R, 1180, 610, t);
  R.kat(2, 1, 1); const yaz = EY({ ...st, t: ft }, 'hekim', .3), sal = Math.sin((ft - E_(st, 'hekim')) * 9) * .12 * yaz;
  R.kisi({ ...HEKIM, x: 820, y: 900, boy: 560, f: 1, poz: 'otur', kolO: [lerp(.6, 1.25, yaz) + sal, lerp(.9, 1.0, yaz)], kolA: [.5, 1.2], basEgim: .2 * yaz });
}, { eylem: [{ at: 'B02@hekimi', ad: 'hekim', roiW: [780, 360, 300, 280], p: 1 }],
  kam: [['lt:0', { x: 960, y: 520, z: 1.0 }], ['B02@yazıyor', { x: 940, y: 540, z: 1.05 }]] });

// ── Q4 ayrıntı: kalem tarifi yazar; "tarif"te kehribar mühür basılır ──
plan('Q4', 'B02@yazıyor-0.25', 'ayrinti', (R, st) => {
  const t = st.t, ft = fT(t);
  R.kat(0, .6, 0); R.ton(YOL.rect(-300, -300, 2600, 1700), .28, 1, { kenar: false });
  R.kat(1, 1, 1); const kx = 470, ky = 120, kw = 980, kh = 860; R.ton(YOL.poly([[kx, ky], [kx + kw, ky + 8], [kx + kw - 6, ky + kh], [kx + 4, ky + kh - 4]]), .92);
  R.yazi('Makropulos', kx + kw / 2, ky + 90, 64, .22, { font: 'italic 600 64px "Cormorant Garamond"' });
  // satırlar: yazıyor'dan itibaren ilerler; her satır 1,1 sn; el kalem ucunu izler
  const t0 = E_(st, 'yaz'), u = Math.max(0, ft - t0), lh = 62, x0 = kx + 90, w = kw - 220; const r = rng(4); let uc = [x0, ky + 190];
  for (let k = 0; k < 9; k++) { const a = clamp((u - k * 1.0) / 1.0); if (a <= 0) break; const pts = []; for (let xx = 0; xx <= w * a; xx += 12) pts.push([x0 + xx, ky + 190 + k * lh + Math.sin(xx * .08 + k * 2) * 6]);
    if (pts.length > 1) { R.cizgi(YOL.sp(pts, false, .6), 3.5, .18); uc = pts[pts.length - 1]; } }
  // mühür
  const m = EY({ ...st, t: ft }, 'muhur', .2); if (m > 0) { const mx = kx + kw - 190, my = ky + kh - 130, sc = lerp(1.4, 1, m);
    R.vurgu(YOL.P(q => { for (let i = 0; i <= 14; i++) { const a = i / 14 * TAU, rr = 70 * sc * (1 + (i % 2 ? .05 : -.03)); i ? q.lineTo(mx + Math.cos(a) * rr, my + Math.sin(a) * rr) : q.moveTo(mx + rr, my); } q.closePath(); }));
    R.yazi('M', mx, my + 4, 70 * sc, .12, { font: `700 ${Math.round(70 * sc)}px "Cormorant Garamond"` }); }
  // el + tüy kalem: kalem ucu yazının ucunda; mühür anında el kalkar
  R.kat(2, 1.1, .9); const kalk = EY({ ...st, t: ft }, 'muhur', .4) * 240;
  // v2 (Tur 8): el gösterilmez: tüy kalem (ucu yazının ucunda), elin kâğıda düşen yumuşak gölgesi, kadrajın üst kenarından giren yen
  const kx0 = uc[0], ky0 = uc[1] - kalk; R.dolgu(YOL.ell(kx0 + 120, ky0 + 40, 150, 70, -.4), 'rgba(30,20,12,.22)');
  R.koyu({ l: [YOL.poly([[kx0, ky0], [kx0 + 8, ky0 - 6], [kx0 + 180, ky0 - 260], [kx0 + 170, ky0 - 268]])] }, { pay: 4 });
  R.acik(YOL.sp([[kx0 + 60, ky0 - 90], [kx0 + 200, ky0 - 330], [kx0 + 250, ky0 - 400], [kx0 + 214, ky0 - 290], [kx0 + 90, ky0 - 80]], true, .85), 3);
  BSET.parca(R, KISI.yen({ x: kx0 + 330, y: ky0 - 300, s: 150, a: -.95 }));
}, { eylem: [{ at: 'B02@yazıyor', ad: 'yaz', roiW: [520, 260, 400, 220] }, { at: 'B02@üç', ad: 'satir', roiW: [520, 300, 900, 200] }, { at: 'B02@tarif#1', ad: 'muhur', roiW: [1120, 760, 260, 260] }],
  kam: [['lt:0', { x: 900, y: 420, z: 1.18 }], [once('B02@tarif#1'), { x: 1080, y: 640, z: 1.12 }], ['B03', { x: 1060, y: 620, z: 1.1 }]] });

// ── Q5 orta: imparator zehirden korkar; kapıda kızı belirir; "önce" şişeyi kızın yönüne iter ──
plan('Q5', 'B03-0.3', 'orta', (R, st) => {
  const t = st.t, ft = fT(t), s2 = { ...st, t: ft };
  R.havuz(460, 420, 820, { kar: .55, isi: .26, renk: '255,214,150', t, kat: 0, parla: { x: 440, y: 300, r: 260, a: .5 }, huzme: [[340, 200], [540, 200], [1060, 900], [560, 900]] });   // v6 (Tur 12): pencere parlar, hüzme döşemeye iner, içinde toz
  R.kenarIsik({ katlar: [1], d: 5, r: 1500, renk: '255,224,170', a: .9 });   // v5 (Tur 11): pencereye bakan kenarlar   // v3: tek ışık havuzu (soldaki pencere); figür gölgeleri sağa düşer
  R.kat(0, .5, 0); BSET.sarayIc(R, t, { pencereler: [340], harita: [1420, 170, 300, 210], manzara: true, doseme: true }); BSET.kadife(R, 690, 110, 330, 380, t); R.sis(.1, '236,214,170');   // v5 (Tur 10): serin pencere, dama döşeme, kadife duvar örtüsü   // v4: arka duvar hafif açılır (figürlerden ayrılır)
  // arka kapı: kızı'da aralanır, ışık kaması; eşikte küçük Elina (toka)
  const DX = 1080, DW = 250; const kp = EY(s2, 'kapi', .5); R.ton(YOL.rect(DX - 30, 270, DW + 60, 620), .3); R.ton(YOL.rect(DX, 300, DW, 580), .16, 1);
  if (kp > 0) { R.ton(YOL.poly([[DX, 300], [DX + DW * kp, 300], [DX + DW * kp, 880], [DX, 880]]), .78, 1, { kenar: false });   // v5 (Tur 13): enfilad 'ayna tüneli' okunuyordu, kalktı: düz ışıklı kapı
    R.kisi({ ...ELINA, x: DX + DW * .45, y: 880, boy: 470, f: -1, kolO: [.1, .3] }); R.ton(YOL.poly([[DX + DW * kp, 300], [DX + DW * kp + 36, 318], [DX + DW * kp + 36, 896], [DX + DW * kp, 880]]), .24); }
  R.kat(1, 1, 1); BSET.taht(R, 380, 900, .95); R.ton(YOL.rect(600, 640, 360, 22), .22); R.ton(YOL.rect(764, 662, 34, 238), .22);   // küçük masa (kapının önünde değil)
  // şişe: önce'de masanın kapı tarafına kayar
  const it = EY(s2, 'it', .55, E.out2), fx = lerp(680, 920, it);
  R.acik(YOL.P(q => { q.moveTo(fx - 26, 640); q.quadraticCurveTo(fx - 34, 590, fx - 10, 576); q.lineTo(fx - 8, 548); q.lineTo(fx + 8, 548); q.lineTo(fx + 10, 576); q.quadraticCurveTo(fx + 34, 590, fx + 26, 640); q.closePath(); }), 3);
  const k = EY(s2, 'kork', .3);
  R.kisi({ ...RUDOLF, yas: .97, x: 380, y: 900, boy: 620, f: 1, poz: 'otur', egim: -.16 * k + .1 * it, kolO: [lerp(lerp(.6, .5, k), .85, it), lerp(lerp(.9, 1.1, k), .4, it)], kolA: [.4, 1.1], basEgim: -.1 * k });
  R.kisi({ ...HEKIM, x: 1540, y: 900, boy: 620, f: -1, kolO: [-.12, .5], kolA: [-.05, .4] });   // v4: kol gövdeye yakın (öne uzanan kol: selam/işaret riski)
  R.kat(3, 1.22, .7); R.koyu({ l: [YOL.rect(1560, -200, 200, 1400), YOL.rect(1535, -200, 250, 100), YOL.rect(1540, 940, 250, 260)] }, { pay: 4, payA: .4 });   // v4 (Tur 9): sağ ön sütun (orta derinlik katmanı)
  R.kat(4, 1.4, .8); BIZ.cerceve(R, 'perde', t);   // v3: koyu ön plan çerçevesi
}, { eylem: [{ at: 'B03@korkuyor', ad: 'kork', roiW: [380, 330, 300, 300] }, { at: 'B03@kızı', ad: 'kapi', roiW: [1060, 300, 300, 580], p: .5 }, { at: 'B03@önce', ad: 'it', roiW: [620, 520, 360, 140] }],
  kam: [['lt:0', { x: 900, y: 560, z: 1.04 }], [once('B03@korkuyor'), { x: 760, y: 560, z: 1.1 }], [once('B03@kızı'), { x: 860, y: 560, z: 1.08 }], [once('B03@önce'), { x: 820, y: 600, z: 1.14 }]] });

// ── Q6 yakın: "Kızı on altı yaşında. Adı Elina." Ad ilk geçtiğinde siluet + kehribar toka ──
plan('Q6', 'B04-0.3', 'yakin', (R, st) => {
  const t = st.t, ft = fT(t), s2 = { ...st, t: ft };
  R.kat(0, .4, 0); R.ton(YOL.rect(-400, -400, 2800, 1800), .7, 1, { kenar: false }); BSET.belge(R, -200, -100, 2400, 1200, { a: .1, tohum: 13, lh: 70 }); R.ton(YOL.rect(1180, -100, 520, 1300), .5);
  R.kat(1, 1, 1); const kalk = EY(s2, 'bas', .4), ad = EY(s2, 'adi', .25);
  const k = KISI.yap({ ...ELINA, x: 840, y: 2180, boy: 2050, f: 1, basEgim: lerp(.18, -.02, kalk), kolO: [.1, .2], kolA: [.05, .2] });
  R.koyu(k.koyu); R.vurgu(k.vurgu, lerp(.2, 1, ad));
}, { eylem: [{ at: 'B04@on', ad: 'bas', roiW: [700, 120, 420, 420] }, { at: 'B04@elina', ad: 'adi', roiW: [600, 120, 300, 260] }],
  kam: [['lt:0', { x: 960, y: 540, z: 1.0 }], [once('B04@elina', .5), { x: 920, y: 500, z: 1.06 }], ['B05', { x: 910, y: 490, z: 1.07 }]] });

// ── Q7 geniş: bir haftalık ateş. Baba bardağı uzatır; pencere gün/gece döner (zaman); iyileşiyor'da Elina doğrulur ──
plan('Q7', 'B05-0.3', 'genis', (R, st) => {
  const t = st.t, ft = fT(t), s2 = { ...st, t: ft };
  const th = E_(st, 'hafta'), ti = E_(st, 'iyi'), gunU = clamp((t - th) / (ti - th - .05));
  const gece = t < th ? .15 : t > ti ? .05 : .5 - .5 * Math.cos(gunU * 4 * TAU);   // gün/gece YALNIZ pencerede, ~1,8 döngü/sn (Tur 2 bulgu 2: tüm kare titremesi)
  R.kat(0, .5, 0); R.ton(YOL.rect(-400, -400, 2800, 1800), .56, 1, { kenar: false }); BSET.belge(R, -200, -100, 2400, 1000, { a: .1, tohum: 17, lh: 64 });
  BSET.pencere(R, 260, 200, 300, 400, gece); R.ton(YOL.rect(-400, 880, 2800, 600), .4);
  R.kat(1, 1, 1); BSET.yatak(R, 1240, 860, 700);
  // Elina yarı oturur (uzanan beden değil); iyileşiyor'da doğrulur
  const dog = EY(s2, 'iyi', .5), yat = EY(s2, 'yat', .4);
  // yatak pozu: bacaklar yorgan altında düz, üst gövde yastığa yaslanır (egim < 0); iyileşiyor'da doğrulur. Kollar gövde yanında (kalkık kol yok)
  const egm = lerp(lerp(-1.05, -1.2, yat), -.08, dog), ver = EY(s2, 'ver', .4);
  const kd = KISI.yap({ ...ELINA, donem: '1816', x: 1150, y: 950, boy: 560, f: 1, poz: 'yatak', egim: egm, kolO: [lerp(1.25, 1.9, ver * (1 - yat)), lerp(1.7, .9, ver * (1 - yat))], kolA: [1.0, 1.8], basEgim: -.1 });   // eller göğüste (sarkan kol: ceset okuması)
  R.ton(YOL.ell(990, 770, 120, 46, -.25), .86);   // yastık
  BSET.parca(R, kd); R.kat(2, 1, .5); BSET.yorgan(R, 1290, 860, 640, dog); R.kat(3, 1, 1);
  // baba: bardak uzatır, sonra bir adım geri çekilir (hafta)
  const geri = EY(s2, 'hafta', .5);
  R.kisi({ ...HEKIM, x: 760 - geri * 140, y: 900, boy: 600, f: 1, kolO: [lerp(.3, 1.05, ver) * (1 - geri), lerp(.8, .5, ver)], kolA: [.1, .4], elde: null });
  if (ver > 0 && geri < .5) { const kk = KISI.yap({ ...HEKIM, x: 760, y: 900, boy: 600, f: 1, kolO: [lerp(.3, 1.05, ver), lerp(.8, .5, ver)], kolA: [.1, .4] }); R.acik(YOL.P(q => q.roundRect(kk.el[0] - 6, kk.el[1] - 30, 36, 40, 6)), 3); }   // bardak
}, { eylem: [{ at: 'B05@deniyor', ad: 'ver', roiW: [760, 480, 300, 260] }, { at: 'B05@hafta', ad: 'hafta', roiW: [250, 190, 320, 420], p: .5 }, { at: 'B05@yatıyor', ad: 'yat', roiW: [900, 500, 300, 300] }, { at: 'B05@iyileşiyor', ad: 'iyi', roiW: [900, 480, 320, 360] }],
  kam: [['lt:0', { x: 960, y: 560, z: 1.08 }], [once('B05@deniyor'), { x: 980, y: 580, z: 1.12 }], [once('B05@hafta'), { x: 880, y: 560, z: 1.06 }], ['B05@iyileşiyor-0.4', { x: 960, y: 540, z: 1.04 }], ['B05@iyileşiyor+1.2', { x: 1000, y: 540, z: 1.08 }]] });
