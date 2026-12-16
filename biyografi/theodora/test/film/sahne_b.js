// B. Kumda üç kız (P011-P021; P009-P010 kancada). Gerçek zaman: zaman/film.js. Üst düzey adlar B_ önekli.
// Kararlar: üç kız oturur (taşta, dizler karnında, yana bacaklı = Theodora, kurdele onda), P019a'da Theodora adıyla ayağa kalkar (merkez, Neon sesli kanca).
// Ölüm dili yatma (Sabit 4, 13 Aralık): KAGIT.yat, 0,5 sn, tek parça açık iz.
'use strict';
// çelenk kuşağı (P010'daki satır içi çizim; kancadaki celenk() R.ton'a parça listesi verdiği için kullanılmıyor)
function B_celenk(R, k, a) { const [bx, by] = k.bas, r = k.boy * .066; for (let i = 0; i < 9; i++) { const v = i / 8; R.ton(YOL.ell(bx + (v - .5) * r * 1.9, by - r * .55 + Math.pow(Math.abs(v - .5), 1.5) * r * .8, r * .3, r * .16, (v - .5) * 1.4), lerp(.3, .86, a), 1, { kenar: false }); } }
// uzak tribün kalabalığı: küçük baş-omuz figür sıraları (KALABALIK.serit küçük boyda kutu blok okunuyordu). v: ton (null: koyu kâğıt), egim: öne eğilme (0..1)
function B_tribun(R, y0, n, dy, s0, tohum, o = {}) { const fig = []; for (let k = 0; k < n; k++) for (const F of figurSirasi([[o.x0 ?? -800, y0 + k * dy + (o.egim || 0) * 8], [o.x1 ?? 2800, y0 + k * dy + (o.egim || 0) * 8]], s0 + k * (o.ds ?? .6), tohum + k, { sik: 1.7 + (k % 3) * .35, yj: 1.2, bas: true, bosluk: .3, kol: .05 })) fig.push(F);   // dağınık: boy, aralık ve yükseklik farkı (düz sıra saf okunur; Neon)
  if (o.v != null) for (const F of fig) R.ton(F.P, o.v, 1, { kenar: false }); else R.koyu({ l: fig.map(F => F.P) }, { pay: 2, payA: .3 }); }
// çocuk kız tam boy (imza atkı ton olarak: çocuklukta tek mor kurdele; Sabit 2)
function B_kizDur(R, o) { const k = KISI.yap({ ...KIZ, imza: 'atki', ...o }); R.koyu(k.koyu); for (const q of k.vurgu.l) R.ton(q, .62, 1, { kw: 2 }); kurdele(R, k, o.f ?? 1, o.kurd ?? 1); return k; }
// elde tutulan çelenk: yapraklı halka + iki küçük el (koyu); a: ışık
function B_elCelenk(R, [x, y], w, a) { R.kat(3, 1, 0); for (let i = 0; i < 12; i++) { const an = i / 12 * TAU; R.ton(YOL.ell(x + Math.cos(an) * w * .5, y + Math.sin(an) * w * .2, w * .14, w * .07, an + 1.4), lerp(.3, .86, a), 1, { kenar: false }); }
}   /* eller kalktı: çelenk uçlarında kopuk boncuk okunuyordu (Neon v4); çelenk kucakta, eli örter */
/* ayı kafesin içinde kalsın (Neon v4: baş çerçeveden taşıyordu): x'i kafes iç sınırına kıstır */
const B_ayiX = (x, kx, kw, s) => clamp(x, kx + s * .9 + 20, kx + kw - s * .9 - 20);
// etiket arkası (Neon film v1: YEŞİLLER/MAVİLER kalabalığın üstünde karışıyordu): yazıdan biraz geniş, yumuşak kenarlı, yarı saydam koyu şerit (ekran katmanı; y > 880 bandına girmez)
function B_etiketZemin(ctx, s, x, y, a, px) { if (a <= 0) return; ctx.save(); ctx.font = YAZI.font(px); ctx.letterSpacing = '4px'; const w = ctx.measureText(trBuyuk(s)).width + px * 1.3, h = px * 1.25;
  ctx.globalAlpha = clamp(a); ctx.filter = `blur(${Math.round(px * .22)}px)`; ctx.fillStyle = 'rgba(26,18,12,.5)'; ctx.beginPath(); ctx.roundRect(x - w / 2, Math.min(y, 880 - h) - h / 2, w, h, h * .4); ctx.fill(); ctx.restore(); }
const B_ER = { cins: 'e', yas: .5, donem: '532' }, B_KAD = { cins: 'k', yas: .5, donem: '532' };
// üç oturan kız (P010 ile aynı düzen). x0: ortadaki kızın x'i, y: kum hizası, s: ölçek (1 = P010 boyu), cel: çelenk ışığı 0..1. Döner: [taşta, dizKarın, Theodora]
function B_kizlar(R, t, x0, y, s, o = {}) {
  const f = o.f ?? 1, kat = o.kat ?? 2;
  R.kat(kat, o.p ?? 1, .8); R.ton(YOL.rect(x0 - f * 520 * s - 130 * s, y - 95 * s, 260 * s, 95 * s), .5, 1, { kw: 3 }); R.ton(YOL.rect(x0 - f * 520 * s - 140 * s, y - 104 * s, 280 * s, 16 * s), .6, 1, { kw: 2 });   // alçak taş
  temasGolge(R, x0 - f * 520 * s, y + 4 * s, 140 * s, 16 * s); temasGolge(R, x0 + f * 70 * s, y + 4 * s, 170 * s, 14 * s); temasGolge(R, x0 + f * 420 * s, y + 4 * s, 150 * s, 16 * s);
  const k1 = R.kisi({ ...KIZ, x: x0 - f * 520 * s, y: y - 95 * s + .3 * 560 * s * .6, boy: 560 * s, f, poz: 'otur', basEgim: .1 + .08 * Math.sin(t * 1.1), ruzgar: .15 * Math.sin(t * 1.9), golge: false, oturak: false });
  const k3 = o.theo === false ? null : dizKalkik(R, x0 - f * 40 * s, y + 2 * s, 420 * s, f, t); if (k3) kurdele(R, k3, f);   // Theodora ortada (merkez, Neon B–D v1)
  const k2 = dizKarin(R, x0 + f * 420 * s, y + 2 * s, 400 * s, -f, t);
  if (o.elde) { const c = o.elde; B_elCelenk(R, [k1.bas[0] + f * k1.boy * .1, k1.bas[1] + k1.boy * .36], 92 * s, c); B_elCelenk(R, [x0 - f * 40 * s + f * .27 * 420 * s, y - .33 * 420 * s], 92 * s, c); B_elCelenk(R, [x0 + f * 420 * s - f * .28 * 400 * s, y - .26 * 400 * s], 92 * s, c); }   // ellerde çelenk (B02)
  return [k1, k3, k2]; }

// P011 (yakın → geniş): kızların arkasından, baş hizasında üç çelenkli baş; `çelenkler`de çelenkler yandan güneş alır; `yere`de geri çekilip yükselirken tribündeki başlar aşağıya, kızlara döner
pf('P011', (R, st) => { const t = st.t, c = clamp((st.t - E_(st, 'celenkler') + .5) / .6), y = ey(st, 'yere', .7);   /* çelenk ışığı sözcükten 0,5 sn önce (Neon v2) */
  R.havuz(700, 560, 1300, { kar: .4, isi: .14, renk: '255,214,160' }); R.kenarIsik({ katlar: [2], d: 5, r: 1500, a: .35 + .6 * c, x: -200, y: 520 });
  if (LV_kumDuzey(R, st, t, { tribun: 'yok', zy: 560 }) && LEVHA_ACIK) {   // levha: tribün basamakları; sıralar basamak çizgilerinde, merdivende kimse yok
    const lo = lvKum(560), ys = lvTribunSira(lo, 6, 132, 20); R.kat(0, .3, 0); const fig = [];
    ys.forEach((yy, k) => { for (const F of figurSirasi([[-800, yy + y * 8], [2800, yy + y * 8]], 9 + k * .8, 120 + k, { sik: 1.7 + (k % 3) * .35, yj: 1.2, bas: true, bosluk: .3, kol: .05 })) if (!lvMerdivende(lo, F.x)) fig.push(F); });
    R.koyu({ l: fig.map(F => F.P) }, { pay: 2, payA: .3 }); }
  else { R.kat(0, .3, .3); B_tribun(R, 260, 5, 52, 9, 120, { egim: y, ds: .8 });   // dolu Yeşiller tribünü; `yere`de sıralar bir kâğıt boyu aşağı, kızlara eğilir
  R.sis(.3, '214,198,170'); }
  const ks = B_kizlar(R, t, 980, 1010, 1, { f: 1, elde: c });   // önden (merkez: ellerdeki çelenkler görünsün)
  R.kat(3, 1, 0); for (const k of ks) if (k) B_celenk(R, k, c);
  R.kat(5, 1.1, 0); HIPO.kumTozu(R, t, 640, 900, .8);
}, { celenkler: [560, 380, 900, 260], yere: [0, 160, 1920, 330] },
  [[0, { x: 960, y: 760, z: 1.9 }], ['@celenkler+0.6', { x: 960, y: 750, z: 1.8 }], ['@yere-0.4', { x: 960, y: 520, z: 1.25 }, E.io2], [1, { x: 960, y: 500, z: 1.0 }]]);

// P012 (orta → geniş): ayı kafesinin önü; baba tam boy; `ölmüş`te yatar (Sabit 4), taban izi; `ayı`da ayı ize döner
pf('P012', (R, st) => { const t = st.t, o = ey(st, 'olmus', .5, E.lin), a = ey(st, 'ayi', .5);
  R.havuz(820, 500, 1100, { kar: .45, isi: .14, renk: '255,222,170' }); R.kenarIsik({ katlar: [2, 4], d: 5, r: 1300, a: .8, x: 200, y: 200 });
  LV_kumDuzey(R, st, t, { tribun: 'soluk', zy: 560 });
  R.kat(2, 1, .7); HIPO.kafes(R, 980, 930, 620, 420); const bx = 1260 + Math.sin(t * .9) * 160;
  HIPO.ayi(R, B_ayiX(a > 0 ? lerp(bx, 1100, a) : bx, 980, 620, 200), 920, 200, a > .3 ? -1 : (Math.cos(t * .9) > 0 ? 1 : -1), a > 0 ? t * .2 : t * .7);
  R.koyu(YOL.rect(1000, 640, 14, 40), { pay: 2 }); R.koyu({ l: [YOL.ell(1007, 700, 18, 18), YOL.rect(1001, 712, 12, 60), YOL.rect(1001, 760, 26, 10)] }, { pay: 2 });   // kanca + anahtar
  const baba = KISI.yap({ ...B_ER, x: 700, y: 950, boy: 620, f: 1, basEgim: .03 * Math.sin(t * .7) });
  KAGIT.yat(R, [...baba.koyu.l], [700, 950], o, { iz: HIPO.tabanIz(700, 948, 120, 20, 4), izTaban: true, izKat: 1, ustKat: 3, yan: .25 });
}, { olmus: [480, 300, 440, 680], ayi: [1080, 700, 300, 240] },
  [[0, { x: 860, y: 600, z: 1.14 }], ['@olmus+0.6', { x: 860, y: 600, z: 1.1 }], [1, { x: 900, y: 560, z: .96 }]]);

// P013 (orta → yakın): kafesin önü, anne gölgede; `evlenip`te üvey baba ışığa; `kurtarmaya`da anne kapıya yürür, anahtar ışık alır;
// itme: kafes kapısının yanı, göğüs hizası: solda seki, kese ve üçüncü adamın yen ağzı; `rüşvetle`de kese gölgeye kayar; `gitmiş`te anahtar kancadan üçüncü adamın askısına
pf('P013', (R, st) => { const t = st.t, ev = ey(st, 'evlenip', .6), ku = ey(st, 'kurtarmaya', 1.0, E.io2), ru = ey(st, 'rusvetle', .6, E.io2), gi = ey(st, 'gitmis', .6, E.io2);
  R.havuz(lerp(1250, 900, ku), 560, 900, { kar: .5, isi: .14, renk: '255,222,170', parla: { x: 1007, y: 735, r: 60, a: .5 * ku * (1 - gi) } });
  LV_kumDuzey(R, st, t, { tribun: 'soluk', zy: 520 });
  R.kat(2, 1, .7); HIPO.kafes(R, 1060, 930, 600, 420); HIPO.ayi(R, B_ayiX(1360 + Math.sin(t * .8) * 140, 1060, 600, 200), 920, 200, Math.cos(t * .8) > 0 ? 1 : -1, t * .7);
  R.koyu(YOL.rect(1052, 690, 22, 30), { pay: 2 });   /* kilit: kafes çerçevesine bitişik (havada kalan dikey parça okunuyordu) */
  // seki, kese, üçüncü adam (solda gölgede; yalnız yen ağzı ve gövde kenarı kadraja girer)
  R.kat(3, 1, .8); R.ton(YOL.rect(600, 760, 300, 26), .46, 1, { kw: 3 }); R.ton(YOL.rect(610, 786, 280, 160), .36, 1, { kw: 3 });
  const kx = lerp(560, 760, ru); /* başkası keseyi sekiye bırakır (merkez: rüşveti veren görünsün) */ R.koyu({ l: [YOL.sp([[kx - 58, 760], [kx - 62, 742], [kx - 46, 722], [kx - 24, 716], [kx - 30, 704], [kx - 18, 696], [kx - 4, 704], [kx + 6, 694], [kx + 22, 700], [kx + 18, 714], [kx + 44, 720], [kx + 60, 738], [kx + 56, 760], [kx + 20, 764], [kx - 20, 762]], true, .9)] }, { pay: 3 });   /* torba: yayvan, buruşuk; ağız toplanmış ve bağlı, boğaz yok (çömlek okunmasın) */ R.cizgi(YOL.sp([[kx - 14, 694], [kx, 699], [kx + 14, 694]], false, .8), 4, .62, .9);    /* kese: boğazı bağlı, ağzı püsküllü; yanında iki sikke (Neon v2: kapaklı tabak ya da çan okunuyordu) */
  const adam = KISI.yap({ ...B_ER, x: 470, y: 950, boy: 640, f: 1 }); R.koyu(adam.koyu);   // üçüncü adam (gölgede)
  { const g = R.g(); R.ton(YOL.rect(0, 0, 1, 1), .5, 0); g.save(); g.fillStyle = `rgba(20,14,8,${.35 * (1 - ru)})`; g.fillRect(-400, 300, 860, 900); g.restore(); }   // sol gölge `rüşvetle`de çekilir
  // anahtar: kancada → `gitmiş`te üçüncü adamın göğüs askısına kayar
  const ax = lerp(1007, 520, gi), ay = lerp(700, 640, gi); R.koyu({ l: [YOL.ell(ax, ay, 18, 18), YOL.rect(ax - 6, ay + 12, 12, 60), YOL.rect(ax - 6, ay + 60, 26, 10)] }, { pay: 2 });
  // anne (sağ, gölgede) ve üvey baba (`evlenip`te ışığa)
  R.kat(4, 1, .8); R.kisi({ ...B_KAD, x: lerp(1560, 1180, ku), y: 950, boy: 600, f: -1, poz: ku > 0 && ku < 1 ? 'yuru' : 'dur', faz: ku * 1.2, go: Math.sin(ku * Math.PI), golge: false });
  R.kisi({ ...B_ER, yas: .55, x: lerp(1800, 1680, ev), y: 950, boy: 640, f: -1, poz: ev > 0 && ev < 1 ? 'yuru' : 'dur', faz: ev * .6, go: Math.sin(ev * Math.PI), golge: false });
  { const g = R.g(); R.ton(YOL.rect(0, 0, 1, 1), .5, 0); g.save(); g.fillStyle = `rgba(20,14,8,${.45 * (1 - ev)})`; g.fillRect(1600, 300, 800, 900); g.restore(); }   // sağ gölge `evlenip`te açılır
}, { evlenip: [1500, 300, 420, 700], kurtarmaya: [900, 560, 500, 300], rusvetle: [520, 640, 320, 160], gitmis: [460, 560, 620, 200] },
  [[0, { x: 1100, y: 600, z: 1.0 }], ['@kurtarmaya+0.9', { x: 1080, y: 600, z: 1.04 }], ['@rusvetle-0.5', { x: 780, y: 730, z: 2.0 }, E.io2], [1, { x: 760, y: 720, z: 2.1 }]]);

// P014 (geniş → orta; P014 + P015): tribün önden: üstte şehir siluetinden başlayıp tribün dibine iniş. `herkes`te sis kalkar, tribün dolar;
// `tutar`da kümeler dalgalanır; `Yeşiller`de solda çizgili flamalar açılır (etiket); `Maviler`de sağda düz koyu flamalar (etiket); `Yeşillerin`de kafesin üstünde çizgili flama
pf('P014', (R, st) => { const t = st.t, he = ey(st, 'herkes', .7), tu = ey(st, 'tutar', .6), y1 = ey(st, 'yesiller', .5), m1 = ey(st, 'maviler', .5), y2 = ey(st, 'yesillerin', .6);
  R.havuz(960, 260, 1400, { kar: .4, isi: .12, renk: '255,226,180' }); R.kenarIsik({ katlar: [2, 3], d: 4, r: 1300, a: .6, x: 960, y: -300 });
  R.kat(0, .25, 0); R.ton(YOL.rect(-800, -900, 3600, 3000), .5, 1, { kenar: false });
  { const r = rng(4); const yol = YOL.P(q => { q.moveTo(-800, -40); let x = -800; while (x < 2800) { const w = 90 + r() * 200, hh = 30 + r() * 90; q.lineTo(x, -40 - hh); if (r() < .5) q.lineTo(x + w * .5, -40 - hh - w * .14); q.lineTo(x + w, -40 - hh); x += w + r() * 30; } q.lineTo(2800, 0); q.lineTo(-800, 0); q.closePath(); });
    R.ton(yol, .3, 1, { kw: 3 }); R.sis(.3, '214,198,170'); }   // şehir siluetinin çatıları; koyu bant mektup kutusu gibi okunuyordu (kubbe ve sütun yok)
  R.kat(1, .45, 0); R.ton(YOL.rect(-800, 0, 3600, 860), .44, 1, { kenar: false });
  const lv = LEVHA_ACIK && levha(R, st, 'kum', LV.P014);   // levha: tribün basamakları ve kapılı duvar; üst tribün sıraları basamak çizgilerinde
  if (lv) { R.kat(1, .45, .3); const ys = lvTribunSira(LV.P014, 6, 128, 20), fig = []; ys.forEach((yy, k) => { for (const F of figurSirasi([[-800, yy], [2800, yy]], 10 + k, 150 + k, { sik: 1.7 + (k % 3) * .35, yj: 1.2, bas: true, bosluk: .3, kol: .05 })) if (!lvMerdivende(LV.P014, F.x)) fig.push(F); }); R.koyu({ l: fig.map(F => F.P) }, { pay: 2, payA: .3 }); }
  else { for (let k = 0; k < 11; k++) R.ton(YOL.rect(-800, 20 + k * 72, 3600, 9), .34, 1, { kenar: false });
  R.kat(1, .45, .3); B_tribun(R, 60, 6, 72, 10, 150, { ds: 1 }); }   // üst tribün (uzak)
  R.sis(.55 - .4 * he, '214,198,170');
  const dal = tu > 0 ? .6 * Math.max(0, 1 - (st.t - E_(st, 'tutar')) / 2.5) : 0;
  R.kat(2, .8, .6); for (let k = 0; k < 3; k++) { KALABALIK.serit(R, { y: 520 + k * 130, x0: -200, x1: 820, s: 16 + k * 4, tohum: 10 + k, t, dalga: dal, sopa: .25, dagink: true }); KALABALIK.serit(R, { y: 520 + k * 130, x0: 1100, x1: 2120, s: 16 + k * 4, tohum: 20 + k, t, dalga: dal, sopa: .25, dagink: true }); }
  if (!lv) { R.kat(1, .8, .3); R.ton(YOL.rect(-800, 830, 3600, 600), .7, 1, { kenar: false }); }   // arena kumu (levhada var)
  R.kat(3, 1, .7); const r = rng(3);
  for (let i = 0; i < 6; i++) HIPO.flama(R, 60 + i * 130 + r() * 30, 560 + (i % 2) * 60, 180 * (.55 + .45 * y1), -.3 - r() * .2, 'cizgili', t, y1, { yon: -1, kirlangic: true });
  for (let i = 0; i < 6; i++) HIPO.flama(R, 1150 + i * 130 + r() * 30, 560 + (i % 2) * 60, 180 * (.55 + .45 * m1), .3 + r() * .2, 'duz', t, m1);
  if (!/^B05/.test(window.WARP_AD || '')) { R.kat(4, 1.1, .8); HIPO.kafes(R, 240, 1000, 380, 210); }   /* yeniden kurgu: B05 tek başına (isyanın içinde) kullanılırken ayı kafesi yok (Neon: anlamsız) */
  R.kat(4, 1.1, .8); if (!/^B05/.test(window.WARP_AD || '')) HIPO.ayi(R, B_ayiX(380 + Math.sin(t * .8) * 80, 240, 380, 130), 990, 130, Math.cos(t * .8) > 0 ? 1 : -1, t * .6); HIPO.flama(R, 440, 780, 170, -.3, 'cizgili', t, y2, { yon: -1 });
}, { herkes: [0, 0, 1920, 600], tutar: [100, 300, 1700, 400], yesiller: [0, 300, 860, 500], maviler: [1100, 300, 820, 500], yesillerin: [140, 500, 600, 420] },
  [[0, { x: 960, y: 200, z: 1.0 }], ['@tutar-0.4', { x: 960, y: 420, z: 1.0 }, E.io2], ['@yesiller+0.2', { x: 960, y: 600, z: 1.08 }, E.io2], [1, { x: 960, y: 610, z: 1.14 }]],
  { ust: (ctx, st) => { const a1 = clamp((st.t - E_(st, 'yesiller')) / .25) * clamp((E_(st, 'yesiller') + 2.6 - st.t) / .25), M0 = /^B05/.test(window.WARP_AD || '') ? Math.min(E_(st, 'maviler'), window.CUES.B06.s - .2 - 1.6) : E_(st, 'maviler'), a2 = clamp((st.t - M0) / .25) * clamp((M0 + 2.4 - st.t) / .25);   /* yeniden kurgu (Neon): B05 kesmeyle bitiyor, MAVİLER ≥ 1,6 sn görünsün */
    B_etiketZemin(ctx, 'Yeşiller', 380, 200, a1, 64); B_etiketZemin(ctx, 'Maviler', 1500, 200, a2, 64);
    etiket(ctx, 'Yeşiller', 380, 200, a1, { px: 64, align: 'center', golge: 'rgba(0,0,0,.6)' }); etiket(ctx, 'Maviler', 1500, 200, a2, { px: 64, align: 'center', golge: 'rgba(0,0,0,.6)' }); } });

// P016 (geniş → orta → geniş; P016 + P017 + P018): arena kenarı boyunca tek yanal kayma (dünya 0-5600).
// 0-1900: kızlar kumda (yandan), Yeşil sıra sağa yürür; `kızlara`da sıranın gölgesi kızlara düşer; `geçiyor`da önlerinden geçer.
// 2000-3700: tribün dibi; Mavi figür (askıda anahtar) ve üvey baba; `Maviler`de Mavi figür ışığa adım atar, flaması açılır; `iş`te anahtar üvey babaya geçer.
// 3800-5600: Mavilerin kafesi; `ayı`da ayı öbür köşeye yürür; `ölmüş`te ışık kafesin dışına: boş kanca ve kumda taban izi (bakıcı).
pf('P016', (R, st) => { const t = st.t, kz = ey(st, 'kizlara', .6), ge = ey(st, 'geciyor', 1.6, E.lin), mv = ey(st, 'maviler', .5), is = ey(st, 'is', .7, E.io2), ay = ey(st, 'ayi', 1.0, E.io2), ol = ey(st, 'olmus', .6);
  const lt = st.t - st.at;
  R.havuz(lerp(lerp(900, 2900, clamp(lt / 4)), 4900, clamp((lt - 5) / 2.5)), 520, 1300, { kar: .42, isi: .12, renk: '255,222,170', parla: { x: 5080, y: 900, r: 120, a: .55 * ol } });
  R.kat(0, .3, 0); R.ton(YOL.rect(-800, -600, 7400, 2400), .5, 1, { kenar: false });
  R.kat(1, .5, .3); R.ton(YOL.rect(-800, 230, 7400, 340), .4, 1, { kenar: false }); for (let k = 0; k < 6; k++) R.ton(YOL.rect(-800, 230 + k * 48, 7400, 6), .32, 1, { kenar: false });
  for (let k = 0; k < 5; k++) KALABALIK.serit(R, { y: 270 + k * 48, x0: -700, x1: 6400, s: 9 + k * .6, tohum: 200 + k, t, dagink: true, ton: .36 });
  R.ton(YOL.rect(-800, 540, 7400, 34), .46, 1, { kw: 3 }); R.sis(.35, '214,198,170');
  R.kat(1, .7, .4); R.ton(YOL.rect(-800, 570, 7400, 1400), .74, 1, { kenar: false });
  // kızlar (yandan, küçük): P010 düzeni, ölçek .55
  B_kizlar(R, t, 880, 960, .55, { kat: 2 });
  // Yeşil sıra: soldan sağa yürür; gölgesi kızlara düşer
  { const sx = -500 + lt * 260; R.kat(2, 1, 0); const g = R.g(); g.save(); g.globalAlpha = .45 * kz; g.fillStyle = 'rgb(30,20,12)'; g.beginPath(); g.ellipse(sx + 420, 990, 520, 30, 0, 0, TAU); g.fill(); g.restore();
    R.kat(3, 1, .7); for (let i = 0; i < 5; i++) { const x = sx + i * 170, k = R.kisi({ ...B_ER, yas: .3 + i * .08, x, y: 1050, boy: 560, f: 1, poz: 'yuru', faz: lt * .9 + i * .23, golge: false }); if (i % 2 === 0) HIPO.flama(R, x + 34, 880, 250, .35, 'cizgili', t, 1, { kirlangic: true }); }   /* direk elden (Neon v3: direksiz süzülüyordu) */ }
  // tribün dibi: Mavi figür ve üvey baba (anahtar askıdan askıya)
  R.kat(3, 1, .8); const mx = 3150 - 80 * mv;
  R.kisi({ ...B_ER, yas: .45, x: mx, y: 980, boy: 620, f: -1, golge: false }); HIPO.flama(R, mx + 60, 900, 420, .28, 'duz', t, mv);   /* direk elden yukarı, bez baş hizasının üstünde (Neon v3: kısa bez bele yapışık gri dikdörtgen okunuyordu) */
  R.kisi({ ...B_ER, yas: .55, x: 2560, y: 980, boy: 640, f: 1, golge: false });
  /* Mavi figürün gölge dikdörtgeni kalktı (maske artığı okunuyordu); `Maviler`de adım ve flama açılışı yeter */
  { const ax = lerp(mx - 10, 2590, is), ay = 680 - Math.sin(is * Math.PI) * 30; R.kat(4, 1, .8); R.koyu({ l: [YOL.ell(ax, ay, 16, 16), YOL.rect(ax - 5, ay + 10, 10, 52), YOL.rect(ax - 5, ay + 52, 22, 9)] }, { pay: 2 }); }
  // Mavilerin kafesi, ayı, boş kanca ve iz (bakıcı; yatma değil: ölüm geçmişte, yalnız iz)
  R.kat(2, 1, .7); HIPO.kafes(R, 4150, 940, 640, 430); HIPO.ayi(R, B_ayiX(ay > 0 ? lerp(4500, 4250, ay) : 4500 + Math.sin(t * .8) * 120, 4150, 640, 210), 930, 210, ay > 0 ? -1 : (Math.cos(t * .8) > 0 ? 1 : -1), t * .7);
  R.ton(HIPO.tabanIz(5080, 1000, 130, 22, 6), .9, 1, { kw: 2 });   /* duvar boş: çengel izin üstünde asılı ip / darağacı okunuyordu (Neon v3) */
  R.kat(5, 1.1, 0); HIPO.kumTozu(R, t, 900, 1060, .7);
}, { kizlara: [300, 760, 1200, 300], geciyor: [400, 600, 1300, 500], maviler: [1300, 300, 560, 760], is: [700, 500, 900, 300], ayi: [600, 480, 900, 520], olmus: [1100, 640, 600, 420] },
  [[0, { x: 900, y: 640, z: 1.0 }], ['@geciyor+1.0', { x: 1300, y: 640, z: 1.0 }, E.io2], ['@maviler-0.3', { x: 2860, y: 640, z: 1.35 }, E.io2], ['@is+0.8', { x: 2900, y: 640, z: 1.38 }], ['@ayi-0.3', { x: 4600, y: 600, z: 1.0 }, E.io2], [1, { x: 4700, y: 600, z: 1.02 }]]);

// P019a (orta): Theodora (yana bacaklı, kurdele) `kızın`da atkısı rüzgârla açılır; `Theodora`da oturduğu yerden kalkar, yandan alçak güneş yalnız onun üstüne düşer
pf('P019a', (R, st) => { const t = st.t, k = ey(st, 'kizin', .6), th = ey(st, 'theodora', .7, E.io2);
  R.havuz(lerp(1300, 960, th), 560, lerp(600, 900, th), { kar: lerp(.65, .4, th), isi: lerp(.04, .2, th), renk: '255,214,160' }); R.kenarIsik({ katlar: [3], d: 6, r: 1300, a: lerp(.15, 1, th), x: -200, y: 600 });
  HIPO.kumDuzey(R, t, { tribun: 'soluk', zy: 520 });
  R.kat(3, 1, .9); const x = 960, y = 1000;
  if (th < .35) { const u = th / .35, s = dizKalkik(R, x, y, 560 * (1 + .1 * u), 1, t); kurdele(R, s, 1); }   // kalkışın ilk evresi: gövde doğrulur
  else { const u = (th - .35) / .65, boy = 820 * lerp(.74, 1, E.out2(u)); B_kizDur(R, { x, y, boy, f: 1, poz: 'dur', ruzgar: .12 + .2 * k * Math.sin(t * 2.3), basEgim: .04 * Math.sin(t) }); }
  temasGolge(R, x + 40, y + 4, 200, 16);
  R.kat(5, 1.1, 0); HIPO.kumTozu(R, t, 860, 1040, .6 + .4 * k);
}, { kizin: [700, 500, 560, 500], theodora: [700, 200, 560, 820] },
  [[0, { x: 960, y: 640, z: 1.0 }], [1, { x: 960, y: 600, z: 1.08 }]]);

// P019b (geniş): Gizli Tarih kaydı burada öğretilir. Kum düzeyi; `sahneyi`de kum belge zeminine döner; geri çekilme; `tarihçi`de kodeks kenarı; `Prokopios`ta kalem satır yazar
pf('P019b', (R, st) => { const t = st.t, s = ey(st, 'sahneyi', .8), k = ey(st, 'tarihci', .5), p = ey(st, 'prokopios', 1.0, E.lin);
  R.havuz(960, 520, 1400, { kar: .4, isi: .14, renk: '255,222,170' }); R.kenarIsik({ katlar: [2], d: 4, r: 1500, a: .7, x: -100, y: 560 });
  HIPO.kumDuzey(R, t, { tribun: 'soluk', zy: 600, p1: true });
  R.kat(1, 1, 0); if (s > 0) { for (let i = 0; i < 4; i++) for (let j = 0; j < 5; j++) R.resim('yazi', YAZI_KIRP, YOL.rect(0, 0, 1920, 1080), [i * 540 - (j % 2) * 230, j * 250, 540, 250], { mod: 'multiply', a: .26 * s }); BSET.belge(R, 120, 40, 1700, 1000, { a: .3 * s, tohum: 8 }); }
  R.kat(2, 1, .8); R.ton(YOL.rect(560, 905, 200, 80), .5, 1, { kw: 3 });
  R.kisi({ ...KIZ, x: 660, y: 905 + .3 * 420 * .6, boy: 420, f: 1, poz: 'otur', golge: false, oturak: false }); dizKarin(R, 1260, 990, 300, -1, t);
  B_kizDur(R, { x: 960, y: 990, boy: 600, f: -1, poz: 'dur', ruzgar: .1 * Math.sin(t * 2), kurd: 1.5 });   // ortada   // Theodora ayakta (P019a'da kalktı)
  R.kat(5, 1, .9); SAYFA.masa(R, 0, 0, 1920, 1080); SAYFA.kodeksKenar(R, 0, 0, 1080, t, { w: 260 });
  R.kat(6, 1, .9); SAYFA.satir(R, 300, 640, 420, p, .14); if (p > 0) SAYFA.kalem(R, 300 + 420 * p, 636, { L: 420, a: -.9 });   /* satır P020'deki yerinde başlar (Neon v6: kesmede sağ üstten sol üste atlıyordu) */
}, { sahneyi: [200, 200, 1500, 700], tarihci: [0, 0, 260, 1080], prokopios: [1360, 40, 460, 140] },
  [[0, { x: 960, y: 560, z: 1.15 }], ['@sahneyi', { x: 960, y: 560, z: 1.12 }], ['@tarihci', { x: 860, y: 540, z: .86 }, E.out3], [1, { x: 860, y: 540, z: .82 }]]);

// P020 (ayrıntı): kodeks sayfası yakından; belge zemininde üç kızın kesikleri; `çağdaşı`nda kalem sol kenarda kısa satır yazar (ortanca kızın hizasında durur); `nefret`te mürekkep damlası düşer, yayılır
pf('P020', (R, st) => { const t = st.t, c = ey(st, 'cagdasi', 1.0, E.lin), n = /^ekle F06/.test(window.WARP_AD || '') ? 0 : ey(st, 'nefret', .9);   /* yeniden kurgu: F06'ya araya girerken mürekkep damlası yok (yalnız satırlar ve kalem) */
  R.havuz(900, 480, 1200, { kar: .45, isi: .12, renk: '255,222,170' });
  R.kat(0, .5, 0); SAYFA.zemin(R, 140, 60, 1640, 960, 1, { v: .84 });
  R.kat(1, .6, .3); for (let i = 0; i < 9; i++) SAYFA.satir(R, 260, 160 + i * 56, 380 + (i * 97 % 260), 1, .3);   // okunmaz eski satırlar
  if (!/^ekle F06/.test(window.WARP_AD || '')) { R.kat(2, .8, .6); R.kisi({ ...KIZ, x: 900, y: 760 + .3 * 300 * .6, boy: 300, f: 1, poz: 'otur', golge: false, oturak: false }); dizKarin(R, 1320, 822, 210, -1, t); B_kizDur(R, { x: 1110, y: 822, boy: 420, f: -1, poz: 'dur', kurd: 1.5 }); }   /* yeniden kurgu: F06'ya araya girerken kızlar yok (merkez) */ /* P019b ile aynı kesik: düz koyu etek (Neon v6: kesmede pilili çizgiye geçiyordu) */   // ortada; kesikte de kurdele (merkez)   // kesikler (mor yok: sayfadaki kesik)
  R.kat(3, 1, .8); SAYFA.kodeksKenar(R, 140, 60, 960, t, { w: 140 });
  // `çağdaşı`: kısa satır, ortanca kızın kesiğinin hizasında durur
  R.kat(4, 1, .9); SAYFA.satir(R, 300, 640, 420 + 400 * c, 1, .14); if (c < 1) SAYFA.kalem(R, 300 + 420 + 400 * c, 636, { L: 420, a: -.9 });   /* P019b'nin yazdığı satırdan sürer */ else if (c >= 1 && n <= 0) SAYFA.kalem(R, 1120, 636 - 20 * Math.sin(t * 2), { L: 420, a: -.9 });   /* satır ve damla ortadaki Theodora'nın hizasında (Neon v2) */
  if (n > 0) { const r = 10 + 70 * E.out2(n); R.ton(YOL.ell(1120 - 40 * n, 700 + 120 * clamp(n * 2), r, r * .8), .14, .9, { kenar: false }); for (let i = 0; i < 5; i++) R.ton(YOL.ell(1120 + Math.cos(i * 1.3) * r * 1.3, 820 + Math.sin(i * 1.3) * r * .7, r * .25, r * .18), .16, .8 * n, { kenar: false }); }   // mürekkep damlası (siyah; kırmızı yok)
}, { cagdasi: [260, 560, 1100, 160], nefret: [1200, 620, 360, 320] },
  [[0, { x: 900, y: 600, z: 1.1 }], [1, { x: 980, y: 620, z: 1.22 }]]);

// P021 (yakın): tribün, iki kümenin sınırında yan yana iki flama sopası (solda çizgili açık, sağda düz koyu); `taraftarlığa`da iki flama birbirine doğru sallanır; `hastalığı`nda üstten koyu gölge kâğıdı kayar
pf('P021', (R, st) => { const t = st.t, ta = ey(st, 'taraftarliga', .7, E.io2), ha = ey(st, 'hastaligi', 1.0, E.io2);
  R.havuz(960, 380, 1100, { kar: .45, isi: .12, renk: '255,222,170' });
  R.kat(0, .3, 0); R.ton(YOL.rect(-800, -600, 3600, 2400), .44, 1, { kenar: false });
  R.kat(1, .6, .5); for (let k = 0; k < 3; k++) { KALABALIK.serit(R, { y: 500 + k * 180, x0: -400, x1: 900, s: 26 + k * 6, tohum: 300 + k, t, dalga: .15, dagink: true }); KALABALIK.serit(R, { y: 500 + k * 180, x0: 1020, x1: 2300, s: 26 + k * 6, tohum: 310 + k, t, dalga: .15, dagink: true }); }
  R.kat(3, 1, .8); const sw = Math.sin(ta * Math.PI) * .22 + ta * .08;
  HIPO.flama(R, 860, 1100, 640, -.32 + sw, 'cizgili', t, 1, { yon: -1, kirlangic: true }); HIPO.flama(R, 1060, 1100, 640, .32 - sw, 'duz', t, 1);
  if (ha > 0) { R.kat(5, 1.05, 0); const yy = lerp(-700, 0, ha); R.ton(YOL.sp([[-400, yy - 400], [2300, yy - 400], [2300, yy + 380], [1500, yy + 430], [700, yy + 400], [-400, yy + 440]], true, .7), .12, .62, { kw: 4 }); }   // gölge kâğıdı
}, { taraftarliga: [560, 80, 800, 700], hastaligi: [0, 0, 1920, 520] },
  [[0, { x: 960, y: 560, z: 1.0 }], [1, { x: 960, y: 540, z: 1.1 }]]);
