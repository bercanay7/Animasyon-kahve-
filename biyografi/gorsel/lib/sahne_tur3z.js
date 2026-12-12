// sahne_tur3z.js: Tur 3b, zaman sıçraması geçişi v2. Ses: olumsuzluk C01–C04 (hazır kayıt, kredisiz). 1601 → 1816 → … → 1922.
// Geçiş dili (kolaj): YENİ SAYFA + YIL DAMGASI. Sayfa sağdan 0,35 sn'de kayar (ad sözcüğünde), damga 0,18 sn'de basılır; yıl yalnız kaynakta varsa
// (Montez'in yılı kaynakta yok: damgasız). Damga ≥ 110 px (480 genişlikte ≥ 27 px), ≤ 3 sn görünür; levha yok.
// Tur 2 bulguları: renk olayı parlaklıkla gelir; zaman akışı küçük alanda ve ≤ 0,5 döngü/sn; uzun dönüşüm sürerken başka eylem yok.
'use strict';
const fT = t => (RESSAM && RESSAM.pozT ? RESSAM.pozT(t) : t);
const once = (at, d = .35) => at + '-' + d;
const ELINA = { cins: 'k', yas: .32, imza: 'atki' };   // Tur 4: imza nesnesi giysi boyunda (atkı)
// yıl damgası (üst katman, ekrana sabit): s yazı, ta vurma anı, tb kalkış anı
function yilDamga(R, s, t, ta, tb, o = {}) { if (t < ta || t > tb + .3) return; R.kat(5, 0, .5); const sön = clamp((tb + .3 - t) / .3);
  BSET.damga(R, s, o.x ?? 330, o.y ?? 190, t, ta, { px: o.px || 112, v: .1, rot: o.rot ?? -.06 }); if (sön < 1) R.ton(YOL.rect(0, 0, 1, 1), .5, 0); }

// Z1 geniş: yola düşer; gök yavaş döner (yalnız gök, 0,4 döngü/sn); "başka"da sayfanın köşesi kalkar (geçişin habercisi)
plan('Z1', 0, 'genis', (R, st) => {
  const t = st.t, ft = fT(t), parl = .5 + .5 * Math.cos(t * TAU * .4);
  R.kat(0, .2, 0); R.ton(YOL.rect(-400, -400, 2800, 1100), lerp(.4, .8, parl), 1, { kenar: false }); SET.bulutlar(R, t * 3, 80, 6, lerp(.55, .92, parl), 30, 9);
  R.kat(1, .45, .4); R.ton(YOL.sp([[-400, 640], [300, 520], [800, 600], [1300, 500], [1900, 580], [2400, 520], [2400, 900], [-400, 900]]), .4);
  R.kat(2, .8, .9); R.ton(YOL.rect(-400, 700, 2800, 600), .3); R.ton(YOL.poly([[860, 700], [1060, 700], [1500, 1200], [420, 1200]]), .55);
  R.kat(3, 1, 1); const t0 = E_(st, 'yuru'), u = Math.max(0, ft - t0), yz = u * .085;
  R.kisi({ ...ELINA, donem: '1600', x: 960 - u * 22, y: 1010 - yz * 300, boy: 260 * (1 - yz * .9), f: -1, poz: ft > t0 ? 'yuru' : 'dur', faz: u * 1.4, go: clamp(u / .25), elde: 'tomar' });
  // sayfa köşesi (ekrana sabit): başka'da kıvrılır
  const k = EY(s2c(st, ft), 'kose', .4); if (k > 0) { R.kat(4, 0, .9); const s = 60 + 140 * k; R.ton(YOL.poly([[1920, 1080 - s], [1920 - s, 1080], [1920 - s * .9, 1080 - s * .9]]), .88); R.ton(YOL.poly([[1920, 1080 - s], [1920, 1080], [1920 - s, 1080]]), .08, 1, { kenar: false }); }
}, { eylem: [{ at: 'C01@yaşamaya', ad: 'yuru', roiW: [850, 700, 220, 320] }, { at: 'C01@başka', ad: 'kose', roi: [1640, 800, 280, 280] }],
  kam: [[0, { x: 960, y: 520, z: 1.1 }], ['C01@başka', { x: 950, y: 540, z: 1.02 }]] });
function s2c(st, ft) { return { ...st, t: ft }; }

// Z2 orta: zaman şeridi. Her adda yeni sayfa sağdan kayar (çağ zemini + giysi), yıl damgası basılır. O yaşlanmaz.
const CAG2 = [['C02@elina', '1601', '1600', 'ELINA MAKROPULOS', '1601'], ['C02@elyan', '1816', '1816', 'ELLIAN MACGREGOR', '1816'], ['C02@öjenya', '1870', '1870', 'EUGENIA MONTEZ', '']];
plan('Z2', 'C02@elina-0.3', 'orta', (R, st) => {
  const t = st.t, ft = fT(t), ts = CAG2.map(c => A(c[0])); let k = 0; ts.forEach((x, i) => { if (t >= x - .05) k = i; });
  const kay = (t - st.at) * 200;
  R.kat(0, .5, 0); SET.cag(R, CAG2[0][1], -(kay % 1920)); SET.cag(R, CAG2[0][1], 1920 - (kay % 1920));
  for (let i = 1; i < CAG2.length; i++) { const w = E.out3(clamp((t - ts[i] + .05) / .35)); if (w <= 0) continue; const xb = W * (1 - w);
    R.kat(1 + i, .5, 1); R.klip(xb); SET.cag(R, CAG2[i][1], xb - (kay % 480)); SET.cag(R, CAG2[i][1], xb + 1920 - (kay % 480)); R.klipBitir(); }
  R.kat(4, 1, 1); R.kisi({ ...ELINA, donem: CAG2[k][2], x: 900, y: 940, boy: 700, f: -1, poz: 'yuru', surun: true, faz: ft * 1.1, elde: 'tomar' });
  for (let i = 0; i < CAG2.length; i++) if (CAG2[i][4]) yilDamga(R, CAG2[i][4], t, ts[i], (ts[i + 1] ?? ts[i] + 2.6) - .1);
}, { eylem: [{ at: 'C02@elyan', ad: 'ad2', roiW: [1200, 0, 700, 860], p: .5 }, { at: 'C02@öjenya', ad: 'ad3', roiW: [1200, 0, 700, 860], p: .5 }, { at: 'C02@baş', ad: 'harf', roi: [100, 272, 820, 116] }],
  kam: [['lt:0', { x: 960, y: 540, z: 1.04 }], ['C02@aynı', { x: 940, y: 520, z: 1.1 }]],
  ust: (g, st) => {
    const t = st.t; let k = 0; CAG2.forEach((c, i) => { if (t >= A(c[0]) - .05) k = i; });
    const c = CAG2[k], a = clamp((t - A(c[0]) + .05) / .2), harf = E.out3(clamp((t - A('C02@baş')) / .25));
    const [ad, soyad] = c[3].split(' '), px = 66, x = 120, y = 330;   // damganın altında
    g.save(); g.font = YAZI.font(px); g.letterSpacing = '6px'; g.textBaseline = 'middle'; g.globalAlpha = a;
    { const w = g.measureText(c[3]).width * 1.12 + 60; g.fillStyle = 'rgba(28,22,17,.92)'; g.fillRect(x - 24, y - 48, w, 104); }   // koyu kâğıt şerit: kayan zeminde okunur (Tur 3 bulgu 6)
    let xx = x; const parca = (s, vur) => { const sc = vur ? 1 + .35 * harf : 1; g.save(); g.translate(xx, y); g.scale(sc, sc); g.fillStyle = vur ? (harf > 0 ? 'rgb(240,160,48)' : '#efe6d2') : `rgba(239,230,210,${1 - .78 * harf})`; g.fillText(s, 0, 0); g.restore(); xx += g.measureText(s).width * sc; };   // Tur 6: ad söner, baş harfler kalır (parlaklık olayı)
    parca(ad[0], true); parca(ad.slice(1) + ' ', false); parca(soyad[0], true); parca(soyad.slice(1), false);
    if (harf > 0) { g.fillStyle = 'rgb(232,150,40)'; g.fillRect(x, y + 46, (xx - x) * harf, 8); }   // baş harfler: altı çizilir (parlaklık olayı)
    g.restore(); } });

// Z3 ayrıntı: üç belge; E ve M damgası; "üç"te geri çekilme
plan('Z3', 'C02@e-0.45', 'ayrinti', (R, st) => {
  // v3 (Tur 7): krem palet; koyu ceviz masa (tramlı damar); arşivde gerçek kamu malı parçalar (1620 yazı örneği, 16. yy harita); masa lambası ışık havuzu;
  // kâğıtlar katman gölgesiyle masadan kalkık; ön planda koyu hokka ve tüy kalem (çerçeve); kehribar mühür mumu
  const t = st.t; R.palet('krem'); R.havuz(560, 300, 980, { kar: .55, isi: .2, renk: '255,220,160' });
  R.kat(0, .5, 0); R.dolgu(YOL.rect(-1500, -1500, 5000, 4000), 'rgb(58,40,28)'); for (let i = 0; i < 40; i++) R.cizgi(YOL.sp([[-1500, -1400 + i * 110], [0, -1380 + i * 110 + Math.sin(i) * 30], [1500, -1400 + i * 110 + Math.cos(i * 1.3) * 40], [3500, -1390 + i * 110]], false, .8), 3, .12, .35);
  const rot = (x, y, rr, w, h) => YOL.poly([[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2]].map(([px, py]) => [x + px * Math.cos(rr) - py * Math.sin(rr), y + px * Math.sin(rr) + py * Math.cos(rr)]));
  R.kat(1, 1, .7); const r = rng(21); for (let i = 0; i < 40; i++) { const a = r() * TAU, d = 700 + r() * 900, x = 960 + Math.cos(a) * d * 1.3, y = 540 + Math.sin(a) * d * .8, rr = (r() - .5) * .8;
    const P = rot(x, y, rr, 420, 300); R.ton(P, .78 + r() * .14); if (i % 5 === 0) R.resim(i % 2 ? 'yazi' : 'harita', null, P, [x - 260, y - 190, 520, 380], { mod: 'multiply', a: .85 }); else if (i % 3 === 0) SET.yaziSatir(R, x - 160, y - 80, 320, 4, .45, i, 34); }
  R.kat(2, 1, 1);
  { const P = rot(300, 760, .18, 640, 470); R.ton(P, .9); R.resim('harita', null, P, [-40, 520, 680, 480], { mod: 'multiply' }); }       // gerçek harita parçası
  { const P = rot(1560, 300, -.14, 600, 440); R.ton(P, .92); R.resim('yazi', null, P, [1250, 80, 620, 460], { mod: 'multiply' }); }       // gerçek yazı örneği (1620)
  for (const [ad, x, y, rr] of [['Elina Makropulos', 640, 420, -.12], ['Ellian MacGregor', 1240, 400, .09], ['Eugenia Montez', 960, 700, -.03]]) {
    R.ton(rot(x, y, rr, 560, 360), .94, 1, { kw: 8 }); SET.yaziSatir(R, x - 210, y - 110, 420, 4, .45, ad.length, 30); R.yazi(ad, x, y + 90, 50, .15, { font: 'italic 600 50px "Cormorant Garamond"', rot: rr }); }
  R.kat(3, 1, 0); for (const [h, ad, x] of [['E', 'E', 820], ['M', 'M', 1100]]) { const u = EY(st, ad, .18, E.out2); if (u <= 0) continue; const s = lerp(1.5, 1, u);
    R.yazi(h, x, 560, 300 * s, 0, { font: `700 ${Math.round(300 * s)}px "Cormorant Garamond"`, vurgu: true }); }
  R.kat(4, 1.3, .9); BIZ.cerceve(R, 'kitap', t);
}, { eylem: [{ at: 'C02@e', ad: 'E', roiW: [700, 420, 240, 280] }, { at: 'C02@m', ad: 'M', roiW: [980, 420, 240, 280] }, { at: 'C02@üç', ad: 'geri', roi: [0, 0, 1920, 1080], kamera: true }],
  kam: [['lt:0', { x: 960, y: 560, z: 1.12 }], ['C02@üç', { x: 960, y: 560, z: 1.14 }], ['C02@diyor', { x: 960, y: 560, z: .45 }, E.out3]] });

// Z4 yakın: "Sen kaçıncı adında kendin olmayı bırakırdın?" Elina'nın profili; arkadaki panoya ad etiketleri üst üste yapıştırılır; sonda başını eğer
plan('Z4', 'C03-0.35', 'yakin', (R, st) => {
  const t = st.t, ft = fT(t), s2 = { ...st, t: ft };
  R.kat(0, .4, 0); R.ton(YOL.rect(-400, -400, 2800, 1800), .52, 1, { kenar: false });
  R.kat(1, .6, .8); const adlar = ['Elina Makropulos', 'Ellian MacGregor', 'Eugenia Montez', 'Jekaterina Myşkina', 'Elsa Müller'];
  adlar.forEach((ad, i) => { const ta = E_(st, 'kac') + i * .32, u = E.out3(clamp((t - ta) / .2)); if (u <= 0) return; const x = 1260 + (i % 2) * 120, y = 220 + i * 130, rr = (i % 2 ? .06 : -.05), sc = lerp(1.15, 1, u);
    R.ton(YOL.poly([[-230, -48], [230, -48], [230, 48], [-230, 48]].map(([a, b]) => [x + (a * Math.cos(rr) - b * Math.sin(rr)) * sc, y + (a * Math.sin(rr) + b * Math.cos(rr)) * sc])), .9);
    R.yazi(ad, x, y, 46 * sc, .15, { font: `italic 600 ${Math.round(46 * sc)}px "Cormorant Garamond"`, rot: rr }); });
  R.kat(2, 1, 1); const eg = EY(s2, 'egil', .5);
  const k = KISI.yap({ ...ELINA, donem: '1870', x: 620, y: 2050, boy: 1900, f: 1, basEgim: lerp(-.04, .28, eg), kolO: [.1, .2], kolA: [.05, .2] }); R.koyu(k.koyu); R.vurgu(k.vurgu);
}, { eylem: [{ at: 'C03@kaçıncı', ad: 'kac', roiW: [1000, 140, 500, 200], p: .6 }, { at: 'C03@bırakırdın', ad: 'egil', roiW: [480, 60, 420, 440] }],
  kam: [['lt:0', { x: 960, y: 540, z: 1.0 }], [once('C03@bırakırdın'), { x: 920, y: 520, z: 1.06 }], ['C04', { x: 900, y: 510, z: 1.08 }]] });

// Z5 geniş: SIÇRAMA 1922. Sessizlikte sayfa geçişi; "bin dokuz yüz"de yıl damgası; "afişlerdeki"de afiş duvara yapışır, "Emilia"da ad belirir
plan('Z5', 'C04-0.75', 'genis', (R, st) => {
  const t = st.t;
  R.kat(0, .3, 0); R.tonGrad(YOL.rect(-400, -400, 2800, 1800), .5, .72, -100, 900);
  R.kat(1, .7, .8); R.ton(YOL.rect(-400, 120, 2800, 760), .4); for (let i = 0; i < 6; i++) { R.ton(YOL.rect(60 + i * 330, 200, 150, 220), .62); R.ton(YOL.rect(60 + i * 330, 520, 150, 220), .62); }
  R.ton(YOL.rect(-400, 880, 2800, 400), .3); for (let i = 0; i < 4; i++) { const x = 220 + i * 520; R.ton(YOL.rect(x - 6, 470, 12, 410), .12); R.ton(YOL.ell(x, 462, 26, 30), .9); }
  R.kat(2, 1, 1); SAHNE.afis(R, 1000, 500, 520, 700, 'EMILIA MARTY', EY(st, 'afis', .3), { adU: EY(st, 'ad', .2) });
  yilDamga(R, "PRAG · 1922", t, E_(st, 'yil'), E_(st, 'afis') + 1.6, { x: 400, y: 200 });
}, { tr: { type: 'zaman', dur: .6 }, eylem: [{ at: 'C04@bin', ad: 'yil', roi: [60, 90, 700, 220] }, { at: 'C04@afişlerdeki', ad: 'afis', roiW: [760, 160, 480, 680] }, { at: 'C04@emilya', ad: 'ad', roiW: [760, 480, 480, 220] }],
  kam: [['lt:0', { x: 960, y: 540, z: 1.0 }], [once('C04@afişlerdeki'), { x: 980, y: 520, z: 1.05 }], ['C04@ünlü-0.4', { x: 1000, y: 520, z: 1.12 }]] });

// Z6 orta: sahne; "sahneden"de öne çıkar, "elli"de perde iki kez kapanıp açılır (tekrar), "selama"da eğilir (kol kalkmaz)
plan('Z6', 'C04@ünlü-0.3', 'orta', (R, st) => {
  const t = st.t, ft = fT(t), s2 = { ...st, t: ft };
  const tp = E_(st, 'perde'), pu = t - tp, perde = pu > 0 && pu < .5 ? Math.sin(pu / .5 * Math.PI) * .32 : 0;   // kısa ve yarım: eğilmeyi örtmez (Tur 3 bulgu 5)
  R.kat(0, .6, 0); SAHNE.sahne(R, t, 0);
  R.kat(1, 1, 1); const on = EY(s2, 'one', .5), eg = EY(s2, 'selam', .3) * (1 - EY({ ...s2, t: ft - .7 }, 'selam', .3));
  R.kisi({ ...ELINA, donem: '1920', x: 960, y: 840 + on * 20, boy: 560 + on * 30, f: -1, egim: .5 * eg, basEgim: .25 * eg, kolO: [.1, .2], kolA: [.05, .2] });
  R.kat(2, .9, .8); const w = 820 * perde; if (w > 2) { R.ton(YOL.rect(160, 40, w, 820), .22); R.ton(YOL.rect(1760 - w, 40, w, 820), .22); }
  R.kat(3, 1.2, .6); R.ton(YOL.rect(-400, 900, 2800, 400), .1, 1, { kenar: false }); for (let i = 0; i < 12; i++) R.ton(YOL.ell(-100 + i * 190, 1000, 70, 60), .08);   // seyirci başları (arkadan, ön planda)
}, { eylem: [{ at: 'C04@sahneden', ad: 'one', roiW: [820, 280, 280, 600] }, { at: 'C04@elli', ad: 'perde', roiW: [160, 100, 400, 700], p: .9 }, { at: 'C04@selama', ad: 'selam', roiW: [820, 280, 280, 400] }],
  kam: [['lt:0', { x: 960, y: 520, z: 1.04 }], [once('C04@selama'), { x: 960, y: 520, z: 1.1 }], ['C04@çıkıyor+0.6', { x: 960, y: 530, z: 1.06 }]] });
