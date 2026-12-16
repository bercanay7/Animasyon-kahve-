// sahne_k.js: J'nin ikinci yarısı (P129-P139: Asya manastırı, gizli kitabın yolculuğu, iki portre, mozaik) ve K. Kefen (P140-P146), film 533,12-613,01 sn.
// pf() API (ortak.js); süre, ölçek ve çapalar zaman/film.js'ten. Bütün üst düzey adlar K_ önekli. D_ust, D_okre, D_kisi, D_yap (sahne_d.js), G_yuru (sahne_g.js) doğrudan çağrılır.
// Sabitler (cekim.md): 1 tempo, 2 VURGU (mor yalnız Theodora), 3 kit (yüz yok, el yok), 5 kayıt (Gizli = kodeks kenarı), 6 ekran yazısı, 7 hassasiyet.
// Merkez notları (bağlayıcı): P131-P133 dram ölçüsü: yumuşatılmaz, yöntem ve beden yok; pencere ve boşluk (açık kepenk, gece gölgesi). Düşen figür yok.
// P138 Ravenna: fotoğraf yok, kendi tesserae'miz; mor manto ve taç; yüz koyu taş; HALE YOK (başın arkasında halka, altın disk, parlak yay yok; altın yalnız alt yan şeritlerde).
// P141-P142 tiran: başı açık, yüzsüz, pelerin, düz kalkan; sur dişleri geniş ve alçak (direk yok). P136: iki portre aynı duvarda, aynı adamın kalemi.
'use strict';
const K_P = YOL;
const K_ust = (R, P, css, a = 1) => D_ust(R, P, css, a);
const K_rgb = (a, b, u) => `rgb(${a.map((x, i) => Math.round(lerp(x, b[i], clamp(u)))).join(',')})`;
const K_B = id => (FILMI[id] ? FILMI[id].bas : 0);
const K_k = (id, s) => s / FILMI[id].sure;   // plan içi saniye → kamera kesri
const K_u = (st, T, d, e = E.out3) => e(clamp((fT(st.t) - T) / d));   // mutlak T'den d sn ilerleme (sözcüksüz eylem)
// plan aralığındaki sözcüğün zamanı (çapası atılmış sözcükler; ekran yazısı)
const K_soz = (id, w, n = 0) => { const F = FILMI[id], k = katla(w); let i = 0; for (const x of (window.WORDS || [])) if (x.s >= F.bas - .05 && x.s < F.bas + F.sure && katla(x.w).startsWith(k)) { if (i++ === n) return x.s; } console.log('söz yok ' + id + '@' + w); return F.bas + F.sure / 2; };
// ton tuvaline serbest renk (bulanıklık isteğe bağlı)
function K_dol(R, P, renk, a = 1, blur = 0) { if (a <= .003) return; const g = R.g(); R.ton(K_P.rect(0, 0, 1, 1), .5, 0); g.save(); g.globalAlpha = clamp(a); g.fillStyle = renk; if (blur) g.filter = `blur(${blur}px)`; for (const p of (P.l || [P])) g.fill(p); g.restore(); }
const K_kemer = (x, yb, w, ust) => K_P.P(q => { q.moveTo(x, yb); q.lineTo(x, ust + w / 2); q.arc(x + w / 2, ust + w / 2, w / 2, Math.PI, 0); q.lineTo(x + w, yb); q.closePath(); });
const K_yap = (P, cx, cy, sc) => (sc === 1 ? P : yolMat(P, new DOMMatrix().translate(cx, cy).scale(sc).translate(-cx, -cy)));
// Gizli Tarih kaydı (Sabit 5): ekrana sabit kodeks kenarı (C_kayit ile aynı); a 0..1 (kalkarken sola kayar)
function K_kayit(R, t, a = 1) { if (a <= .01) return; R.kat(8, 0, .8); SAYFA.kodeksKenar(R, 118 - (1 - a) * 330, -30, 1140, t, { w: 150, tohum: 12 }); }
// damga (E_damga biçimi; çok satırlı)
function K_damga(ctx, satir, x, y, t, t0, t1, zemin) { if (t < t0 || t > t1) return; const u = clamp((t - t0) / .18), a = clamp((t1 - t) / .25), sc = lerp(1.3, 1, E.out2(u));
  ctx.save(); ctx.globalAlpha = a; ctx.translate(x, y); ctx.rotate(-.04); ctx.scale(sc, sc); ctx.font = '400 84px "Bebas Neue"'; ctx.letterSpacing = '4px'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  const L = satir.map(s => trBuyuk(s)), w = Math.max(...L.map(s => ctx.measureText(s).width)) + 56, h = 116 + (L.length - 1) * 86;
  if (zemin) { ctx.fillStyle = zemin; ctx.fillRect(-w / 2, -58, w, h); }
  ctx.strokeStyle = 'rgba(40,30,22,.9)'; ctx.lineWidth = 4; ctx.strokeRect(-w / 2, -58, w, h); ctx.lineWidth = 1.8; ctx.strokeRect(-w / 2 + 9, -49, w - 18, h - 18);
  ctx.fillStyle = 'rgba(40,30,22,.95)'; L.forEach((s, i) => ctx.fillText(s, 0, 4 + i * 86)); ctx.restore(); }
// alıntı ve sözcük yazısı (ikinci yazı karakteri: Cormorant italik; Türkçe küçük harf takımı tam). koyu: açık sayfa üstünde koyu mürekkep
function K_alinti(ctx, s, x, y, t, t0, t1, o = {}) { if (t < t0 || t > t1) return; const a = clamp((t - t0) / .22) * clamp((t1 - t) / .3), px = o.px || 80;
  etiket(ctx, s, x, y, a, { font: `italic 600 ${px}px "Cormorant Garamond"`, align: 'center', ls: 1, px, renk: o.koyu ? 'rgb(44,32,22)' : '#f1e8d4', golge: o.koyu ? 'rgba(255,246,226,.7)' : 'rgba(0,0,0,.7)' }); }

// ── deniz: ton geçişi + akan dalga çizgileri + okre parıltı ──
function K_deniz(R, t, y0, y1, o = {}) { const x0 = o.x0 ?? -900, x1 = o.x1 ?? 2900;
  R.tonGrad(K_P.rect(x0, y0, x1 - x0, y1 - y0 + 300), o.v0 ?? .52, o.v1 ?? .34, y0, y1);
  const r = rng(o.tohum || 3), n = o.n ?? 30, s = o.s ?? 1;
  for (let i = 0; i < n; i++) { const d = Math.pow(r(), 1.3), yy = y0 + 6 * s + d * (y1 - y0), w = (40 + d * 260 + r() * 60) * s, sp = 10 + r() * 14, x = x0 + r() * (x1 - x0) + ((t * sp + r() * 80) % 80) * s - 40 * s;
    R.cizgi(K_P.sp([[x, yy], [x + w * .5, yy - (2 + d * 5) * s], [x + w, yy]], false, .8), (1.4 + d * 2.6) * s, o.vc ?? .68, .5); }
  if (o.okre) for (let i = 0; i < 12; i++) { const xx = o.okre[0] + (r() - .5) * o.okre[2], yy = y0 + 10 * s + r() * (o.okre[3] ?? 80) * s; okre(R, K_P.ell(xx + Math.sin(t * 1.6 + i) * 8 * s, yy, (14 + r() * 30) * s, 2.2 * s), (o.okre[4] ?? 1) * (.5 + .4 * Math.sin(t * 2.2 + i * 1.7))); }
}

// ── saray (P129 uzakta, P130 avluda): uzun alçak cephe, korniş, alçak alınlık, kemerli pencereler ve revak; kubbe, kule ve haç yok. Tasarım koordinatı P130 (taban 712) ──
const K_sarayYol = (ox, oy, s) => K_P.poly([[160, 712], [160, 470], [260, 470], [260, 360], [780, 360], [960, 326], [1140, 360], [1660, 360], [1660, 470], [1760, 470], [1760, 712]].map(([x, y]) => [ox + x * s, oy + y * s]));
function K_saray(R, ox, oy, s, isik = .5) { const X = v => ox + v * s, Y = v => oy + v * s, v = lerp(.2, .48, isik);
  R.ton(K_sarayYol(ox, oy, s), v, 1, { kw: Math.max(2, 3 * s) });
  R.ton(K_P.rect(X(240), Y(350), 1440 * s, 14 * s), v + .1, 1, { kenar: false });
  for (let i = 0; i < 12; i++) R.ton(K_kemer(X(322 + i * 112), Y(486), 50 * s, Y(404)), lerp(.08, .14, isik), 1, { kenar: false });   // üst pencereler
  for (let i = 0; i < 8; i++) R.ton(K_kemer(X(330 + i * 170), Y(712), 104 * s, Y(566)), .08, 1, { kenar: false });   // revak
  if (isik > .01) K_dol(R, K_P.rect(X(160), Y(360), 520 * s, 352 * s), 'rgba(255,224,168,1)', .16 * isik);   // alçak yan güneş: sol kanat
}

// ── avlu (P130 ve P131'in iki yarısı; tek dünya, tasarım 1920×1080, s ölçek): gök, saray, manastır duvarı (yapıştırılır), avlu, kıyı, deniz, kadınlar ──
// o: { ox, oy, s, klip, p (paralaks [0..4]), sarayIsik, duvar 0..1 (yapışma), kapi 0..1 (1 kapalı), ek 0..1 (duvar bir kat yükselir), dalga 0..1 (kıyıya vurur), kad [{x,y,boy,f,u,a}], isik, karar }
const K_dboy = y => 140 + (y - 712) * 1.2;   // derinlikle boy (duvar dibinde küçük, önde büyük)
const K_KAD = [{ x: 760, y: 900, f: 1, g: 0, yas: .45 }, { x: 1030, y: 768, f: -1, g: .28, yas: .6 }, { x: 1290, y: 846, f: 1, g: .5, yas: .38 }, { x: 1590, y: 748, f: -1, g: .74, yas: .55 }].map(k => ({ ...k, boy: K_dboy(k.y) }));
const K_KAD2 = [{ x: 650, y: 770, f: 1, yas: .62 }, { x: 1150, y: 918, f: -1, yas: .42 }, { x: 1450, y: 812, f: 1, yas: .5 }, { x: 905, y: 828, f: -1, yas: .35 }].map(k => ({ ...k, boy: K_dboy(k.y) }));
const K_KAPI = { x: 470, w: 120, ust: 556, zy: 712 };
function K_avlu(R, t, o = {}) { const s = o.s ?? 1, ox = o.ox ?? 0, oy = o.oy ?? 0, X = v => ox + v * s, Y = v => oy + v * s, cl = o.klip, pp = o.p || [.3, .7, .85, 1, 1.05];
  const L = (k, gl) => { R.kat((o.kat ?? 0) + k, pp[k], gl); if (cl) R.klipYol(cl); }, B = () => { if (cl) R.klipBitir(); };
  L(0, 0); R.tonGrad(K_P.rect(X(-600), Y(-500), 3100 * s, 1212 * s), .62, .8, Y(0), Y(712)); B();
  L(1, .4); K_saray(R, ox, oy, s, o.sarayIsik ?? .5); B();
  L(2, .6); R.ton(K_P.rect(X(-600), Y(712), 3100 * s, 240 * s), .56, 1, { kenar: false });   // avlu zemini
  for (let k = 1; k < 5; k++) R.cizgi(K_P.poly([[X(-600), Y(712 + k * k * 12 + k * 8)], [X(2500), Y(712 + k * k * 12 + k * 8)]], false), 1.4 * s, .44, .5);
  for (let i = -10; i < 12; i++) R.cizgi(K_P.poly([[X(960 + i * 80), Y(712)], [X(960 + i * 170), Y(950)]], false), 1.4 * s, .44, .4);
  const du = o.duvar ?? 0;
  if (du > 0) { const sc = D_yap(du), cx = X(960), cy = Y(590), ek = o.ek || 0, top = 470 - 58 * ek, K = K_KAPI;
    const duvar = K_P.P(q => { q.moveTo(X(120), Y(712)); q.lineTo(X(120), Y(top)); q.lineTo(X(1800), Y(top)); q.lineTo(X(1800), Y(712)); q.lineTo(X(K.x + K.w), Y(712)); q.lineTo(X(K.x + K.w), Y(K.ust + K.w / 2)); q.arc(X(K.x + K.w / 2), Y(K.ust + K.w / 2), K.w / 2 * s, 0, Math.PI, true); q.lineTo(X(K.x), Y(712)); q.closePath(); });
    const A = clamp(du * 3);
    R.ton(K_yap(duvar, cx, cy, sc), .5, A, { kw: Math.max(2, 4 * s) });
    for (let j = 0; j < 6 + Math.ceil(ek * 2); j++) { const yy = 712 - 40 - j * 40; if (yy < top + 6) break; const xa = yy > K.ust - 10 ? [[120, K.x], [K.x + K.w, 1800]] : [[120, 1800]];
      for (const [a, b] of xa) R.cizgi(K_yap(K_P.poly([[X(a + 4), Y(yy)], [X(b - 4), Y(yy)]], false), cx, cy, sc), 1.4 * s, .38, .55 * A); }
    if (ek > 0) R.ton(K_yap(K_P.rect(X(120), Y(top), 1680 * s, 58 * ek * s), cx, cy, sc), .44, A, { kw: Math.max(2, 3 * s) });   // yeni kat (üst)
    R.ton(K_yap(K_P.rect(X(110), Y(top - 12), 1700 * s, 14 * s), cx, cy, sc), .62, A, { kenar: false });   // harpuşta
    R.ton(K_yap(K_P.P(q => { q.moveTo(X(K.x), Y(712)); q.lineTo(X(K.x), Y(K.ust + K.w / 2)); q.arc(X(K.x + K.w / 2), Y(K.ust + K.w / 2), K.w / 2 * s, Math.PI, 0); q.lineTo(X(K.x + K.w), Y(712)); q.closePath(); }), cx, cy, sc), lerp(.07, .8, o.kapiIsik || 0), A, { kenar: false });   // kapı ağzı (karanlık; Binalar'da içten açık okre)
    if ((o.kapiIsik || 0) > 0) { const ki = o.kapiIsik; R.ates(K_yap(K_P.P(q => { q.moveTo(X(K.x + 8), Y(712)); q.lineTo(X(K.x + 8), Y(K.ust + K.w / 2)); q.arc(X(K.x + K.w / 2), Y(K.ust + K.w / 2), (K.w / 2 - 8) * s, Math.PI, 0); q.lineTo(X(K.x + K.w - 8), Y(712)); q.closePath(); }), cx, cy, sc), .5, { a: .35 * ki });
      K_dol(R, K_yap(K_P.poly([[X(K.x), Y(712)], [X(K.x + K.w), Y(712)], [X(K.x + K.w + 110), Y(800)], [X(K.x - 90), Y(800)]]), cx, cy, sc), 'rgba(255,224,160,1)', .45 * ki, 3); }   // eşiğe düşen ışık
    const kp = o.kapi ?? 0, kw = lerp(26, K.w, kp);   // tek kanat: açıkken menteşede dar şerit, kapanınca ağzı örter
    R.ton(K_yap(K_P.poly([[X(K.x), Y(K.ust + 40)], [X(K.x + kw), Y(K.ust + 40 + (1 - kp) * 10)], [X(K.x + kw), Y(712 - (1 - kp) * 6)], [X(K.x), Y(712)]]), cx, cy, sc), lerp(.3, .36, kp), A, { kw: Math.max(1.5, 2 * s) });
    for (let i = 1; i < 4; i++) { const xx = K.x + kw * i / 4; R.cizgi(K_yap(K_P.poly([[X(xx), Y(K.ust + 46)], [X(xx), Y(706)]], false), cx, cy, sc), 1.2 * s, .22, .6 * A * kp); }   // kanat tahtaları (dikey; sürgü yok)
  }
  B();
  L(3, .6); for (const k of [...(o.kad || [])].sort((a, b) => a.y - b.y)) { if ((k.a ?? 1) <= .01) continue; const sc = k.sc ?? 1, kx = X(k.x), ky = Y(k.y), A = k.a ?? 1;
    temasGolge(R, kx, ky + 2 * s, k.boy * s * .09 * sc, 6 * s); const kk = KISI.yap({ cins: 'k', yas: k.yas ?? .5, donem: '532', sac: 'topuz', x: kx, y: ky, boy: k.boy * s * sc, f: k.f, poz: k.poz || 'dur', faz: k.faz || 0, go: k.go ?? 0, ruzgar: .12 * Math.sin(t * .9 + k.x), basEgim: k.bE ?? .04 });
    R.koyu(kk.koyu, { payA: (k.yeni ? .9 : .45) * A, renk: A < 1 ? `rgba(24,19,15,${A.toFixed(3)})` : undefined }); }   // yeni yapışan kâğıdın kesim payı belirgin   // iç çizgisiz kesik (rahibe/çarşaf okunmasın: omuz hattı ve topuz)
  B();
  L(4, .4); R.ton(K_P.rect(X(-600), Y(930), 3100 * s, 26 * s), .38, 1, { kw: Math.max(2, 3 * s) });   // kıyı taşı
  K_deniz(R, t, Y(950), Y(1080), { x0: X(-600), x1: X(2500), v0: .5, v1: .36, n: 18, s, tohum: 7 });
  const dl = o.dalga || 0; if (dl > 0 && dl < 1) { const up = Math.sin(Math.PI * clamp(dl * 1.25)), fo = clamp((dl - .25) / .75);
    const pts = []; for (let i = 0; i <= 16; i++) { const u = i / 16, x = -100 + u * 1300; pts.push([X(x), Y(985 - 52 * up * Math.sin(Math.PI * u) - 8 * Math.sin(u * 9 + t))]); } pts.push([X(1200), Y(1090)], [X(-100), Y(1090)]);
    R.ton(K_P.sp(pts, true, .7), .44, 1, { kw: 2 }); R.cizgi(K_P.sp(pts.slice(0, 17), false, .7), 6 * s, .9, .85 * (1 - fo * .6));   // dalga sırtı (kıyı boyunca)
    const r = rng(12); for (let i = 0; i < 22; i++) { const fx = -60 + r() * 1220, fy = 934 - r() * 26 * up - fo * 18 * r(), rr = (6 + r() * 12) * (1 - fo * .5); R.ton(K_P.ell(X(fx), Y(fy), rr * 1.6 * s, rr * .5 * s), .92, 1 - fo * .85, { kenar: false }); } }   // kıyı taşına sıçrayan köpük
  B();
}
// kadınların girişi (P130 `kadınlar`): kapıdan (karanlık ağız) çıkıp avluya dağılır; d: sözcükten beri sn
const K_GIRIS = [{ x0: 1180, y0: 912, x1: 700, y1: 760, g: 0, yas: .45 }, { x0: 1560, y0: 846, x1: 900, y1: 740, g: .3, yas: .6 }, { x0: 1860, y0: 900, x1: 1120, y1: 770, g: .55, yas: .38 }, { x0: 2060, y0: 800, x1: 1330, y1: 735, g: .8, yas: .55 }];
function K_kadGir(d) { const out = []; for (const k of K_GIRIS) { if (d < k.g) continue; const u = clamp((d - k.g) / 2.6), y = lerp(k.y0, k.y1, u), boy = K_dboy(y), w = G_yuru(k.x0, k.x1, u, boy);   /* kapıya doğru: sağ önden sola ve derine */
    out.push({ x: w.x, y, boy, f: -1, poz: 'yuru', faz: w.faz, go: 1, yas: k.yas }); } return out; }

// ── iki kitap, iki sayfa (P129-P131 tek dünya): solda temiz açık sayfa (Binalar), sağda koyu, lekeli, ipli kodeks sayfası (Gizli Tarih). Resimler: sol 70-910 × 300-770, sağ 1060-1870 × 300-770 ──
const K_SOL = { ox: 58, oy: 297, s: .45 }, K_SAG = { ox: 1048, oy: 297, s: .45 }, K_RSOL = [70, 300, 840, 470], K_RSAG = [1060, 300, 810, 470];
function K_sayfalar(R, t, o = {}) { const sg = o.sag ?? 1;
  R.kat(0, 1, 0); R.ton(K_P.rect(-900, -600, 3800, 2400), .2, 1, { kenar: false }); for (let i = 0; i < 12; i++) R.cizgi(K_P.sp([[-900, i * 130 - 200], [960, i * 130 - 186], [2900, i * 130 - 206]], false, .7), 3, .14, .5);   // masa
  R.kat(1, 1, .7); R.ton(K_P.rect(30, 40, 920, 1000), .93, 1, { kw: 5 }); for (let i = 0; i < 4; i++) SAYFA.satir(R, 120, 120 + i * 38, 700 - i * 90, 1, .62);   // sol: temiz sayfa
  if (sg <= 0) return; const M = new DOMMatrix().translate(1430, 540).scale(D_yap(sg)).translate(-1430, -540), T = q => yolMat(q, M), A = clamp(sg * 3);
  R.ton(T(K_P.rect(970, 40, 920, 1000)), .52, A, { kw: 5 }); { const r = rng(15); for (let i = 0; i < 14; i++) R.ton(T(K_P.ell(1080 + r() * 780, 70 + r() * 940, 20 + r() * 50, 14 + r() * 34, r())), .34, .6 * A, { kenar: false }); }   // sağ: kodeks sayfası, lekeler
  if (sg >= 1) { for (let i = 0; i < 4; i++) SAYFA.satir(R, 1110, 120 + i * 38, 680 - i * 80, 1, .2); SAYFA.kodeksKenar(R, 1040, 40, 1000, t, { w: 70, tohum: 14 }); } }
function K_cerceve(R, sag = 1) { R.cizgi(K_P.rect(...K_RSOL), 3, .3, .8); if (sag >= 1) R.cizgi(K_P.rect(...K_RSAG), 3, .12, .8); }
// Asya kıyısı ve saray (P129'un resmi; tasarım 1920×1080, s ölçekli, klipli)
function K_asya(R, t, o = {}) { const s = o.s, ox = o.ox, oy = o.oy, X = v => ox + v * s, Y = v => oy + v * s, M = pts => pts.map(([x, y]) => [X(x), Y(y)]), cl = o.klip, k0 = o.kat ?? 2, ol = o.ol || 0, yn = o.yn || 0, zy = 650, SS = .4, SX = 1086, SY = zy - 712 * SS;
  const L = k => { R.kat(k0 + k, 1, k ? .3 : 0); R.klipYol(cl); }, Bt = () => R.klipBitir();
  L(0); R.tonGrad(K_P.rect(X(-200), Y(-200), 2400 * s, 900 * s), .76, .62, Y(0), Y(560)); R.ton(K_P.poly(M([[620, 600], [860, 560], [1180, 532], [1520, 512], [1900, 522], [2300, 506], [2300, 620], [620, 620]])), .52, 1, { kenar: false });
  K_deniz(R, t, Y(560), Y(1080), { x0: X(-200), x1: X(2200), v0: .6, v1: .36, n: 24, s, tohum: 4 }); Bt();
  if (yn > 0) { L(1); const g = R.g(), Mr = new DOMMatrix([1, 0, 0, -1, 0, 2 * Y(zy)]), Pr = K_sarayYol(X(SX), Y(SY), SS * s); R.ton(K_P.rect(0, 0, 1, 1), .5, 0);
    for (let i = 0; i < 10; i++) { const y0 = Y(zy + 10 + i * 13), dx = Math.sin(t * 2.2 + i * 1.3) * (3 + i * 1.4) * s; g.save(); g.beginPath(); g.rect(X(1000), y0, 900 * s, 11 * s); g.clip(); g.translate(dx, 0); g.globalAlpha = .42 * yn * (1 - i / 12); g.fillStyle = 'rgb(58,44,32)'; g.fill(yolMat(Pr, Mr)); g.restore(); } Bt(); }
  L(2); R.ton(K_P.sp(M([[640, 662], [720, 622], [880, 600], [1060, 590], [1300, 588], [1600, 576], [1900, 580], [2200, 560], [2300, 570], [2300, 672], [640, 672]]), true, .6), .17, 1, { kw: 2 });   // koyu kıyı
  K_saray(R, X(SX), Y(SY), SS * s, .2 + .8 * ol); Bt(); }

// ═══ P129 (533,12; 3,09 sn) geniş: Boğaz'ın Asya kıyısı, kıyıda saray; kamera temiz sayfanın (Binalar) resmine yakın açılır, dalga kıpırdıyor. `olayı`nda saray alçak yan güneşle ışık alır;
// `iki`de (`iki kez`) kamera geri çekilir ve yanına ikinci sayfa (Gizli kitabın koyu kodeks sayfası) yapışır: aynı saray iki sayfada aynı anda; ardından yansımalar suya düşer ═══
pf('P129', (R, st) => { const t = st.t, ol = ey(st, 'olayi', .45, E.out3), ik = ey(st, 'iki', .35, E.out2), yn = K_u(st, E_(st, 'iki') + .25, .6, E.out2);
  R.palet('krem'); R.havuz(lerp(560, 960, ik), 520, lerp(900, 1600, ik), { kar: .32, isi: .1, renk: '255,226,180' });
  K_sayfalar(R, t, { sag: ik });
  K_asya(R, t, { ...K_SOL, klip: K_P.rect(...K_RSOL), kat: 2, ol, yn });
  if (ik > 0) { K_asya(R, t, { ...K_SAG, klip: K_P.rect(...K_RSAG), kat: 2, ol, yn }); R.kat(7, 1, 0); K_dol(R, K_P.rect(...K_RSAG), 'rgba(26,18,12,1)', .14 * clamp(ik * 3)); }
  R.kat(7, 1, 0); K_cerceve(R, ik);
}, { olayi: [360, 480, 360, 160], iki: [80, 305, 300, 130] },
  [[0, { x: 480, y: 540, z: 2.12 }], ['@iki', { x: 490, y: 540, z: 2.16 }, E.lin], ['@iki+0.45', { x: 960, y: 540, z: 1.0 }, E.out3], [1, { x: 960, y: 540, z: 1.005 }, E.lin]]);

// ═══ P130 (536,21; 6,60 sn) geniş (iki sayfa): iki resimde aynı avlu, aynı anda. `kıyısındaki`nde iki resimde dalga kıyıya vurur (alt); `manastıra`da iki resimde sarayın üstüne avlu duvarı kesiği yapışır
// (haçsız, kubbesiz; tek kanatlı kapı açık); `kadınlar`da kadınlar sağ önden kapıya doğru yürür (iki resimde aynı). Fark P131'de: Binalar'da açık kapı ve ışık, Gizli kitapta kapanan kapı ve karanlık ═══
// donuk düzeltmesi (16 Aralık): dalganın vuruşu aynı (sırt 0,52 sn'de tepede); vurduktan sonra çekilişi 3,3 sn'ye yayılır (kadınlar girene dek); kamera itip hafifçe geri bırakır
pf('P130', (R, st) => { const t = st.t, kT = fT(t) - E_(st, 'kiyisindaki'), ki = kT < .52 ? .4 * clamp(kT / .52) : .4 + .6 * clamp((kT - .52) / 3.3), ma = ey(st, 'manastira', .35, E.out2), kd = fT(t) - E_(st, 'kadinlar'), kad = kd >= 0 ? K_kadGir(kd) : [];
  R.palet('krem'); R.havuz(960, 520, 1600, { kar: .3, isi: .08, renk: '255,230,190' });
  K_sayfalar(R, t);
  K_avlu(R, t, { ...K_SOL, kat: 2, klip: K_P.rect(...K_RSOL), p: [1, 1, 1, 1, 1], sarayIsik: .6, duvar: ma, kapi: 0, dalga: ki, kad });
  K_avlu(R, t, { ...K_SAG, kat: 2, klip: K_P.rect(...K_RSAG), p: [1, 1, 1, 1, 1], sarayIsik: .45, duvar: ma, kapi: 0, dalga: ki, kad });
  R.kat(7, 1, 0); K_dol(R, K_P.rect(...K_RSAG), 'rgba(26,18,12,1)', .14); K_cerceve(R);
}, { kiyisindaki: [120, 680, 440, 110], manastira: [190, 495, 320, 125], kadinlar: [500, 520, 240, 200] },
  [[0, { x: 960, y: 540, z: 1.005 }], ['@manastira', { x: 960, y: 542, z: 1.05 }, E.lin], ['@kadinlar', { x: 1010, y: 556, z: 1.13 }, E.lin], [1, { x: 975, y: 547, z: 1.05 }, E.io2]]);

// ═══ P131 (542,81; 6,27 sn) geniş → orta (P131 + P132): aynı iki sayfa; yalnız fark. BİNALAR etiketi `kitabında`; `bu` (çapa atıldı) sağ resim bir kademe kararır (sözcüksüz, yavaş);
// `kurtuluş`ta sol avluya ışık dolar, kapı açık (sol); 2,35-3,05 sn sağ sayfaya itme; GİZLİ KİTAP `kitapta`; `beş`te avluda kadınlar sıklaşır (yeni kâğıtlar yapışır; orta);
// `kadın`da avlu duvarı bir kat yükselir (üst); `kapatılmış`ta kapının kanadı kapanır (sağ; merkez v6). Binalar'da kapı içten sıcak ışıkla açık, ışık eşiğe düşer (`kurtuluş`). Kadınlar P130'daki yürüyüşü sürdürür ═══
pf('P131', (R, st) => { const t = st.t, B = K_B('P131'), lt = fT(t) - B, ku = ey(st, 'kurtulus', .5, E.out3), bs = ey(st, 'bes', .4, E.out2), kd = ey(st, 'kapatilmis', .35, E.out3), zo = ey(st, 'kadin', .4, E.out3), kar = E.io2(clamp((lt - .35) / 1.1));
  R.palet('krem'); R.havuz(960, 520, 1600, { kar: .3, isi: .08, renk: '255,230,190' });
  K_sayfalar(R, t);
  const kad1 = K_kadGir(fT(t) - K_soz('P130', 'kadınlar')), kad2 = [...kad1, ...K_KAD2.map((k, i) => ({ ...k, sc: D_yap(clamp(bs * 1.4 - i * .12)), a: clamp((bs * 1.4 - i * .12) * 3), yeni: 1 }))];
  K_avlu(R, t, { ...K_SOL, kat: 2, klip: K_P.rect(70, 300, 840, 470), p: [1, 1, 1, 1, 1], sarayIsik: .5 + .4 * ku, duvar: 1, kapi: 0, kapiIsik: ku, kad: kad1 });
  K_avlu(R, t, { ...K_SAG, kat: 2, klip: K_P.rect(1060, 300, 810, 470), p: [1, 1, 1, 1, 1], sarayIsik: .35, duvar: 1, kapi: kd, ek: zo, kad: kad2 });
  R.kat(7, 1, 0); K_dol(R, K_P.rect(70, 300, 840, 470), 'rgba(255,236,200,1)', .26 * ku); R.isik(420, 520, 380, .3 * ku);   // `kurtuluş`: sol avluya ışık dolar
  K_dol(R, K_P.rect(1060, 300, 810, 470), 'rgba(26,18,12,1)', .1 + .16 * kar);   // `bu`: sağ avlu bir kademe kararır
  R.cizgi(K_P.rect(70, 300, 840, 470), 3, .3, .8); R.cizgi(K_P.rect(1060, 300, 810, 470), 3, .12, .8);
}, { kurtulus: [90, 320, 800, 430], bes: [1270, 540, 470, 170], kadin: [1100, 455, 700, 70], kapatilmis: [1240, 530, 100, 100] },
  [[0, { x: 960, y: 540, z: 1.0 }], [K_k('P131', 2.35), { x: 975, y: 541, z: 1.025 }, E.lin], [K_k('P131', 3.05), { x: 1430, y: 545, z: 2.0 }, E.io2], [1, { x: 1440, y: 547, z: 2.05 }, E.lin]],
  { ust: (ctx, st) => { const F = FILMI.P131, k1 = K_soz('P131', 'kitabında'), k2 = K_soz('P131', 'kitapta');
    const b0 = Math.min(k1, K_soz('P131', 'binalar')), b1 = Math.max(k1 + 2.05, k2 - .05); if (st.t >= b0 && st.t < b1) etiket(ctx, 'Binalar', 480, 200, clamp((st.t - b0) / .2) * clamp((b1 - st.t) / .25), { px: 84, align: 'center', renk: 'rgb(48,36,26)' });
    if (st.t >= k2) etiket(ctx, 'Gizli Kitap', 960, 150, clamp((st.t - k2) / .2) * clamp((F.bas + F.sure - .05 - st.t) / .25), { px: 84, align: 'center', golge: 'rgba(0,0,0,.7)' }); } });

// ═══ P133 (549,08; 3,60 sn) yakın: Gizli kayıt sürer, plan sonunda kalkar. Sağ sayfa: manastır duvarının üstü ve bir pencere, kepenk açık (rüzgârda kıpırdar).
// `geceleyin`de sayfaya koyu gece gölgesi yukarıdan kayar (üst); `atlamış`ta pencerenin kepengi rüzgârla çarpar (figür yok, kesik yok); pencere boş ve karanlık kalır ═══
const K_PEN = { x: 880, w: 300, ust: 380, alt: 780 };
pf('P133', (R, st) => { const t = st.t, B = K_B('P133'), lt = fT(t) - B, ge = ey(st, 'geceleyin', .55, E.out3), A = fT(t) - E_(st, 'atlamis'), ka = 1 - clamp((lt - 2.55) / .42), P = K_P, W = K_PEN;
  R.palet('krem'); R.havuz(1100, 440, 1300, { kar: .34 + .28 * ge, isi: .12 * (1 - ge), renk: '255,222,176' });
  R.kat(0, .5, 0); R.tonGrad(P.rect(-700, -500, 3300, 760), .74, .64, -100, 250);
  R.kat(1, 1, .5); R.ton(P.rect(-700, 236, 3300, 1400), .58, 1, { kw: 4 }); R.ton(P.rect(-700, 222, 3300, 22), .68, 1, { kenar: false });   // duvar + harpuşta
  { const r = rng(21); for (let j = 0; j < 12; j++) { const y = 300 + j * 64; R.cizgi(P.poly([[-700, y], [2600, y]], false), 2, .44, .55); for (let i = 0; i < 16; i++) { const x = -640 + i * 210 + (j % 2) * 105 + r() * 20; if (x > W.x - 30 && x < W.x + W.w + 30 && y > W.ust - 40 && y < W.alt + 40) continue; R.cizgi(P.poly([[x, y + 4], [x, y + 60]], false), 2, .44, .45); } } }   // taş sıraları (T eklem; haç yok)
  R.ton(K_kemer(W.x - 16, W.alt + 16, W.w + 32, W.ust - 16), .5, 1, { kw: 3 }); R.ton(K_kemer(W.x, W.alt, W.w, W.ust), .06, 1, { kenar: false }); R.ton(P.rect(W.x - 30, W.alt, W.w + 60, 24), .64, 1, { kw: 2 });   // pencere: söve, boşluk, denizlik
  // kepenk (tek kanat; menteşe pencerenin sol kenarında). φ: π açık (duvara yaslı) .. 0 kapalı; `atlamış`ta çarpar, geri seker
  let fi = Math.PI - .14 + .06 * Math.sin(t * 1.9) + .03 * Math.sin(t * 4.3);
  if (A > 0) { const c = E.in2(clamp(A / .2)); fi = lerp(fi, .12, c); if (A > .2) fi = .12 + .42 * Math.sin(Math.PI * clamp((A - .2) / .55)) * Math.exp(-(A - .2) * 1.2) + .1 * clamp((A - .2) / .5); }
  { const dh = (W.alt - W.ust) * .09 * Math.sin(fi), hx = W.x, x2 = W.x + W.w * Math.cos(fi), y0 = W.ust + 20, y1 = W.alt - 4;
    const kep = P.poly([[hx, y0], [x2, y0 - dh], [x2, y1 + dh], [hx, y1]]); R.kat(2, 1, .7); R.ton(kep, lerp(.22, .3, Math.cos(fi) * .5 + .5), 1, { kw: 4 });
    for (let i = 1; i < 5; i++) { const xx = lerp(hx, x2, i / 5); R.cizgi(P.poly([[xx, y0 - dh * i / 5 + 6], [xx, y1 + dh * i / 5 - 6]], false), 2.4, .5, .7); }   // dikey tahtalar (kuşak yok: haç olmasın)
  }
  R.kat(6, 1, 0); { const yb = lerp(-420, 1500, ge); R.dolgu(P.rect(-700, -500, 3300, yb + 500), g => { const gr = g.createLinearGradient(0, yb - 260, 0, yb); gr.addColorStop(0, 'rgba(14,16,28,.44)'); gr.addColorStop(1, 'rgba(14,16,28,0)'); return gr; }); R.dolgu(P.rect(-700, -500, 3300, Math.max(0, yb - 260 + 500)), 'rgba(14,16,28,.44)'); }   // gece gölgesi (yukarıdan kayar)
  K_kayit(R, t, ka);
}, { geceleyin: [300, 0, 1400, 420], atlamis: [520, 360, 680, 460] },
  [[0, { x: 960, y: 540, z: 1.0 }], [1, { x: 990, y: 556, z: 1.06 }, E.lin]]);

// ── P025'in masası (KODEKS-MASA, tek dünya): masa damarı, ipli kodeks (x0 640, y0 300, 640 × 460), sağda mum (1540-1584). o: { toz 0..1, gev ip gevşekliği, mum 'sonuk'|'yanik', acik } ──
function K_masa(R, t, o = {}) { const P = K_P, x0 = 640, y0 = 300, w = 640, h = 460;
  R.kat(0, .9, 0); R.ton(P.rect(-2600, -1800, 7200, 4800), .1, 1, { kenar: false }); R.ton(P.rect(-700, -260, 3320, 1500), .46, 1, { kw: 6 });   // döşeme + masa
  R.klipYol(P.rect(-700, -260, 3320, 1500)); for (let i = -2; i < 16; i++) R.cizgi(P.sp([[-800, i * 110 - 200], [500, i * 110 - 186], [1600, i * 110 - 206], [2800, i * 110 - 192]], false, .7), 3, .38, .5); R.klipBitir();
  R.ton(P.rect(-700, 1240, 3320, 44), .26, 1, { kw: 3 });   // masa kenarı
  R.kat(2, .9, .9); R.ton(P.poly([[x0 - 6, y0 + 10], [x0 + w + 6, y0 + 14], [x0 + w + 10, y0 + h + 40], [x0 - 4, y0 + h + 38]]), .2, 1, { kw: 3 });
  for (let i = 0; i < 6; i++) R.cizgi(P.poly([[x0 + w + 4, y0 + 30 + i * 6], [x0 + w + 8, y0 + h + 30 - i * 2]], false), 1.6, .5, .5);
  R.kat(4, 1, .9); const kap = P.poly([[x0, y0], [x0 + w, y0], [x0 + w + 8, y0 + h], [x0, y0 + h]]); R.ton(kap, .09, 1, { kw: 4 });
  { const r = rng(8); for (let i = 0; i < 8; i++) R.ton(P.ell(x0 + 60 + r() * (w - 100), y0 + 40 + r() * (h - 80), 14 + r() * 30, 10 + r() * 22, r()), .07, .7, { kenar: false }); }
  for (let i = 0; i < 6; i++) { const yy = y0 + 40 + i * 76; R.ton(P.ell(x0 + 16, yy, 6, 6), .02, 1, { kenar: false }); R.cizgi(P.poly([[x0 + 16, yy], [x0 + 4, yy + 26]], false), 4, .62, .9); }
  const tz = o.toz || 0; if (tz > 0) { K_dol(R, kap, 'rgba(176,166,146,1)', .46 * tz); const r = rng(33); for (let i = 0; i < 90; i++) R.ton(P.ell(x0 + r() * w, y0 + r() * h, 2 + r() * 3, 2 + r() * 3), .72, clamp(tz * 1.6 - r() * .6), { kenar: false }); }   // toz katmanı
  { const gv = o.gev || 0, iy = y0 + h * .44, sl = Math.sin(t * 1.1) * 2; R.cizgi(P.sp([[x0 - 30, iy], [x0 + w * .5, iy + 40 + gv * 46], [x0 + w + 6, iy + 86 + gv * 20]], false, .8), 7, lerp(.64, .5, tz), .95);
    R.cizgi(P.sp([[x0 - 30, iy], [x0 - 70 - 30 * gv, iy + 30 + 50 * gv + sl], [x0 - 60 - 20 * gv, iy + 70 + 90 * gv + sl]], false, .8), 6, lerp(.64, .5, tz), .95);
    R.cizgi(P.sp([[x0 - 30, iy], [x0 - 60 - 40 * gv, iy - 30 + 60 * gv], [x0 - 80 - 50 * gv, iy - 0 + 110 * gv]], false, .8), 6, lerp(.64, .5, tz), .95);
    R.ton(P.ell(x0 - 34, iy, 20 - 4 * gv, 15 - 3 * gv, .3), .62 - .08 * tz, 1, { kw: 2 }); }   // düğüm; `süre`de gevşer
  R.kat(5, 1.05, .8); R.ton(P.rect(1540, 360, 44, 320), .84, 1, { kw: 3 }); R.ton(P.ell(1562, 680, 70, 16), .3, 1, { kw: 3 });
  if (o.mum === 'yanik') { const fl = Math.sin(t * 11) * .5 + Math.sin(t * 6.3) * .5; R.ates(P.sp([[1544, 356], [1546 + 2 * fl, 326], [1562 + 3 * fl, 306], [1578 + 2 * fl, 326], [1580, 356]], true, 1), .8, { kutu: [1540, 300, 44, 60] }); }
  else { R.cizgi(P.poly([[1562, 360], [1562, 340]], false), 3, .1, 1); const r = rng(4); for (let i = 0; i < 5; i++) { const u = ((t * .22 + i / 5) % 1), y = 336 - u * 300; R.ton(P.ell(1562 + Math.sin(t * 1.3 + i * 2 + u * 5) * (8 + u * 30), y, 10 + u * 26, 6 + u * 10, r()), .66, .26 * (1 - u), { kenar: false }); } }   // sönük mum: ince duman
}
// ═══ P134 (552,68; 2,43 sn) geniş: büyük sıçrama (P133'ün sonunda sayfa çevrilir; bin yıl, damgasız). P025'in masası genişte, mum sönük; ipli kodeks kapalı; toz havada dönüyor (ışık hüzmesinde).
// `bin`de kodeksin üstüne toz katmanı çöker (doku koyulaşır); `süre` (çapa atıldı) kodeksin ipi toz altında gevşer (sol; sözcüksüz, kamera itmesinin içinde) ═══
pf('P134', (R, st) => { const t = st.t, B = K_B('P134'), bi = ey(st, 'bin', .45, E.out3), gv = K_u(st, B + 1.55, .7, E.io2);
  R.havuz(1100, 520, 1400, { kar: .62, isi: .1, renk: '235,214,178', t, huzme: [[1900, -500], [2400, -350], [1200, 1100], [500, 900]] });
  K_masa(R, t, { toz: bi, gev: gv, mum: 'sonuk' });
}, { bin: [640, 300, 650, 470] },
  [[0, { x: 980, y: 560, z: .6 }], [1, { x: 970, y: 555, z: .66 }, E.lin]], { tr: { type: 'zaman', dur: .6 } });

// ═══ P135 (555,11; 4,83 sn) ayrıntı: kodeks açık, mum titriyor (ışık), sayfanın üstünde baskı presinin plakası baştan kadrajda; yazma satırlar ilk saniyeden kendini yazar (`yazması` çapası atıldı).
// `baskı`da pres plakası sayfaya iner, alt bölgedeki yazma satırlar düzgün baskı satırına döner; 1623 damgası `bin`de (sol üst); `yirmi`de basılı sayfa presin altından sağa kayıp çıkar, mürekkebi parlar (sağ) ═══
pf('P135', (R, st) => { const t = st.t, B = K_B('P135'), lt = fT(t) - B, bk = ey(st, 'baski', .2, E.out3), bt = fT(t) - E_(st, 'baski'), kl = K_u(st, E_(st, 'baski') + .55, .45, E.io2), yi = ey(st, 'yirmi', .8, E.out3), P = K_P, fl = Math.sin(t * 9) * .5 + Math.sin(t * 5.3) * .5;
  R.palet('krem'); R.havuz(1300, 420, 1250, { kar: .4, isi: .16 + .04 * fl, renk: '255,206,140' }); R.kenarIsik({ katlar: [5], d: 3, r: 1000, a: .4, x: 1700, y: 300 });
  R.kat(0, .9, 0); R.ton(P.rect(-900, -600, 3800, 2400), .44, 1, { kenar: false }); for (let i = 0; i < 14; i++) R.cizgi(P.sp([[-900, i * 110 - 200], [960, i * 110 - 186], [2900, i * 110 - 206]], false, .7), 3, .36, .5);
  // basılı sayfa (kodeks sayfasının altında; `yirmi`de sağa kayar)
  R.kat(1, 1, .7); { const dx = 900 * yi, sx = 700 + dx, pg = P.rect(sx, 250, 760, 700); R.ton(pg, .94, 1, { kw: 4 });
    for (let i = 0; i < 9; i++) { const y = 330 + i * 62; R.ton(P.rect(sx + 80, y, 600 - (i % 3) * 40, 10), .2, 1, { kenar: false }); }
    if (yi > 0) { const r = rng(9); for (let i = 0; i < 22; i++) { const x = sx + 90 + r() * 560, y = 335 + Math.floor(r() * 9) * 62; K_ust(R, P.ell(x, y, 7, 2.5), 'rgb(250,240,214)', yi * (.4 + .6 * Math.abs(Math.sin(t * 5 + i)))); } } }   // mürekkep parıltısı
  // kodeks sayfası: lekeli kenar + yazma satırlar; alt bölge `baskı`da düzgün satıra döner
  R.kat(2, 1, .8); R.ton(P.rect(380, 160, 1160, 860), .86, 1, { kw: 5 }); SAYFA.kodeksKenar(R, 440, 160, 860, t, { w: 80, tohum: 17 });
  { const r = rng(5); for (let i = 0; i < 6; i++) R.ton(P.ell(500 + r() * 980, 200 + r() * 780, 16 + r() * 40, 12 + r() * 28, r()), .66, .55, { kenar: false }); }
  for (let i = 0; i < 11; i++) { const y = 250 + i * 64, alt = y >= 630, u = clamp(lt * 1.3 - i * .18), dn = alt ? clamp(bt / .2) : 0, w = 900 - (i % 4) * 70;
    if (alt && dn > 0) { R.ton(P.rect(520, y - 8, w * .96, 11), .16, dn, { kenar: false }); for (let k = 0; k < 9; k++) R.ton(P.rect(520 + k * w * .105, y - 14, w * .07, 4), .3, dn * .7, { kenar: false }); }
    if (dn < 1) { const g = R.g(); g.save(); g.globalAlpha = 1 - dn; SAYFA.satir(R, 520, y, w, u, .18); g.restore(); } }
  // pres plakası (üst kenarda kesilir; vida ve kol görünmez): `baskı`da iner, sonra kalkar
  R.kat(5, 1.1, .9); { const yb = lerp(140, 600, bk) - lerp(0, 440, kl); R.ton(P.rect(400, yb - 900, 1120, 900), .14, 1, { kw: 4 }); R.ton(P.rect(400, yb - 26, 1120, 26), .36, 1, { kenar: false });
    if (bt > 0 && bt < .35) K_dol(R, P.rect(440, yb, 1040, 360), 'rgba(255,236,200,1)', .3 * (1 - bt / .35)); }   // temas parıltısı (alt bölge)
}, { baski: [440, 150, 1040, 760], yirmi: [1440, 250, 480, 700] },
  [[0, { x: 960, y: 560, z: 1.04 }], [1, { x: 1000, y: 570, z: 1.1 }, E.lin]],
  { ust: (ctx, st) => { const F = FILMI.P135; K_damga(ctx, ['1623'], 1180, 790, st.t, K_soz('P135', 'bin'), F.bas + F.sure - .06, 'rgba(236,226,204,.92)'); /* açık sayfanın üstünde, kâğıt zeminli (koyu sırttan uzak) */ } });

// ═══ P136 (559,94; 7,95 sn) orta → geniş (P136 + P137): BİZANS oda duvarı, ışık şeridi kayıyor. `Theodora'yı`da iki portre kâğıdı duvara yapışır: solda temiz açık sayfa [K: Savaşlar],
// sağda koyu lekeli kodeks sayfası [K: Gizli]; `portreden`de ışık şeridi iki portrenin üstüne kayar (üst); `kahraman`da sol portrede mor mantolu Theodora ışık alır;
// `iblis`te sağ portrede aynı duruş, gölgesi kâğıt kenarına kadar irileşir (boynuz yok); 5,35-5,95 sn geri çekilme; `aynı`da iki portrenin arasında tek tüy kalem karanlıktan ışığa çıkar;
// `çizdi` (çapa atıldı) kalem ucundan mürekkep damlası düşer (alt; sözcüksüz) ═══
const K_POR = [{ cx: 655, top: 250, w: 360, h: 500, tur: 'temiz' }, { cx: 1265, top: 250, w: 360, h: 500, tur: 'kodeks' }];
function K_portre(R, t, Q, o = {}) { const sc = o.sc ?? 1, cy = Q.top + Q.h / 2, S = (x, y) => [Q.cx + (x - Q.cx) * sc, cy + (y - cy) * sc], P = K_P, A = o.a ?? 1;
  const [ax, ay] = S(Q.cx - Q.w / 2, Q.top), kag = P.rect(ax, ay, Q.w * sc, Q.h * sc);
  R.kat(o.kat ?? 3, 1, .8); R.ton(kag, Q.tur === 'temiz' ? .92 : .36, A, { kw: 4 });
  R.klipYol(kag);
  if (Q.tur === 'kodeks') { const r = rng(19); for (let i = 0; i < 10; i++) { const [x, y] = S(Q.cx - Q.w / 2 + r() * Q.w, Q.top + r() * Q.h); R.ton(P.ell(x, y, (10 + r() * 30) * sc, (8 + r() * 20) * sc, r()), .24, .6 * A, { kenar: false }); } }
  const [fx, fy] = S(Q.cx + 6, Q.top + Q.h + 178), boy = 640 * sc;
  if ((o.golge || 0) > 0) { const k0 = KISI.yap({ ...THEO, x: fx, y: fy, boy, f: 1, poz: 'dur', sapka: 'tac532', yaka: true }), gk = 1 + .95 * o.golge, M = new DOMMatrix().translate(fx + 40 * o.golge, fy).scale(gk).translate(-fx, -fy);
    K_dol(R, { l: k0.koyu.l.map(q => yolMat(q, M)) }, 'rgba(12,8,5,1)', .5 * A, 2); }   // büyüyen gölge (yalnız Gizli sayfasında; boynuz yok: siluetin kendisi büyür)
  if (A > .5) { const ep = R.PAY_A; if (Q.tur === 'kodeks') R.PAY_A = .22; theo(R, { x: fx, y: fy, boy, f: 1, poz: 'dur', ruzgar: .1 * Math.sin(t * .8) }, o.v ?? 0, true); R.PAY_A = ep; }   // koyu sayfada açık kesim payı baş çevresinde hale okunmasın
  if ((o.kara || 0) > 0) K_dol(R, kag, 'rgba(18,12,8,1)', o.kara);
  R.klipBitir();
  if (Q.tur === 'kodeks') SAYFA.kodeksKenar(R, ax + 34 * sc, ay, Q.h * sc, t, { w: 34 * sc, tohum: 23 });
  return kag; }
pf('P136', (R, st) => { const t = st.t, B = K_B('P136'), lt = fT(t) - B, th = ey(st, 'theodorayi', .3, E.out2), po = ey(st, 'portreden', .55, E.out3), ka = ey(st, 'kahraman', .4, E.out3), ib = ey(st, 'iblis', .6, E.out3),
    ay = ey(st, 'ayni', .45, E.out3), dm = K_u(st, K_soz('P136', 'çizdi'), .55, E.in2), P = K_P;
  R.havuz(960, 420, 1500, { kar: .45, isi: .1, renk: '255,222,176' });
  R.kat(0, .9, 0); BIZANS.oda(R, t, { zy: 1010, tohum: 11 }); R.kat(1, .9, .5); BIZANS.sutun(R, 150, 1015, 190, 110); BIZANS.sutun(R, 1770, 1015, 190, 110);
  if (th > 0) { K_portre(R, t, K_POR[0], { sc: D_yap(th), a: clamp(th * 3), v: ka, kara: .5 * (1 - ka) });
    K_portre(R, t, K_POR[1], { sc: D_yap(th), a: clamp(th * 3), v: 0, golge: ib, kara: .34 }); }
  // tüy kalem: iki portrenin arasında (ucu aşağıda; portre kenarlarıyla kesişmez)
  R.kat(4, 1, .7); { const ux = 958, uy = 690, L = 300, a = -1.38, bx = ux + Math.cos(a) * L, by = uy + Math.sin(a) * L, v = lerp(.12, .82, ay);
    if (ay > 0) { R.isik(960, 560, 230, .6 * ay);
    R.koyu(P.poly([[ux, uy], [ux + 5, uy - 14], [bx + 3, by], [bx - 3, by + 3], [ux - 4, uy - 10]]), { pay: 2, payA: .5 * ay, renk: `rgba(24,19,15,${ay.toFixed(3)})` });
    R.ton(P.sp([[ux + Math.cos(a) * L * .38, uy + Math.sin(a) * L * .38], [bx + 34, by - 40], [bx + 8, by - 8], [bx - 34, by + 26], [ux + Math.cos(a) * L * .33 - 8, uy + Math.sin(a) * L * .33 + 10]], true, .8), v, ay > .95 ? 1 : ay * .9, { kw: 3 }); }
    if (dm > 0 && dm < 1) R.ton(P.ell(ux - 1, uy + 14 + 230 * dm, 6, 8 + 4 * dm), .06, 1, { kenar: false });   // mürekkep damlası
    if (dm >= 1) R.ton(P.ell(ux, uy + 252, 16, 5), .1, .8, { kenar: false }); }
  // ışık şeridi (eğik paralelkenar; başın arkasında yuvarlak ışık değil): `portreden`de iki portrenin üstüne kayar
  R.kat(6, 1, 0); { const x = -420 + 40 * lt + 1020 * po; K_dol(R, P.poly([[x - 150, -120], [x + 150, -120], [x + 470, 1200], [x + 170, 1200]]), 'rgba(255,232,190,1)', .17, 10); }
}, { theodorayi: [500, 230, 920, 540], portreden: [500, 230, 920, 300], kahraman: [520, 260, 340, 480], iblis: [1060, 260, 340, 480], ayni: [880, 380, 160, 330] },
  [[0, { x: 930, y: 510, z: 1.3 }], [K_k('P136', 5.35), { x: 990, y: 512, z: 1.33 }, E.lin], [K_k('P136', 5.95), { x: 960, y: 560, z: .8 }, E.io2], [1, { x: 960, y: 566, z: .78 }, E.lin]]);

// ═══ P138 (567,89; 8,57 sn) ayrıntı → orta (P138 + P139): MOZAİK (kendi tesserae'miz; fotoğraf yok). Yaka taşlarının yakını, ışık taşların üstünde kayıyor; baş kadraj dışında.
// `yüzü`nde ışık yüz bölgesine doğru kayar ve kadrajın üst kenarında kesilir: yalnız yakanın mor taşları ve seyrek inciler; `mozaik`te bir taş yerine oturur (derzler görünür);
// 2,85 sn'den geri çekilme (baş ancak diz üstü orta ölçekte girer); `şehirde` altın zemin yalnız alt yan şeritlerde ışık alır (başa uzak); `taç`ta diademin taşları ışık alır (üst);
// `sırtında` manto taşları koyudan ışığa çıkar. Hale yok: başın çevresi koyu taş, halka ya da disk yok; yüz yeri koyu taş ═══
const K_MOZ = (() => { let D = null;
  function kur() { if (D) return D; const S = 10, k = KISI.yap({ ...THEO, x: 980, y: 1350, boy: 1300, f: 1, poz: 'dur', sapka: 'tac532', yaka: true });
    const c = makeCanvas(8, 8), g = c.getContext('2d'), ici = (Pp, x, y) => !!Pp && (Pp.l || [Pp]).some(p => g.isPointInPath(p, x, y));
    const ua = k.ustAcik.l, bant = ua[0], inciV = [ua[2], ua[4], ua[6]].filter(Boolean), inciA = ua.filter((p, i) => i > 0 && ![2, 4, 6].includes(i)), tas = k.vurgu.l[0], manto = { l: k.vurgu.l.slice(1) };
    const kova = {}, r = rng(29), [ox, oy] = k.omuz; let bos = null, bd = 1e9;
    const X0 = 330, X1 = 1630, Y0 = -80, Y1 = 1170;
    for (let j = 0, y = Y0; y < Y1; j++, y += S) for (let x = X0 - r() * S; x < X1; x += S * (.94 + r() * .14)) { const cx = x + S / 2, cy = y + S / 2, w = S * (.72 + r() * .16), h = S * (.72 + r() * .16), dx = (r() - .5) * 1.6, b = Math.floor(r() * 4), rr = r();
      let ad;
      if (ici(bant, cx, cy)) ad = 'bant'; else if (ici(tas, cx, cy)) ad = 'tas'; else if (inciV.some(p => ici(p, cx, cy))) ad = 'yakaV'; else if (inciA.some(p => ici(p, cx, cy))) ad = 'inci';
      else if (ici(k.ust, cx, cy)) ad = rr < .34 ? 'yakaV' : 'yaka'; else if (ici(manto, cx, cy)) ad = 'manto'; else if (ici(k.koyu, cx, cy)) ad = 'kara';
      else ad = (cy > 780 && (cx < 650 || cx > 1310)) ? 'altin' : 'zemin';
      const q = () => (r() - .5) * 1.9, x0 = x + 1 + dx, y0 = y + 1 + (r() - .5) * 1.4, rc = [[x0 + q(), y0 + q()], [x0 + w + q(), y0 + q()], [x0 + w + q(), y0 + h + q()], [x0 + q(), y0 + h + q()]], tp = (P2, c) => { P2.moveTo(...c[0]); P2.lineTo(...c[1]); P2.lineTo(...c[2]); P2.lineTo(...c[3]); P2.closePath(); };
      if (ad === 'manto') { const d = Math.hypot(cx - ox - 30, cy - oy - 200); if (d < bd) { if (bos) tp(kova['manto' + bos.b] = kova['manto' + bos.b] || new Path2D(), bos.rc); bd = d; bos = { rc, b, cx, cy, w, h }; continue; } }
      tp(kova[ad + b] = kova[ad + b] || new Path2D(), rc); }
    return (D = { k, kova, bos, ox, oy, bas: k.bas }); }
  // o: { yk yaka ışığı, oturt 0..1 (taş yerine), altin, tac, manto }
  function ciz(R, o = {}) { const D = kur(), Kv = D.kova, P = K_P, f3 = [.84, .95, 1.05, 1.16], mul = (c, f) => c.map(v => Math.min(255, v * f));
    R.kat(0, .8, 0); R.ton(P.rect(-900, -700, 3800, 2600), .34, 1, { kenar: false }); for (let i = 0; i < 9; i++) R.cizgi(P.poly([[-900, -100 + i * 160], [2900, -90 + i * 160]], false), 2, .3, .35);   // sıva duvar
    R.kat(1, 1, .6); R.ton(P.rect(316, -94, 1328, 1278), .26, 1, { kw: 6 }); R.ton(P.rect(330, -80, 1300, 1250), .07, 1, { kenar: false });   // pano çerçevesi + derz
    for (let b = 0; b < 4; b++) { const f = f3[b];
      if (Kv['zemin' + b]) R.ton(Kv['zemin' + b], .2 + b * .036, 1, { kenar: false });
      if (Kv['kara' + b]) R.ton(Kv['kara' + b], .04 + b * .02, 1, { kenar: false });
      if (Kv['yaka' + b]) R.ton(Kv['yaka' + b], .14 + b * .03, 1, { kenar: false });
      if (Kv['altin' + b]) K_ust(R, Kv['altin' + b], K_rgb(mul([70, 56, 36], f), mul([196, 156, 86], f), o.altin || 0));
      if (Kv['manto' + b]) K_ust(R, Kv['manto' + b], K_rgb(mul([60, 36, 70], f), mul([124, 58, 150], f), o.manto || 0));
      if (Kv['yakaV' + b]) K_ust(R, Kv['yakaV' + b], K_rgb(mul([58, 34, 68], f), mul([124, 58, 150], f), o.yk ?? .5));
      if (Kv['inci' + b]) K_ust(R, Kv['inci' + b], K_rgb(mul([96, 88, 76], f), mul([232, 222, 200], f), o.yk ?? .5));
      if (Kv['bant' + b]) K_ust(R, Kv['bant' + b], K_rgb(mul([78, 62, 38], f), mul([118, 94, 58], f), o.tac || 0));   // bant soluk kalır (başın üstünde parlak yay yok); yalnız taşlar ışık alır
      if (Kv['tas' + b]) K_ust(R, Kv['tas' + b], K_rgb(mul([50, 30, 58], f), mul([124, 58, 150], f), o.tac || 0)); }
    const bs = D.bos, ot = o.oturt || 0; if (bs && ot > 0) { const sc = lerp(4.6, 1, E.out2(ot)), dx = 30 * (1 - ot), dy = -36 * (1 - ot), M = new DOMMatrix().translate(bs.cx + dx, bs.cy + dy).scale(sc).translate(-bs.cx, -bs.cy), q = new Path2D();
      q.moveTo(...bs.rc[0]); for (const c of bs.rc.slice(1)) q.lineTo(...c); q.closePath(); R.kat(2, 1, .9); K_ust(R, yolMat(q, M), K_rgb(K_rgb([60, 36, 70], [124, 58, 150], o.manto || 0).match(/\d+/g).map(Number), [226, 204, 232], 1 - E.in2(ot)), clamp(ot * 6)); if (ot < 1) R.isik(bs.cx, bs.cy, 60, .55 * (1 - ot)); }   // yerine oturan manto taşı (oturunca parlaklığı söner)
  }
  return { kur, ciz };
})();
pf('P138', (R, st) => { const t = st.t, B = K_B('P138'), lt = t - B, D = K_MOZ.kur(), yz = ey(st, 'yuzu', .32, E.out3), mo = ey(st, 'mozaik', .45, E.out2), se = ey(st, 'sehirde', .5, E.out3), tc = ey(st, 'tac', .35, E.out3), si = ey(st, 'sirtinda', .5, E.out3), gc = E.io2(clamp((lt - 2.85) / 1.1));
  const { ox, oy } = D, hx = lerp(lerp(ox + 90, ox + 20, yz) + 24 * Math.sin(t * .7), 980, gc), hy = lerp(lerp(oy + 250, oy - 40, yz), 600, gc);
  R.havuz(hx, hy, lerp(380, 1150, gc), { kar: lerp(.4, .34, gc), isi: lerp(.32, .16, gc), renk: '255,222,176' });
  K_MOZ.ciz(R, { yk: .45 + .55 * yz, oturt: mo, altin: se, tac: tc, manto: .12 + .88 * si });
}, (() => { const D = K_MOZ.kur(), { ox, oy } = D, [bx, by] = D.bas, b = D.bos || { cx: ox, cy: oy }; return { yuzu: [ox - 170, oy - 10, 360, 160], mozaik: [b.cx - 50, b.cy - 80, 150, 140], sehirde: [330, 780, 330, 320], tac: [bx - 100, by - 100, 200, 90], sirtinda: [ox - 220, oy + 160, 440, 520] }; })(),
  (() => { const { ox, oy } = K_MOZ.kur(); return [[0, { x: ox + 40, y: oy + 212, z: 2.6 }], [K_k('P138', 2.85), { x: ox + 34, y: oy + 205, z: 2.9 }, E.lin], [K_k('P138', 3.42), { x: 975, y: oy + 430, z: 1.55 }, E.io2], [K_k('P138', 3.95), { x: 980, y: 515, z: 1.2 }, E.io2], [1, { x: 978, y: 548, z: 1.0 }, E.lin]]; })());   /* donuk düzeltmesi (16 Aralık): geri çekilme plan sonuna dek sürer (1,2 → 1,0); `taç`ta baş ve diadem kadrajda */

// ═══ P140 (576,46; 6,27 sn) yakın: Savaşlar sayfası (temiz açık sayfa, nesne): yastık üstünde diadem kesiği (açık bant, tek merkezi mor taş, iki kısa koyu pendilia); altında silik bir satır.
// Ekranda sözün kendisi `sözü`nde ("hükümdarlık güzel bir kefendir", 3,9 sn); `meşhur`da sayfa soldan ışık alır (sol); `belki`de mor taş ışıktan koyuya iner, satır solar (orta) ═══
pf('P140', (R, st) => { const t = st.t, me = ey(st, 'meshur', .55, E.out3), be = ey(st, 'belki', .45, E.out3), P = K_P;
  R.palet('krem'); R.havuz(lerp(-260, 700, me), 460, lerp(900, 1600, me), { kar: lerp(.52, .2, me), isi: lerp(.04, .16, me), renk: '255,232,196' });
  R.kat(0, .9, 0); SAYFA.zemin(R, -400, -300, 2720, 1680, 1, { v: .9, tohum: 41 }); R.dolgu(P.rect(-400, -300, 300 + 400, 1680), g => { const gr = g.createLinearGradient(-400, 0, 300, 0); gr.addColorStop(0, 'rgba(80,60,40,.45)'); gr.addColorStop(1, 'rgba(80,60,40,0)'); return gr; });   // cilt oluğu (sol)
  R.kat(1, .95, .4); SAYFA.satir(R, 610, 860, 700, 1, lerp(.2, .62, be));   // yastığın altındaki satır (solar)
  R.kat(2, 1, .8); { const yas = P.sp([[540, 640], [760, 604], [960, 598], [1160, 604], [1380, 640], [1404, 720], [1380, 800], [1160, 830], [960, 836], [760, 830], [540, 800], [516, 720]], true, .55); R.ton(yas, .54, 1, { kw: 4 });
    R.dolgu(yas, g => { const gr = g.createRadialGradient(900, 660, 40, 960, 720, 520); gr.addColorStop(0, 'rgba(255,240,214,.28)'); gr.addColorStop(1, 'rgba(40,28,18,.3)'); return gr; });
    R.cizgi(P.sp([[580, 720], [960, 736], [1340, 720]], false, .8), 2, .42, .5);
    for (const [x, y] of [[540, 640], [1380, 640], [540, 800], [1380, 800]]) { R.ton(P.ell(x, y, 12, 10), .4, 1, { kw: 2 }); R.ton(P.sp([[x - 7, y + 6], [x + 7, y + 6], [x + 10, y + 40], [x, y + 46], [x - 10, y + 40]], true, .7), .44, 1, { kw: 2 }); } }   // yastık + sarkan püsküller
  R.kat(3, 1, .9); { const cx = 960, cy = 690, rx = 250, ry = 62, h = 44, yay = (a0, a1, d) => { const pts = []; for (let i = 0; i <= 24; i++) { const a = lerp(a0, a1, i / 24); pts.push([cx + rx * Math.cos(a), cy + ry * Math.sin(a) - d]); } return pts; };
    R.ton(P.ell(cx, cy + 6, rx + 6, ry + 8), .36, .45, { kenar: false });   // yastıktaki çöküntü
    K_ust(R, P.poly([...yay(Math.PI, 2 * Math.PI, h), ...yay(2 * Math.PI, Math.PI, 0)]), 'rgb(118,92,54)');   // arka yarı (içten, koyu okre)
    D_okre(R, P.poly([...yay(0, Math.PI, h), ...yay(Math.PI, 0, 0)]));   // ön yarı (açık bant)
    for (const a of [.62, Math.PI - .62]) { const x = cx + rx * Math.cos(a), y = cy + ry * Math.sin(a); for (let i = 0; i < 2; i++) R.koyu(P.ell(x, y + 14 + i * 22, 8, 10), { pay: 2, payA: .4 }); }   // iki kısa koyu pendilia
    const ty = cy + ry - h / 2; K_ust(R, P.sp([[cx - 22, ty - 22], [cx + 22, ty - 22], [cx + 27, ty], [cx + 22, ty + 22], [cx - 22, ty + 22], [cx - 27, ty]], true, .6), K_rgb([124, 58, 150], [52, 30, 60], be));   // tek merkezi mor taş
    K_ust(R, P.ell(cx - 9, ty - 10, 8, 5, -.5), 'rgb(240,226,236)', .7 * (1 - be) * (.5 + .5 * me)); }
}, { meshur: [60, 200, 640, 620], belki: [910, 700, 100, 90] },
  [[0, { x: 840, y: 540, z: 1.0 }], [1, { x: 1000, y: 595, z: 1.27 }, p => .35 * p + .65 * E.out2(p)]],   /* donuk düzeltmesi (16 Aralık): ilk kareden yanal kayma + itme, hızlı başlar ve sona dek durmaz (yeni kurguda açılış cümlesi de bu planda) */
  { ust: (ctx, st) => { const s0 = K_soz('P140', 'sözü'); K_alinti(ctx, 'Hükümdarlık güzel bir kefendir.', 960, 250, st.t, s0, s0 + 3.9, { koyu: true, px: 84 }); } });

// ── Sicilya: kuşatılmış ada şehri. Kaya taban, sur (geniş alçak dişler; direk yok), kuleler, çatılar; sağ uçta sur denize iner (liman) ──
function K_sur(R, t, o = {}) { const P = K_P;
  R.ton(P.sp([[420, 660], [470, 600], [540, 566], [660, 548], [820, 556], [1000, 544], [1180, 552], [1380, 540], [1560, 548], [1650, 566], [1680, 610], [1672, 660]], true, .6), .2, 1, { kw: 3 });   // kaya taban (ada)
  { const r = rng(31); for (let i = 0; i < 16; i++) { const x = 640 + i * 60 + r() * 20, h = 30 + r() * 46, w = 46 + r() * 30; R.ton(P.poly([[x, 440], [x, 440 - h], [x + w * .5, 440 - h - 12], [x + w, 440 - h], [x + w, 440]]), .4 + r() * .06, 1, { kw: 2 }); } }   // surun ardında çatılar
  R.sis(.1, '210,190,160');
}
function K_surOn(R, t) { const P = K_P;
  R.ton(P.rect(560, 430, 1090, 124), .38, 1, { kw: 3 }); { const r = rng(41); for (let j = 0; j < 4; j++) { const y = 452 + j * 26; R.cizgi(P.poly([[562, y], [1648, y]], false), 1.4, .3, .5); for (let x = 580 + (j % 2) * 30 + r() * 10; x < 1640; x += 60) R.cizgi(P.poly([[x, y + 2], [x, y + 22]], false), 1.2, .3, .4); } }
  for (let x = 566; x < 1630; x += 56) R.ton(P.rect(x, 414, 34, 18), .38, 1, { kw: 2 });   // geniş, alçak dişler
  for (const x of [660, 920, 1180]) { R.ton(P.rect(x - 48, 372, 96, 182), .34, 1, { kw: 3 }); for (let i = 0; i < 3; i++) R.ton(P.rect(x - 44 + i * 33, 358, 22, 16), .34, 1, { kw: 2 }); R.ton(P.rect(x - 6, 420, 12, 28), .1, 1, { kenar: false }); }   // kuleler (yalnız dar mazgal; kesişme yok)
  R.ton(P.rect(1540, 430, 110, 176), .36, 1, { kw: 3 });   // denize inen sur ucu
}
// tiran: başı açık, yüzsüz, 532 dışı ama aynı kit (tunik + pelerin); pelerin rüzgârda (arkaya savrulan kesik); asa yok
function K_tiran(R, o) { const f = o.f || 1, t = o.t || 0, rz = o.ruz ?? 1, k0 = KISI.yap({ cins: 'e', yas: .55, donem: '532', sac: 'kisa', x: o.x, y: o.y, boy: o.boy, f, poz: o.poz, faz: o.faz, go: o.go }), [sx, sy] = k0.omuz, S = k0.boy, w1 = Math.sin(t * 5.1) * rz, w2 = Math.sin(t * 3.7 + 1) * rz;
  if (o.flap) R.koyu(K_P.sp([[sx - f * S * .04, sy + S * .02], [sx - f * S * (.1 + .03 * w1), sy + S * (.08 + .02 * w2)], [sx - f * S * (.15 + .05 * rz + .02 * w2), sy + S * (.24 + .03 * w1)], [sx - f * S * (.12 + .04 * rz + .03 * w1), sy + S * .42], [sx - f * S * .05, sy + S * .4]], true, .7), { payA: .45, renk: o.renk });   // savrulan pelerin
  return D_kisi(R, { cins: 'e', yas: .55, donem: '532', sac: 'kisa', x: o.x, y: o.y, boy: o.boy, f, poz: o.poz, faz: o.faz, go: o.go, ruzgar: .3 * rz * Math.sin(t * 2.3), basEgim: o.bE ?? .04 }, { renk: o.renk, payA: o.payA }); }
// düz yüzlü yuvarlak kalkan, açık bordürlü (halka tarama, hilal yok). isik 0..1; o.golge: soldan sağa gölge sınırı (0..1)
function K_kalkan(R, x, y, r, isik = 1, o = {}) { const P = K_P, dis = P.ell(x, y, r, r * 1.03), ac = o.acik || 0;
  if (o.koyu) { R.koyu(dis, { payA: .25, renk: K_rgb([24, 19, 15], [62, 49, 37], isik * (o.isikAc ?? 0)) }); K_ust(R, P.ell(x, y, r * .3, r * .3), K_rgb([16, 12, 9], [40, 32, 24], isik * (o.isikAc ?? 0))); return; }   /* umbo diskten koyu: açık nokta kalmaz */   // koyu dolu disk (P094 çözümü): açık bordür ve parlak halka yok, umbo koyu
  R.koyu(dis, { payA: .6 }); K_ust(R, P.ell(x, y, r * .94, r * .97), R.renk(lerp(.46, .66, isik) + .08 * ac)); K_ust(R, P.ell(x, y, r * .86, r * .89), R.renk(lerp(.3, .44, isik) + .14 * ac - (r < 60 ? .12 : 0)));   // küçük kalkanın yüzü koyu (ince halka okunmasın)
  K_ust(R, P.ell(x, y, r * .2, r * .2), R.renk(lerp(.16, .3, isik))); K_ust(R, P.ell(x - r * .06, y - r * .06, r * .08, r * .06), R.renk(.7), .6 * isik);   // umbo (göbek): düz çift çemberli daire (ayna) okunmasın
  if (r > 60) K_ust(R, P.ell(x - r * .34, y - r * .36, r * .16, r * .09, -.6), R.renk(.8), .45 * isik);   // parıltı yalnız büyük kalkanda (küçükte cam halka okunuyordu)
  const g = o.golge || 0; if (g > 0) { R.klipYol(dis); const xe = x - r * 1.1 + r * 2.4 * g; K_ust(R, P.poly([[x - r * 1.2, y - r * 1.2], [xe + r * .25, y - r * 1.2], [xe - r * .1, y + r * 1.2], [x - r * 1.2, y + r * 1.2]]), 'rgb(30,20,12)', .34); R.klipBitir(); } }
// ═══ P141 (582,73; 6,04 sn) geniş → orta (P141a + P141b): filmin en büyük sıçraması (sayfa çevrilir; damga SİCİLYA / MÖ 403 DOLAYI `Sicilya'da`). Kuşatılmış ada şehri, surlar, deniz;
// `yüz`de sisteki kuşatma gemileri surlara doğru kayar (alt); `tiran`da sur üstünde tiranın küçük silueti karanlıktan ışığa çıkar (başı açık, pelerinli; yanında duvara dayalı düz kalkan; üst);
// 3,3-4,0 sn yanal takip + itme (orta); `kaçmayı`nda tiran surun denize bakan ucuna yürür (sağ); aşağıda limanda tek kayık sallanıyor ═══
const K_GEM = [[180, 700, 24, 1, 150, -24], [430, 760, 28, 1, 140, -30], [760, 720, 26, 1, 110, -28], [1060, 800, 30, 1, 90, -36]];
pf('P141', (R, st) => { const t = st.t, yz = ey(st, 'yuz', 1.3, E.out2), ti = ey(st, 'tiran', .45, E.out3), kc = ey(st, 'kacmayi', 1.05, E.out2), P = K_P;
  R.havuz(lerp(900, 1470, ti), lerp(560, 400, ti), lerp(1300, 420, ti), { kar: lerp(.36, .5, ti), isi: lerp(.08, .26, ti), renk: '255,212,150', parla: { x: 1470, y: 390, r: 70, a: .35 * ti } }); R.kenarIsik({ katlar: [4], d: 2, r: 300, a: .8 * ti, x: 1300, y: 300 });
  R.kat(0, .2, 0); R.tonGrad(P.rect(-900, -700, 3800, 2200), .78, .62, -300, 520); R.resim('gok', null, P.rect(-900, -700, 3800, 1240), [-900, -600, 3800, 1140], { mod: 'multiply', a: .2 });   // gök aşağı uzar (yakın itmede paralaks boşluğu kalmasın)
  R.kat(1, .4, 0); R.ton(P.sp([[-900, 540], [-300, 500], [200, 512], [380, 530], [380, 560], [-900, 560]], true, .6), .52, 1, { kw: 2 }); R.sis(.3, '210,192,160');   // uzak kıyı
  R.kat(2, .75, .2); K_deniz(R, t, 520, 1200, { v0: .6, v1: .38, n: 36, tohum: 9 });
  R.kat(3, 1, .5); K_sur(R, t);
  R.kat(4, 1, .6); K_surOn(R, t);
  { const x = lerp(1440, 1566, kc), w = G_yuru(1440, 1566, kc, 92), y = 430; K_kalkan(R, 1412, 418, 12, ti, { koyu: 1 }); K_tiran(R, { x, y, boy: 92, f: 1, poz: w.poz, faz: w.faz, go: w.go, t, ruz: 1, flap: true }); }
  { const kx = 1740, ky = 590 + Math.sin(t * 1.4) * 3, a = Math.sin(t * 1.1) * .08; R.koyu(yolMat(P.sp([[kx - 40, ky - 8], [kx + 40, ky - 8], [kx + 30, ky + 6], [kx - 30, ky + 6]], true, .6), new DOMMatrix().translate(kx, ky).rotate(a * 57.3).translate(-kx, -ky)), { pay: 2, payA: .4 }); }   // tek kayık (direksiz)
  R.kat(5, 1.15, .3); for (const [x, y, s, f, dx, dy] of K_GEM) G_gemi(R, x + dx * yz, y + dy * yz, s * .9, t, { f, pay: 2, yelken: 1, su: false })   /* gemi birleştirmesi: tek çizim G_gemi */; R.sis(.3, '200,184,156');
}, { yuz: [100, 520, 1100, 520], tiran: [1380, 320, 160, 130], kacmayi: [1420, 320, 220, 120] },
  [[0, { x: 960, y: 560, z: 1.0 }], [K_k('P141', 3.1), { x: 1006, y: 540, z: 1.06 }, E.lin], [K_k('P141', 3.7), { x: 1480, y: 450, z: 3.3 }, E.io2], ['@kacmayi', { x: 1482, y: 450, z: 3.31 }, E.lin], [1, { x: 1530, y: 452, z: 3.38 }, E.lin]],
  { tr: { type: 'zaman', dur: .6 }, ust: (ctx, st) => { const s0 = K_soz('P141', 'yıl'); K_damga(ctx, ['Sicilya', 'MÖ 403 dolayı'], 330, 150, st.t, s0, s0 + 2.6); /* sol üst açık gök (gemiler sol altta, tiran sağda); `yıl`da basılır, itme kuleyi yazının altına getirmeden söner */ } });

// ═══ P142 (588,77; 5,72 sn) yakın, doruğun kafiyesi: nesne yakını; sur taşı, tiranın düz yüzlü kalkanı, kadrajın sağ kenarında pelerinin kenarı (rüzgârda; beden ve baş kadraj dışında).
// İlk saniyeden dostun gölgesi soldan sur taşına düşer ve kalkana doğru uzar (`dostu` çapası atıldı; dost görünmez); `söylüyor`da alçak güneş çekilir, kalkanın yüzü gölgeye girer (orta);
// ekranda alıntı `tiranlık`ta; `kefendir`de rüzgâr kesilir: pelerin kenarı durur, eteği bir kademe iner (yatay biçim yok; uzun dikey kıvrım yok); 1,25 sn sessizlikte kamera çok yavaş iter ═══
pf('P142', (R, st) => { const t = st.t, B = K_B('P142'), lt = fT(t) - B, so = ey(st, 'soyluyor', .45, E.out3), K = E_(st, 'kefendir'), ke = ey(st, 'kefendir', .4, E.out2), tt = Math.min(fT(t), K), ds = E.out2(clamp(lt / 1.4)), P = K_P;
  R.havuz(lerp(820, 640, so), lerp(700, 640, so), lerp(1300, 900, so), { kar: lerp(.34, .55, so), isi: lerp(.12, .22, so), renk: '255,206,150' });   // odak: konuşan dost (ışık göğüste; başın arkasında yuvarlak ışık yok)
  R.kat(0, .85, 0); R.tonGrad(P.rect(-900, -600, 3800, 1160), .7, .56, -100, 560); R.ton(P.rect(-900, 560, 3800, 1400), .46, 1, { kw: 3 });   // gök + sur korkuluğu
  { const r = rng(17); for (let j = 0; j < 4; j++) { const y = 566 + j * 130; for (let i = 0; i < 9; i++) { const x = -700 + i * 330 + (j % 2) * 165; R.ton(P.rect(x + 5, y + 5, 320, 120), .46 + (r() - .5) * .08, 1, { kw: 3 }); } } }
  // dost (solda; yüzsüz profil, omuz ve yen ağzı; ilk saniyeden yarım adım içeri eğilir)
  R.kat(2, 1, .7); { const k = KISI.yap({ cins: 'e', yas: .66, donem: '532', sac: 'kisa', x: lerp(360, 470, ds), y: 1760, boy: 1560, f: 1, basEgim: lerp(.02, .1, so) }); R.koyu(k.koyu, { payA: .5 }); if (k.ic.l.length) R.ic(k.ic, 5);
    const [ox, oy] = k.omuz, mx = ox + k.boy * .1, my = oy + k.boy * .2; { const a = lerp(1.0, .32, so), c = Math.cos(a), sn = Math.sin(a), nx = -sn, ny = c, L = 170, Q = (s, w) => [mx + c * s + nx * w, my + sn * s + ny * w];   /* yen: uca doğru incelir, ağzı aşağı sarkan üçgen kumaş kıvrımıyla biter (el yok) */
      R.koyu(P.sp([Q(0, -50), Q(L * .55, -38), Q(L, -26), Q(L + 18, -16), [Q(L + 6, 0)[0], Q(L + 6, 0)[1] + 58], Q(L - 14, 30), Q(L * .55, 36), Q(0, 46)], true, .55), { payA: .5 });
      R.ic(P.sp([Q(L - 10, -20), Q(L - 2, 4), [Q(L - 8, 20)[0], Q(L - 8, 20)[1] + 22]], false, .8), 3); } }   // yen ağzı göğüs hizasında tirana döner (düz kalkık kol yok)
  // tiran (sağda, kadraj kenarında; gölgede; pelerin rüzgârda, `kefendir`de durur ve eteği iner)
  R.kat(3, 1.05, .6); { const k = KISI.yap({ cins: 'e', yas: .55, donem: '532', sac: 'kisa', x: 1560, y: 1800, boy: 1600, f: -1, basEgim: .04 }), [sx, sy] = k.omuz, bx = sx + k.boy * .1;
    const am = 1 - ke, dr = 120 * ke, pts = [[sx, sy + 6]]; for (let j = 0; j <= 10; j++) { const u = j / 10, y = sy + 20 + u * (520 + dr); pts.push([bx + 20 + am * ((70 + 150 * u) + 30 * Math.sin(tt * 4.6 + u * 6) + 14 * Math.sin(tt * 7.3 + u * 11)) + (1 - am) * 18 * u, y]); } pts.push([bx - 30, sy + 540 + dr], [sx - 40, sy + 300]);   /* sırtta pelerin: rüzgârda sağa savrulur; `kefendir`de sırta düşer, etek iner */
    R.koyu(P.sp(pts, true, .6), { payA: .4, renk: 'rgb(26,19,14)' }); R.koyu(k.koyu, { payA: .4, renk: 'rgb(18,13,10)' }); }
}, { soyluyor: [560, 520, 560, 460], kefendir: [1640, 420, 280, 660] },
  [[0, { x: 960, y: 560, z: 1.0 }], ['@kefendir', { x: 972, y: 563, z: 1.035 }, E.lin], [1, { x: 978, y: 565, z: 1.05 }, E.lin]],
  { ust: (ctx, st) => { const s0 = K_soz('P142', 'tiranlık'); K_alinti(ctx, 'Tiranlık güzel bir kefendir.', 960, 110, st.t, s0, s0 + 3.2, { px: 84 }); } });

// ═══ P143 (594,49; 5,73 sn) ayrıntı: iki şerit alt alta, satırlar hizalı: üstte rulo kenarlı şerit (Diodoros; filmde rulo yalnız burada), altta temiz açık Savaşlar şeridi (Prokopios).
// `yazdığı`nda alt şeridin temiz sayfası ışık alır (alt); `tek`te iki satırda aynı sözcüğün yeri ışık alır (orta); `tiranlık`ta üst sözcük yeri koyulaşır (üst); `hükümdarlık`ta alt sözcük yeri koyulaşır (alt).
// Üst üste yapıştırma yok; ekranda iki sözcük kendi şeridinin yanında (P144'e 1,5 sn taşar) ═══
const K_SOZX = [880, 1070];
function K_satirSoz(R, x0, x1, y, v, a = 1, tohum = 1) { const r = rng(tohum); let x = x0; while (x < x1) { const w = 60 + r() * 120, e = Math.min(x + w, x1); if (!(e > K_SOZX[0] - 20 && x < K_SOZX[1] + 20)) { const pts = []; for (let xx = x; xx < e; xx += 8) pts.push([xx, y + Math.sin(xx * .1 + tohum) * 5 + (r() - .5) * 2]); if (pts.length > 1) R.cizgi(K_P.sp(pts, false, .6), 3, v, a); } x = e + 26 + r() * 14; } }
function K_sozYer(R, y, v, a, tohum) { const r = rng(tohum), pts = []; for (let xx = K_SOZX[0]; xx < K_SOZX[1]; xx += 7) pts.push([xx, y + Math.sin(xx * .13 + tohum) * 6 + (r() - .5) * 3]); R.cizgi(K_P.sp(pts, false, .6), 3 + 5 * a, lerp(v, .06, a), 1); }
pf('P143', (R, st) => { const t = st.t, ya = ey(st, 'yazdigi', .45, E.out3), te = ey(st, 'tek', .4, E.out3), ti = ey(st, 'tiranlik', .35, E.out3), hu = ey(st, 'hukumdarlik', .35, E.out3), P = K_P;
  R.palet('krem'); R.havuz(960, 520, 1400, { kar: .48, isi: .1, renk: '255,228,186' });
  R.kat(0, .9, 0); R.ton(P.rect(-900, -600, 3800, 2400), .22, 1, { kenar: false }); for (let i = 0; i < 12; i++) R.cizgi(P.sp([[-900, i * 120 - 200], [960, i * 120 - 186], [2900, i * 120 - 206]], false, .7), 3, .16, .5);
  R.kat(2, 1, .8);
  // üst şerit: rulo kenarlı (uçlar kâğıdın kendisi: şerit boyunda silindir; dışa taşan çubuk yok)
  R.ton(P.rect(330, 250, 1260, 180), .72, 1, { kw: 4 }); for (const x of [270, 1590]) { R.dolgu(P.rect(x, 246, 60, 188), g => { const gr = g.createLinearGradient(x, 0, x + 60, 0); gr.addColorStop(0, R.renk(.5)); gr.addColorStop(.45, R.renk(.82)); gr.addColorStop(1, R.renk(.48)); return gr; }); R.cizgi(P.rect(x, 246, 60, 188), 2, .4, .6); }
  K_satirSoz(R, 380, 1540, 340, .22, .9, 3); K_sozYer(R, 340, .26, ti, 5);
  // alt şerit: temiz Savaşlar şeridi
  R.ton(P.rect(270, 600, 1380, 180), lerp(.6, .93, ya), 1, { kw: 4 }); K_satirSoz(R, 330, 1600, 690, .2, .9, 7); K_sozYer(R, 690, .24, hu, 9);
  if (te > 0) { R.kat(3, 1, 0); for (const y of [340, 690]) K_dol(R, P.sp([[K_SOZX[0] - 30, y - 34], [K_SOZX[1] + 30, y - 34], [K_SOZX[1] + 40, y], [K_SOZX[1] + 30, y + 34], [K_SOZX[0] - 30, y + 34], [K_SOZX[0] - 40, y]], true, .7), 'rgba(255,238,196,1)', .7 * te * (1 - .5 * (y < 500 ? ti : hu)), 3); }
}, { yazdigi: [270, 600, 600, 180], tek: [850, 290, 260, 450], tiranlik: [860, 300, 230, 80], hukumdarlik: [860, 650, 230, 80] },
  [[0, { x: 960, y: 584, z: 1.02 }], [1, { x: 966, y: 577, z: 1.07 }, E.lin]],   /* iki şerit birlikte ekranda ~40 px yukarı (v7): alt yazı şeridin altında boşlukla */
  { ust: (ctx, st) => { const F = FILMI.P143, s1 = K_soz('P143', 'tiranlık'), s2 = K_soz('P143', 'hükümdarlık'); K_alinti(ctx, 'tiranlık', 975, 108, st.t, s1, F.bas + F.sure - .02); K_alinti(ctx, 'hükümdarlık', 975, 816, st.t, Math.min(s2, F.bas + F.sure - 1.75), F.bas + F.sure - .02);   /* yeniden kurgu (Neon): ≥ 1,5 sn okunsun */   /* kitap gelmeden söner (sayfa kenarına binmesin) */ } });

// ── okurun masası (KODEKS-MASA bugün kipi; P128'in masası): duvar, pencere (kayıtsız düz cam), masa, lamba (kısa kalın gövde + koni abajur; kol yok), not fişleri, açık kitap.
// Kitabın iki sayfası P144b'nin sahnesidir: solda tiran, sağda Theodora; iki kâğıt kesik `yana`da oluğun üstünde birleşir. o: { lamba, ku sur yapışması, ti kalkan ışığı, ya birleşme } ──
function K_okur(R, t, o = {}) { const P = K_P, la = o.lamba || 0;
  R.kat(0, .7, 0); R.ton(P.rect(-900, -700, 3800, 1140), .3, 1, { kenar: false }); R.ton(P.rect(1290, 70, 360, 340), .24, 1, { kw: 3 }); R.tonGrad(P.rect(1306, 86, 328, 308), .8, .66, 86, 394);   // duvar, pencere (alacakaranlık)
  R.ton(P.sp([[1240, 50], [1300, 50], [1310, 240], [1290, 430], [1236, 430]], true, .6), .4, 1, { kw: 2 });   // perde (yan)
  R.kat(1, .9, .3); R.ton(P.rect(-900, 420, 3800, 1200), .28, 1, { kw: 4 }); for (let i = 0; i < 9; i++) R.cizgi(P.sp([[-900, 460 + i * 80], [960, 462 + i * 84], [2900, 458 + i * 80]], false, .7), 2.4, .22, .5);   // masa
  R.kat(2, 1, .6); for (const [x, y, a, w] of [[1390, 720, .12, 210], [1440, 900, -.08, 190], [330, 860, .06, 200]]) { const M = new DOMMatrix().translate(x, y).rotate(a * 57.3); R.ton(yolMat(P.rect(-w / 2, -60, w, 120), M), .84, 1, { kw: 2 }); for (let i = 0; i < 4; i++) R.cizgi(yolMat(P.poly([[-w / 2 + 16, -34 + i * 22], [w / 2 - 30 - (i % 2) * 30, -34 + i * 22]], false), M), 2, .5, .6); }   // not fişleri (okunmaz)
  // kitap: sol ve sağ sayfa, oluk
  R.ton(P.poly([[630, 856], [1290, 856], [1296, 870], [624, 870]]), .5, 1, { kw: 2 });
  const sl = P.poly([[640, 452], [952, 440], [958, 852], [640, 846]]), sg = P.poly([[968, 440], [1282, 452], [1282, 846], [962, 852]]);
  R.ton(sl, .88, 1, { kw: 3 }); R.ton(sg, .88, 1, { kw: 3 }); R.dolgu(P.rect(930, 440, 60, 414), g => { const gr = g.createLinearGradient(930, 0, 990, 0); gr.addColorStop(0, 'rgba(60,44,30,0)'); gr.addColorStop(.5, 'rgba(60,44,30,.35)'); gr.addColorStop(1, 'rgba(60,44,30,0)'); return gr; });
  { const k = Math.sin(t * 2.1) * .5 + .5; R.ton(P.poly([[1282, 452], [1240, 450 - 6 * k], [1282, 494 + 4 * k]]), .8, 1, { kw: 2 }); }   // sayfa köşesi kıpırdıyor
  // iki kâğıt kesik (sayfalara yapışık): sol tiran, sağ Theodora; `yana`da oluğa doğru kayar
  const ya = o.ya || 0, dl = 26 * ya, dr = -26 * ya, kl = P.rect(664 + dl, 466, 270, 360), kr = P.rect(986 + dr, 466, 270, 360);
  R.kat(3, 1, .7); R.ton(kl, .8, 1, { kw: 3 }); R.ton(kr, .8, 1, { kw: 3 });
  R.klipYol(kl); R.tonGrad(P.rect(600, 466, 400, 360), .84, .7, 466, 826); K_tiran(R, { x: 790 + dl, y: 900, boy: 430, f: 1, poz: 'dur', t, ruz: .6 }); R.klipBitir();
  R.klipYol(kr); R.tonGrad(P.rect(960, 466, 400, 360), .84, .7, 466, 826); theo(R, { x: 1124 + dr, y: 900, boy: 430, f: -1, poz: 'dur', ruzgar: .1 * Math.sin(t * .8) }, 1, true); R.klipBitir();
  R.kat(4, 1, .6); const sur = (x0, A, sc) => { const q = K_P.P(p => { p.moveTo(x0, 826); p.lineTo(x0, 736); for (let x = x0; x < x0 + 270; x += 38) { p.lineTo(x, 718); p.lineTo(x + 22, 718); p.lineTo(x + 22, 736); p.lineTo(Math.min(x + 38, x0 + 270), 736); } p.lineTo(x0 + 270, 826); p.closePath(); }); R.ton(K_yap(q, x0 + 135, 780, sc), .46, A, { kw: 2 }); };
  sur(664 + dl, 1, 1); if ((o.ku || 0) > 0) sur(986 + dr, clamp(o.ku * 3), D_yap(o.ku));   // sur kesiği (dişler geniş ve alçak)
  K_kalkan(R, 880 + dl, 704, 34, o.ti || 0, { koyu: 1, isikAc: 1 });   // `tiranla`: koyu disk bir kademe aydınlanır (halka yok)
  R.kat(5, 1, .8); { const sh = P.poly([[350, 470], [510, 470], [478, 372], [382, 372]]); R.ton(P.ell(430, 640, 88, 20), .2, 1, { kw: 2 }); R.ton(P.rect(416, 468, 28, 172), .22, 1, { kw: 2 }); R.ton(sh, lerp(.3, .82, la), 1, { kw: 3 });
    if (la > 0) K_ust(R, P.ell(430, 470, 78, 8), 'rgb(255,236,196)', .8 * la); }   // lamba (kısa kalın gövde, koni abajur)
}
// ═══ P144 (600,22; 5,12 sn) geniş → orta (P144a + P144b): okurun masası genişte (bugün); P143'ün iki sözcüğü ilk 1,5 sn sürer. `aslını`da lamba yanar, açık kitap ışık alır (üst);
// 1,05-2,05 sn kamera kitaba iter: sayfanın içi: solda tiran (düz kalkan, pelerin), sağda mor mantolu Theodora (diz üstü, yüzsüz), aradaki oluk açık. `kuşatılmış`ta Theodora'nın yarısına
// da sur kesiği yapışır (sağ); `tiranla`da tiranın kalkanı ışık alır (sol); `yana`da iki kâğıt birbirine kayar, kenarları oluğun üstünde birleşir (orta; `yan` çapası atıldı, `yana` sözcüğü) ═══
pf('P144', (R, st) => { const t = st.t, as = ey(st, 'aslini', .4, E.out3), ku = ey(st, 'kusatilmis', .35, E.out2), ti = ey(st, 'tiranla', .4, E.out3), ya = ey(st, 'yana', .55, E.out3);
  R.havuz(lerp(700, 860, as), lerp(560, 600, as), lerp(700, 1150, as), { kar: lerp(.66, .44, as), isi: .22 * as, renk: '255,214,160', parla: { x: 430, y: 430, r: 90, a: .45 * as } });
  K_okur(R, t, { lamba: as, ku, ti, ya });
}, { aslini: [330, 360, 960, 500], kusatilmis: [980, 700, 280, 140], tiranla: [830, 660, 100, 90], yana: [900, 460, 120, 370] },
  [[0, { x: 960, y: 540, z: 1.0 }], ['@aslini', { x: 962, y: 545, z: 1.03 }, E.lin], [K_k('P144', .95), { x: 965, y: 551, z: 1.055 }, E.lin], [K_k('P144', 1.85), { x: 960, y: 646, z: 2.5 }, E.io2], [1, { x: 960, y: 648, z: 2.58 }, E.lin]],
  {});   /* P143'ün sözcükleri P144'e taşmaz (kitap gelmeden söner) */

// ═══ P145 (605,34; 4,51 sn) yakın: nesne yakını: birleşik kâğıt (P144'ün iki yarısı), aradaki birleşme kenarı; ışık kayıyor. Yarılardaki kesikler küçük (Theodora kadrajın üçte birinden küçük).
// `tarihçiler`de kâğıdın sol kenarı koyudan ışığa çıkar (sol); `övgü`de Theodora'nın yarısına ışık düşer (sağ); `ince`de birleşme kenarından içeri ince bir yırtık ilerler (orta);
// `iğne` (çapa atıldı) kamera yırtığa iter (3,1-4,3 sn; baş kadraj dışında kalır) ═══
const K_YIRT = (() => { const r = rng(83), out = []; for (let i = 0; i <= 18; i++) { const u = i / 18; out.push([960 + 190 * u + (i ? (r() - .5) * 7 : 0), 286 + 186 * u + Math.sin(u * 5.5) * 9 + (i ? (r() - .5) * 6 : 0)]); } return out; })();   // düzensiz ama düzgün akan yırtık (zikzak yok: şimşek okunmasın)
pf('P145', (R, st) => { const t = st.t, th = ey(st, 'tarihciler', .5, E.out3), ov = ey(st, 'ovgu', .5, E.out3), ic = ey(st, 'ince', .8, E.out3), P = K_P;
  R.havuz(lerp(700, 1220, ov), 520, 1300, { kar: .5, isi: .12 + .1 * ov, renk: '255,220,170' });
  R.kat(0, .9, 0); R.ton(P.rect(-900, -600, 3800, 2400), .2, 1, { kenar: false }); for (let i = 0; i < 12; i++) R.cizgi(P.sp([[-900, i * 120 - 200], [960, i * 120 - 186], [2900, i * 120 - 206]], false, .7), 3, .15, .5);
  R.kat(2, 1, .8); const kl = P.rect(360, 140, 604, 820), kr = P.rect(956, 140, 604, 820); R.ton(kl, .84, 1, { kw: 4 }); R.ton(kr, .84, 1, { kw: 4 });
  R.cizgi(P.poly([[960, 140], [960, 960]], false), 2.4, .5, .7);   // birleşme kenarı (sur şeridinin altında kalır)
  R.klipYol(kl); R.tonGrad(P.rect(360, 140, 604, 820), .86, .72, 140, 960); K_tiran(R, { x: 640, y: 1000, boy: 330, f: 1, poz: 'dur', t, ruz: .5 }); R.klipBitir();
  R.klipYol(kr); R.tonGrad(P.rect(956, 140, 604, 820), .86, .72, 140, 960); theo(R, { x: 1300, y: 1000, boy: 330, f: -1, poz: 'dur', ruzgar: .08 * Math.sin(t * .8) }, .6 + .4 * ov, true); R.klipBitir();
  R.kat(3, 1, .6); for (const x0 of [360, 956]) { const q = P.P(p => { p.moveTo(x0, 960); p.lineTo(x0, 836); for (let x = x0; x < x0 + 604; x += 70) { p.lineTo(x, 806); p.lineTo(x + 40, 806); p.lineTo(x + 40, 836); p.lineTo(Math.min(x + 70, x0 + 604), 836); } p.lineTo(x0 + 604, 960); p.closePath(); }); R.ton(q, .46, 1, { kw: 2 }); }
  K_kalkan(R, 760, 790, 30, .8, { koyu: 1 });
  
  if (ic > 0) { const dx = .83, dy = -.56, L = 330, tx = 968 + (1 - ic) * 260 * dx, ty = 312 + (1 - ic) * 260 * dy, ex = tx + L * dx, ey = ty + L * dy, nx = -dy, ny = dx, Q = (s, w) => [tx + s * dx + nx * w, ty + s * dy + ny * w];   /* düz, sivri, delikli iğne; ucu birleşme kenarına batar (kesişme yok: kenarda durur) */
    R.kat(4, 1, 0); K_dol(R, P.poly([Q(0, 0), Q(70, 5), Q(L - 8, 5), Q(L, 0), Q(L - 8, -5), Q(70, -5)].map(([x, y]) => [x + 10, y + 12])), 'rgb(30,20,12)', .35, 3);   // gölge
    R.ton(P.poly([Q(0, 0), Q(80, 8), Q(L - 10, 8), Q(L, 0), Q(L - 10, -8), Q(80, -8)]), .82, 1, { kw: 2 }); R.cizgi(P.poly([Q(0, 0), Q(80, 8), Q(L - 10, 8), Q(L, 0), Q(L - 10, -8), Q(80, -8)]), 2.4, .15, .95);
    R.cizgi(P.poly([Q(90, -2), Q(L - 20, -2)], false), 1.6, .97, .8); R.ton(P.ell(...Q(L - 32, 0), 16, 3.6, Math.atan2(dy, dx)), .3, 1, { kenar: false });   // parıltı, delik
  }
  R.kat(6, 1, 0); K_dol(R, P.rect(360, 140, 320, 820), 'rgba(18,12,8,1)', .55 * (1 - th)); K_dol(R, kr, 'rgba(18,12,8,1)', .32 * (1 - ov)); if (ov > 0) R.isik(1300, 820, 300, .28 * ov);
}, { tarihciler: [360, 140, 320, 820], ovgu: [960, 140, 600, 820], ince: [950, 100, 330, 230] },
  [[0, { x: 960, y: 548, z: 1.0 }], [K_k('P145', 3.1), { x: 964, y: 544, z: 1.03 }, E.lin], [K_k('P145', 4.3), { x: 1050, y: 330, z: 1.9 }, E.io2], [1, { x: 1054, y: 330, z: 1.92 }, E.lin]]);

// ═══ P146 (609,85; 3,16 sn) ayrıntı: boş açık sayfa, kalem yok; ışık kayıyor. `tek`te üst yarıdaki silik satır çizgileri solar, yalnız biri kalır (üst);
// `satır` (çapa atıldı) kalan tek çizgi kazınır (orta; sözcüksüz, hep aynı yönde eğik kazıma); `yok`ta sayfanın ışığı söner, kâğıt dokusu kalır ═══
pf('P146', (R, st) => { const t = st.t, B = K_B('P146'), lt = fT(t) - B, te = ey(st, 'tek', .5, E.out3), kz = K_u(st, E_(st, 'tek') + .48, .62, E.lin), yo = ey(st, 'yok', .5, E.out3), P = K_P;
  R.palet('krem'); R.havuz(lerp(760, 1120, clamp(lt / 3.2)), 470, 1500, { kar: lerp(.28, .78, yo), isi: lerp(.14, 0, yo), renk: '255,230,192' });
  R.kat(0, .9, 0); R.ton(P.rect(-900, -600, 3800, 2400), .9, 1, { kenar: false }); { const r = rng(61); for (let i = 0; i < 60; i++) { const x = -400 + r() * 2700, y = -200 + r() * 1500, l = 10 + r() * 40, a = r() * 3; R.cizgi(P.poly([[x, y], [x + Math.cos(a) * l, y + Math.sin(a) * l]], false), 1, .78, .5); } }   // kâğıt lifi
  R.dolgu(P.rect(-900, -600, 1100, 2400), g => { const gr = g.createLinearGradient(-200, 0, 200, 0); gr.addColorStop(0, 'rgba(80,60,40,.4)'); gr.addColorStop(1, 'rgba(80,60,40,0)'); return gr; });   // cilt oluğu
  R.kat(1, 1, 0); const KAL = 3; for (let i = 0; i < 8; i++) { const y = 196 + i * 50, kalan = i === KAL; const a = kalan ? 1 - kz : 1 - te; if (a > .01) R.cizgi(P.poly([[300, y], [1640, y]], false), 3.2, .52, .8 * a); }
  if (kz > 0) { const y = 196 + KAL * 50, xe = 300 + 1340 * kz, r = rng(7); for (let x = 300; x < xe; x += 9) { const h = 8 + r() * 10; R.cizgi(P.poly([[x, y + h], [x + 9, y - h]], false), 1.6, .74, .7); }   // kazıma: hep aynı yönde eğik çizikler (kesişme yok)
    R.ton(P.rect(300, y - 7, xe - 300, 14), .94, .5, { kenar: false }); }
  R.kat(6, 1, 0); K_dol(R, P.rect(-900, -600, 3800, 2400), 'rgba(22,15,10,1)', .42 * yo);
}, { tek: [250, 170, 1440, 380], yok: [300, 250, 1300, 600] },
  [[0, { x: 960, y: 540, z: 1.02 }], [1, { x: 976, y: 532, z: 1.08 }, E.lin]]);
