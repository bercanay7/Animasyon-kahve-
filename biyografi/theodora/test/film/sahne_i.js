// sahne_i.js: I. Otuz beş gün sonra (P109, P111, P112, P113, P114; film 454,29-477,55 sn) ve L. Kapanış (P147, P148, P149, P150a, P150b; film 613,01-637,15 sn).
// pf() API (ortak.js); süre, ölçek ve çapalar zaman/film.js'ten. Üst düzey adlar I_ (I bölümü) ve L_ (L bölümü) önekli.
// Doğrudan çağrılan komşu yardımcılar: D_just, D_kisi, D_ust (sahne_d.js), E_toz, E_dol (sahne_e.js), F_kume (sahne_f.js), H_soz, H_u, H_cukur, H_IZV, H_KUM (sahne_h.js);
// kanca: KIZ, UC, ey, fT, katla; eklenti: HIPO, GEMI, KAGIT, dizKalkik, kurdele, okre.
// Sabitler (cekim.md): 1 tempo, 2 VURGU (mor yalnız Theodora: bu iki bölümde yalnız P148'deki kızın kurdelesi), 3 kit (yüz yok, el yok), 7 hassasiyet
// (minare, alem, haç, hale, darağacı, cemaat/saf yok), 9 Hipodrom, 10 gemi (eğik seren, fener yalnız P150).
// Merkez notları: 537 silueti basık kubbe, haçsız, alemsiz, payandasız; bugünkü bina yalnız kubbe (kırpılmış, minare ve alem kadraj dışında);
// L sonu: kum (P148, "OTUZ YIL ÖNCE" aynası), Sultanahmet kesiti (P149), kapanış sorusu (P150a), bitiş ekranı (P150b; kartlara gökte yer).
'use strict';
const I_P = YOL;
// ── ortak yardımcılar (ortak dosyaya öneri: raporda) ──
// ekran damgası (Sabit: Bebas 112 px, büyükten 0,18 sn'de oturur, ≤ 3 sn). o.koyu: açık zemin için koyu mürekkep; o.rot eğim (ayna için +)
function I_damga(ctx, s, x, y, t, t0, t1, o = {}) { if (t < t0 || t > t1) return; const u = clamp((t - t0) / .18), a = clamp((t1 - t) / .25), sc = lerp(o.sc0 ?? 1.3, 1, E.out2(u)), px = o.px ?? 112;
  ctx.save(); ctx.globalAlpha = a; ctx.translate(x, y); ctx.rotate(o.rot ?? -.04); ctx.scale(sc, sc); s = trBuyuk(s); ctx.font = `400 ${px}px "Bebas Neue"`; ctx.letterSpacing = (px > 80 ? 4 : 3) + 'px'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  const w = ctx.measureText(s).width + px * .72, h = px * 1.5, ink = o.koyu ? 'rgba(40,30,22,.92)' : 'rgba(236,226,204,.92)', m = px * .11;
  ctx.strokeStyle = ink; ctx.lineWidth = px * .045; ctx.strokeRect(-w / 2, -h / 2, w, h); ctx.lineWidth = px * .02; ctx.strokeRect(-w / 2 + m, -h / 2 + m, w - 2 * m, h - 2 * m);
  ctx.fillStyle = ink; if (!o.koyu) { ctx.shadowColor = 'rgba(0,0,0,.5)'; ctx.shadowBlur = px * .16; } ctx.fillText(s, 0, px * .035); ctx.restore(); }
// sayfa geri kayar (cekim.md P114: "I02b'nin ters hareketi"): önceki sayfa sola kayıp çekilir, altında yeni plan kalır. Motor değişmez; gecis sözlüğüne yeni ad eklenir.
if (!KOLAJ.gecis.I_geri) KOLAJ.gecis.I_geri = (ctx, eski, p) => { const e = E.io3(p); ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.shadowColor = 'rgba(15,9,4,.6)'; ctx.shadowBlur = 30 * RS; ctx.shadowOffsetX = 12 * RS; ctx.drawImage(eski, -DW * e, -e * 30 * RS, DW, DH); ctx.restore(); };
// yatık taş blok (kızakta): merkez alt (x, y), genişlik w, yükseklik h
const I_blok = (x, y, w, h, a = 0) => { const c = Math.cos(a), s = Math.sin(a), T = ([u, v]) => [x + u * c - v * s, y + u * s + v * c]; return I_P.poly([[-w / 2, 0], [w / 2, 0], [w / 2, -h], [-w / 2 + h * .1, -h * 1.02]].map(T)); };
// ışık şeridi (yan pencereden; dünya çokgeni), yarı saydam sıcak dolgu
const I_GR = document.createElement('canvas').getContext('2d');   // degrade üretici (dünya koordinatı)
const I_huzme = (R, pts, a, renk = '255,232,190') => { if (a <= .01) return; E_dol(R, I_P.poly(pts), `rgba(${renk},${.32 * a})`, 1, 6); };

// ═══════════ I. OTUZ BEŞ GÜN SONRA ═══════════
// ═══ YIKINTI, 35 gün sonra (P109 = P109 + P110): tek dünya ═══
// zy ufuk, duvar (alçak, eni boyundan geniş, tepesi kırık ve eğik; sütun yok, duman yok), kirişler yatık ve paralel, temel, rampa + kızak + blok
const I_YK = { zy: 700, wx0: 860, wx1: 1240, wy: 770, kx: 300, ky: 860, tx0: 660, tx1: 1500, ty: 922, rx0: 1500, rx1: 1900, ry0: 828, ry1: 920 };
function I_yikinti(R, t, o = {}) { const { zy, wx0, wx1, wy, tx0, tx1, ty, rx0, rx1, ry0, ry1 } = I_YK;
  // açık gök (sabah), gravür dokusu; gün döngüsünde ton nabzı (o.gun 0..1 parlaklık)
  R.kat(0, .3, 0); R.tonGrad(I_P.rect(-1400, -900, 4800, 1700), lerp(.6, .8, o.gun ?? 1), lerp(.74, .9, o.gun ?? 1), -200, zy); R.resim('gok', null, I_P.rect(-1400, -900, 4800, 1700), [-1400, -700, 4800, 1500], { mod: 'multiply', a: .22 });
  // uzak şehir: alçak çatılar, soluk (kubbe ve kule yok)
  R.kat(1, .55, 0); { const r = rng(109); R.ton(I_P.P(q => { q.moveTo(-1400, zy + 20); let x = -1400; while (x < 3400) { const bw = 70 + r() * 140, bh = 16 + r() * 40; q.lineTo(x, zy - bh); if (r() < .5) q.lineTo(x + bw * .5, zy - bh - bw * .13); q.lineTo(x + bw, zy - bh); x += bw; } q.lineTo(3400, zy + 20); q.closePath(); }), .5, 1, { kw: 2 }); R.sis(.45, '226,214,190'); }
  // kül zemini + kül lekeleri
  R.kat(2, 1, 0); R.tonGrad(I_P.rect(-1400, zy, 4800, 1200), .66, .58, zy, 1200); { const r = rng(110); for (let i = 0; i < 46; i++) R.ton(I_P.ell(-900 + r() * 3700, zy + 30 + r() * 420, 30 + r() * 90, 6 + r() * 14, -.05), .56 + r() * .12, .55, { kenar: false }); }
  // duvar parçasının gölgesi (gün ölçeği): yerde, tabandan güneşin ters yönüne (gx, gy)
  { const [gx, gy] = o.golge || [-160, 40], g = R.g(); R.ton(I_P.rect(0, 0, 1, 1), .5, 0); g.save(); g.fillStyle = 'rgba(46,32,20,.34)'; g.filter = 'blur(2px)'; g.beginPath(); g.moveTo(wx0, wy); g.lineTo(wx1, wy); g.lineTo(wx1 + gx, wy + gy); g.lineTo(wx0 + gx * .9, wy + gy * .9); g.closePath(); g.fill(); g.restore(); }
  // duvar parçası (tek parça; düz ve yuvarlak tepe yok, çıkıntı yok) + kırık derz çizgileri
  R.kat(3, 1, .5); const DV = I_P.poly([[wx0, wy], [wx0, wy - 64], [wx0 + 46, wy - 82], [wx0 + 70, wy - 74], [wx0 + 120, wy - 104], [wx0 + 150, wy - 98], [wx0 + 196, wy - 132], [wx0 + 222, wy - 126], [wx0 + 262, wy - 158], [wx0 + 300, wy - 150], [wx0 + 318, wy - 120], [wx0 + 344, wy - 128], [wx1, wy - 96], [wx1, wy]]); R.ton(DV, .4, 1, { kw: 3 });
  R.klipYol(DV); for (let k = 1; k < 5; k++) { const y = wy - k * 34; R.cizgi(I_P.poly([[wx0 - 10, y], [wx1 + 10, y]], false), 2, .3, .6); for (let x = wx0 + (k % 2) * 40 + 30; x < wx1; x += 84) R.cizgi(I_P.poly([[x, y + 2], [x, y + 32]], false), 2, .3, .5); } R.klipBitir();   /* taş sıraları: kısa derzler sıranın içinde (T birleşim; haç yok) */
  // kömürleşmiş kirişler: hepsi aynı açıda (−0,12), paralel, kesişmez; uçları kırık
  R.kat(3, 1, .6); for (const [x, y, L, w] of [[120, 870, 560, 34], [260, 930, 480, 30], [40, 990, 420, 36]]) { const a = -.12, c = Math.cos(a), s = Math.sin(a), Q = (u, v) => [x + c * u - s * v, y + s * u + c * v];
    R.koyu(I_P.poly([Q(0, 0), Q(L * .5, -2), Q(L, 0), Q(L - w * .4, w * .35), Q(L + w * .2, w * .6), Q(L - w * .2, w), Q(L * .4, w * 1.04), Q(0, w), Q(w * .3, w * .5)]), { pay: 2, payA: .4 });
    R.ic(I_P.poly([Q(L * .1, w * .4), Q(L * .6, w * .4)], false), 2); }
  // yeni temel: açık taş sırası (derzli)
  R.kat(3, 1, .5); R.ton(I_P.rect(tx0, ty - 34, tx1 - tx0, 40), .76, 1, { kw: 3 }); R.ton(I_P.rect(tx0, ty - 34, tx1 - tx0, 8), .84, 1, { kenar: false }); for (let x = tx0 + 96; x < tx1; x += 96) R.cizgi(I_P.poly([[x, ty - 30], [x, ty + 4]], false), 2, .58, .7);
  // rampa: döşeme taşlarından alçak eğik set (toprak tümsek değil); taş levhalar
  R.ton(I_P.poly([[rx0, ry1 + 6], [rx0, ry1 - 8], [rx1, ry0], [rx1 + 120, ry0], [rx1 + 120, ry1 + 6]]), .5, 1, { kw: 3 });
  for (let i = 0; i < 6; i++) { const u = i / 6, x = lerp(rx0, rx1, u), y = lerp(ry1 - 8, ry0, u); R.cizgi(I_P.poly([[x, y], [x + 8, y + 20]], false), 2, .38, .7); }
}
// kızak + blok: u 0 (rampa başı) .. 1 (temelin sağ ucuna oturdu)
function I_kizak(R, u) { const { rx0, rx1, ry0, ry1, tx1, ty } = I_YK, a0 = Math.atan2(ry0 - ry1 + 8, rx1 - rx0);
  const k = clamp(u * 1.08), x = lerp(rx1 - 80, tx1 - 130, E.in2(k)), y = k < .86 ? lerp(ry0 + 4, ry1 - 6, E.in2(k / .86)) : lerp(ry1 - 6, ty - 34, E.out2((k - .86) / .14)), a = k < .86 ? a0 : lerp(a0, 0, E.out2((k - .86) / .14)), otur = u >= 1 ? 0 : 0;
  R.kat(4, 1, .6); const c = Math.cos(a), s = Math.sin(a);
  R.ton(I_blok(x, y, 230, 18, a), .22, 1, { kw: 2 });   // kızak (alçak, koyu ahşap)
  R.ton(I_blok(x, y - 16 * c, 210, 84, a), .5, 1, { kw: 4 }); R.ton(I_blok(x + s * 64, y - 16 * c - 64 * c, 210, 20, a), .66, 1, { kenar: false }); for (const d of [-40, 30]) R.cizgi(I_P.poly([[x + d * c + s * 20, y - 16 * c + d * s - 20 * c], [x + d * c + s * 58 + 6, y - 16 * c + d * s - 58 * c]], false), 1.6, .38, .6);   /* kesme taş: üst yüz açık, yontu izleri */ R.cizgi(I_P.poly([[x - 90 * c + 16 * s, y - 16 * c - 90 * s - 40], [x + 90 * c + 16 * s, y - 16 * c + 90 * s - 40]], false), 2, .48, .6);
  return [x, y]; }
// P109 (454,29; 6,40 sn) geniş → orta. Yıkıntının yeri, açık gök, kül tozu (duman yok). `otuz`da duvar parçasının gölgesi yerde yay çizerek döner (gün ölçeği, ≤ 2 döngü/sn; ~1,3 sn).
// Kamera Jüstinyen'e iter (orta). `yanan`da kömürleşmiş kirişin yanına gelip durur: ayağının dibinden kül kalkar. `yeni`de temelin üstüne ölçü ipi gerilir (alt orta).
// (inşaat: çapa atıldı) taş blok kızağıyla rampadan kendiliğinden kayıp iner, temelin ucuna oturur (sağ). Vinç, direk, halat yok.
pf('P109', (R, st) => { const t = st.t, lt = fT(t) - st.at, O = fT(t) - E_(st, 'otuz'), Y = fT(t) - E_(st, 'yanan'), yn = ey(st, 'yeni', .4, E.out2), IN = H_soz(st, 'inşaat'), ins = clamp((fT(t) - IN) / .9), { wx0, wx1, wy, tx0, tx1, ty, kx } = I_YK;
  // gün döngüsü: `otuz`dan sonra ~1,3 sn, 1,6 döngü/sn (gölge doğudan batıya süpürür; arada kısa karanlık yok, ton nabzı)
  const gd = O > 0 && O < 1.3 ? (O * 1.6) % 1 : O >= 1.3 ? .62 : .3 + .02 * lt, fi = Math.PI * (1 - gd), L = 230, gol = [Math.cos(fi) * L, 18 + Math.sin(fi) * 60], gun = O > 0 && O < 1.3 ? .55 + .45 * Math.sin(Math.PI * gd) : 1;
  R.havuz(1040, 420, 1500, { kar: .26, isi: .08, renk: '255,240,214' });
  I_yikinti(R, t, { golge: gol, gun });
  // Jüstinyen: soldan yürür, `yanan`da kirişin yanında durur (yürüme payı kaymaz: faz = yol / adım)
  const x0 = -140, x1 = 560, T0 = E_(st, 'yanan') - 1.9, u = clamp((fT(t) - T0) / 1.9), xu = 1 - Math.pow(1 - u, 1.6), x = lerp(x0, x1, xu);
  R.kat(4, 1, .7); D_just(R, { x, y: 940, boy: 430, f: 1, poz: u > 0 && u < 1 ? 'yuru' : 'dur', faz: (x - x0) / (430 * .68), go: u < 1 ? Math.min(1, (1 - u) * 6) : 0, ruzgar: .18 + .1 * Math.sin(t * 1.3), basEgim: Y > .4 ? .08 : .02 });
  // `yanan`da ayağının dibinden ve kirişten kül kalkar
  R.kat(5, 1, 0); if (Y > 0) E_toz(R, 600, 930, 300, 90, .75 * (1 - clamp((Y - .6) / 1.0)), .5 + .5 * E.out3(clamp(Y / .3)), t, 109, .84);
  // `yeni`de ölçü ipi temelin üstünde gerilir (iki alçak kazık; ip yerde, açık)
  R.kat(5, 1, 0); for (const xp of [tx0 + 40, tx1 - 40]) R.ton(I_P.poly([[xp - 5, ty - 34], [xp + 5, ty - 34], [xp + 3, ty - 58], [xp - 3, ty - 58]]), .3, 1, { kw: 2 });
  if (yn > 0) { const xe = lerp(tx0 + 40, tx1 - 40, yn), sag = 14 * (1 - yn); R.cizgi(I_P.sp([[tx0 + 40, ty - 52], [(tx0 + 40 + xe) / 2, ty - 50 + sag], [xe, ty - 52 + (yn < 1 ? 6 : 0)]], false, .8), 7, .16, 1); }   /* koyu ip (açık temelin üstünde okunur) */
  I_kizak(R, ins);
  if (ins > .86 && ins < 1.4) E_toz(R, tx1 - 130, ty - 20, 400, 90, .5 * (1 - clamp((ins - 1) / .4)), clamp((ins - .86) / .4), t, 119, .8);
  // kül tozu: rüzgârla yatay sürüklenir (duman değil)
  R.kat(6, 1.1, 0); HIPO.kumTozu(R, t, 760, 1060, .55); HIPO.kumTozu(R, t * 1.3 + 7, 620, 760, .3);
}, { otuz: [880, 700, 640, 160], yanan: [400, 780, 380, 180], yeni: [I_YK.tx0, I_YK.ty - 80, I_YK.tx1 - I_YK.tx0, 70] },
  [[0, { x: 960, y: 540, z: 1.0 }], ['@otuz+0.6', { x: 950, y: 548, z: 1.04 }, E.lin], ['@yanan-1.3', { x: 940, y: 552, z: 1.05 }], ['@yanan-0.5', { x: 880, y: 660, z: 1.5 }, E.io2], ['@yeni+0.5', { x: 900, y: 664, z: 1.51 }, E.lin], [1, { x: 1060, y: 670, z: 1.53 }, E.io2]]);

// ═══ İSKELE VE PENCERE (P111), nesne yakını ═══
// P111 (460,69; 2,68 sn) yakın: taş duvar, kemerli pencere ve iskele. `yıl`da iskele kâğıt kâğıt yükselir (her kat eğik dikmeli; dik + yatay kesişme yok), pencerede güneş döner (≤ 2 döngü/sn; duvar sabit).
// `sürüyor`da kubbe eteğinin bir parçası küçük pencere açıklıklarıyla yukarıdan iner, yerine oturur (kasnak yok). Sonda 0,6 sn sessizlik: sayfa çevrilir.
const I_P111 = { wx: 330, ww: 400, wt: 250, wb: 760, sx0: 1010, sx1: 1680, sb: 1010, kh: 118 };
pf('P111', (R, st) => { const t = st.t, lt = fT(t) - st.at, Yl = fT(t) - E_(st, 'yil'), su = ey(st, 'suruyor', .5, E.out2), { wx, ww, wt, wb, sx0, sx1, sb, kh } = I_P111;
  R.havuz(900, 380, 1400, { kar: .3, isi: .1, renk: '255,232,196' });
  // taş duvar (sabit): derzli kesme taş sıraları
  R.kat(1, .9, 0); R.ton(I_P.P(q => { q.rect(-600, -400, 3100, 1800); H_kemerDelik(q, wx, wb, ww, wt); }), .6, 1, { kenar: false }); for (let k = 0; k < 18; k++) { const y = -370 + k * 76; if (y > 1300) break; R.cizgi(I_P.poly([[-600, y], [2500, y]], false), 2, .5, .6); for (let i = 0; i < 18; i++) { const x = -560 + i * 180 + (k % 2) * 90; if (x > wx - 10 && x < wx + ww + 10 && y + 76 > wt) continue; R.cizgi(I_P.poly([[x, y], [x, y + 76]], false), 2, .5, .5); } }
  // kemerli pencere: içinde gök ve güneş (zaman akışı: `yıl`dan sonra ~1,4 döngü/sn)
  const kl = I_P.P(q => { q.moveTo(wx, wb); q.lineTo(wx, wt + ww / 2); q.arc(wx + ww / 2, wt + ww / 2, ww / 2, Math.PI, 0); q.lineTo(wx + ww, wb); q.closePath(); });
  const gd = Yl > 0 ? (Yl * 1.4) % 1 : .35 + lt * .02, fi = Math.PI * (1 - gd), parl = Yl > 0 ? .45 + .55 * Math.sin(Math.PI * gd) : 1;
  R.kat(0, .9, 0); R.klipYol(kl); R.tonGrad(I_P.rect(wx - 20, wt - 20, ww + 40, wb - wt + 40), lerp(.42, .82, parl), lerp(.56, .9, parl), wt, wb);
  { const gx = wx + ww / 2 + Math.cos(fi) * ww * .62, gy = wb - 40 - Math.sin(fi) * (wb - wt) * .78; R.isik(gx, gy, 120, .5 * parl); R.ton(I_P.ell(gx, gy, 30, 30), .96, .9 * parl, { kenar: false }); }
  R.ton(I_P.P(q => { q.moveTo(wx - 20, wb - 60); for (let i = 0; i <= 8; i++) q.lineTo(wx - 20 + i * (ww + 40) / 8, wb - 70 - (i % 3) * 14); q.lineTo(wx + ww + 20, wb + 20); q.lineTo(wx - 20, wb + 20); q.closePath(); }), .5, 1, { kenar: false });   // pencereden görünen alçak çatılar
  R.klipBitir();
  R.kat(1, .9, .5); R.cizgi(kl, 26, .4, 1); R.cizgi(kl, 6, .7, .8);   // pervaz
  // iskele: kat kat tahta; her katın altında aynı yöne eğik iki dikme (tahtaya değer, kesişmez); `yıl`dan sonra her 0,14 sn'de bir kat yapışır
  R.kat(3, 1, .7); const n = Yl > 0 ? Math.min(8, 2 + Math.floor(Yl / .14) + 1) : 2;
  for (let i = 0; i < n; i++) { const y = sb - i * kh, ui = Yl > 0 && i >= 2 ? clamp((Yl - (i - 2) * .14) / .14) : 1, dy = -24 * (1 - E.out2(ui)), x0 = sx0 + (i % 2) * 24;
    if (ui <= 0) continue; for (const px of [x0 + 70, x0 + 330, x0 + 560]) R.koyu(I_P.poly([[px - 6, y + dy], [px + 6, y + dy], [px + 40, y - kh + 22 + dy], [px + 28, y - kh + 22 + dy]]), { pay: 2, payA: .4 });   // dikme: alttan üste aynı yöne eğik
    R.ton(I_P.rect(x0, y - kh + dy, sx1 - sx0, 22), .32, 1, { kw: 3 }); R.cizgi(I_P.poly([[x0 + 8, y - kh + 11 + dy], [x0 + sx1 - sx0 - 8, y - kh + 11 + dy]], false), 1.5, .5, .6); }
  // kubbe eteğinin parçası: eğri bant + küçük kemerli pencere açıklıkları (açık); `sürüyor`da yukarıdan iner ve oturur
  if (su > 0) { const dy = -260 * (1 - su), cx = 960, cy = 1900 + dy, r0 = 1790, r1 = 1660, a0 = -Math.PI * .5 - .5, a1 = -Math.PI * .5 + .5;
    R.kat(5, 1, .8); R.ton(I_P.P(q => { q.arc(cx, cy, r0, a0, a1); q.arc(cx, cy, r1, a1, a0, true); q.closePath(); }), .5, 1, { kw: 4 });
    for (let i = 0; i < 9; i++) { const an = lerp(a0 + .06, a1 - .06, (i + .5) / 9), rm = (r0 + r1) / 2, px = cx + Math.cos(an) * rm, py = cy + Math.sin(an) * rm; R.ton(I_P.P(q => { q.moveTo(px - 18, py + 36); q.lineTo(px - 18, py - 14); q.arc(px, py - 14, 18, Math.PI, 0); q.lineTo(px + 18, py + 36); q.closePath(); }), .88, 1, { kenar: false }); }
  }
}, { yil: [I_P111.sx0, 640, 700, 260], suruyor: [300, 0, 1320, 240] },
  [[0, { x: 960, y: 580, z: 1.02 }], [1, { x: 966, y: 520, z: 1.05 }, E.lin]]);

// ═══ AYASOFYA 537 (P112) ve BUGÜN (P113) ═══
// Merkez v4: üç izleyici binayı tanımadı. Ortak profil (yan cephe): ana kubbe + eteğinde pencere sırası; iki yanda basamaklı yarım kubbeler (büyük yarım kubbe + alçak eksedra);
// orta kütlenin iki yanında kalın dış payandalar (eğik tepeli, kule değil). Minare yok (537 için kesin karar; bugünkü binada kenarlar kadrajdan taşar, köşeler kırpılmış okunur), haç ve alem yok.
// Kubbe ayrıntısı iki dönemde aynı (558 çöküşü, 562 yenilenmesi görüntüde oynanmaz). o.bugun: açık sıva tonu, payandalar daha iri; o.pen eteğin pencereleri (0 koyu .. 1 açık); o.gun kubbede güneş
const I_AY = { cx: 960, zy: 860, dy: 452, rx: 300, ry: 128 };
const I_PAY = [];
function I_ayProfil(R, t, o = {}) { const { cx, zy, dy, rx, ry } = I_AY, B = !!o.bugun, v = B ? .44 : .36, vk = v - .14, P = I_P;
  R.kat(2, 1, .6); const q = [];
  q.push(P.rect(cx - 1000, zy - 170, 2000, 200));                                   // alçak yan kanatlar (narteks, galeriler): bugünkü binada kadrajın iki kenarından taşar
  q.push(P.rect(cx - 330, dy + 18, 660, zy - dy));                                   // orta kare kütle (kubbeyi taşıyan)
  for (const sg of [-1, 1]) {
    q.push(P.P(p => { p.moveTo(cx + sg * 330, zy - 170); p.lineTo(cx + sg * 330, dy + 30); p.ellipse(cx + sg * 330, zy - 170, 250, zy - 170 - dy - 30, 0, sg > 0 ? -Math.PI / 2 : -Math.PI / 2, sg > 0 ? 0 : -Math.PI, sg < 0); p.closePath(); }));   // büyük yarım kubbe
    q.push(P.P(p => { const ex = cx + sg * 600; p.moveTo(ex - 110, zy - 170); p.ellipse(ex, zy - 170, 110, 70, 0, Math.PI, 0); p.closePath(); }));                   // alçak eksedra yarım kubbesi
    for (const [bx, bw, bt] of B ? [[352, 96, -10], [470, 76, 130]] : [[352, 86, 0]]) { const x0 = cx + sg * bx - bw / 2, yi = dy + bt, yo = dy + bt + bw * .9; R.kat(2, 1, .6); I_PAY.push(P.poly([[x0, zy], [x0, sg > 0 ? yi : yo], [x0 + bw, sg > 0 ? yo : yi], [x0 + bw, zy]])); }   // dış payandalar: kalın, tepesi dışa doğru eğik (sivri tepe yok: kule okunmasın)
  }
  q.push(P.rect(cx - rx - 14, dy - 30, 2 * rx + 28, 48));                             // kubbe eteği (pencere kuşağı)
  const kub = P.P(p => { p.ellipse(cx, dy - 28, rx, ry, 0, Math.PI, 0); p.closePath(); }); q.push(kub);
  for (const p of q) R.ton(p, v, 1, { kw: 3 }); for (const p of q) R.ton(p, v, 1, { kenar: false }); for (const p of I_PAY.splice(0)) { R.ton(p, v - .1, 1, { kw: 3 }); R.cizgi(p, 2, v - .2, .5); }   /* payandalar kütleden bir ton koyu, ayrı kâğıt */
  if (B) { R.klipYol(kub); for (let i = -7; i <= 7; i++) { const u = i / 8; R.cizgi(P.sp([[cx + u * rx * .08, dy - 28 - ry], [cx + u * rx * .7, dy - 28 - ry * .6], [cx + u * rx, dy - 28]], false, .9), 2, v - .1, .7); } R.klipBitir(); }   // kurşun dilimleri
  // yarım kubbelerde gölgeli yüz, kubbede ışık
  R.ton(P.P(p => { p.ellipse(cx - 50, dy - 40, rx * .7, ry * .7, -.05, Math.PI * 1.05, Math.PI * 1.6); p.lineTo(cx - 50, dy - 40); p.closePath(); }), v + .08, .6, { kenar: false });
  if ((o.gun || 0) > 0) { R.klipYol(kub); E_dol(R, P.ell(cx - 60, dy - 90, rx * lerp(.3, 1, o.gun), ry * lerp(.4, 1, o.gun)), `rgba(255,236,196,${.6 * o.gun})`, 1, 24); R.klipBitir(); }
  // pencereler: orta kütlede büyük kemer altı iki sıra (timpan), kanatlarda alçak sıra; koyu
  const pen = (x, y, w, h) => R.ton(P.P(p => { p.moveTo(x, y + h); p.lineTo(x, y + w / 2); p.arc(x + w / 2, y + w / 2, w / 2, Math.PI, 0); p.lineTo(x + w, y + h); p.closePath(); }), vk, 1, { kenar: false });
  for (let i = 0; i < 7; i++) pen(cx - 250 + i * 72, dy + 70, 34, 56); for (let i = 0; i < 5; i++) pen(cx - 190 + i * 84, dy + 170, 40, 70);
  for (let i = 0; i < 14; i++) { const x = cx - 960 + i * 140; if (Math.abs(x + 20 - cx) < 420) continue; pen(x, zy - 120, 34, 60); }
  // kubbe eteğindeki küçük pencereler (sayı verilmez); aralarında küçük ayaklar
  for (let i = 0; i < 20; i++) { const x = cx - rx + 4 + i * (2 * rx - 8) / 20, vv = B ? .82 : lerp(.16, .9, clamp((o.pen || 0) * 1.6 - i * .03)); R.ton(I_P.P(p => { p.moveTo(x + 4, dy + 4); p.lineTo(x + 4, dy - 17); p.arc(x + 11, dy - 17, 7, Math.PI, 0); p.lineTo(x + 18, dy + 4); p.closePath(); }), vv, 1, { kenar: false }); }
  // ön: alçak çatılar
  R.kat(3, 1.1, .5); { const r = rng(538); R.koyu(P.P(p => { p.moveTo(-1200, 1300); p.lineTo(-1200, 960); let x = -1200; while (x < 3200) { const bw = 120 + r() * 180, bh = 10 + r() * 50; p.lineTo(x, 960 - bh); if (r() < .6) p.lineTo(x + bw * .5, 960 - bh - bw * .16); p.lineTo(x + bw, 960 - bh); x += bw; } p.lineTo(3200, 1300); p.closePath(); }), { pay: 3, payA: .35 }); }
  return kub; }
function I_ay537(R, t, o = {}) { const { zy } = I_AY;
  R.kat(0, .3, 0); R.tonGrad(I_P.rect(-1200, -900, 4400, 1900), .78, .9, -100, zy); R.resim('gok', null, I_P.rect(-1200, -900, 4400, 1900), [-1200, -700, 4400, 1700], { mod: 'multiply', a: .2 });
  R.kat(1, .6, 0); { const r = rng(537); R.ton(I_P.P(q => { q.moveTo(-1200, zy + 40); let x = -1200; while (x < 3200) { const bw = 70 + r() * 150, bh = 20 + r() * 46; q.lineTo(x, zy - bh); if (r() < .5) q.lineTo(x + bw * .5, zy - bh - bw * .13); q.lineTo(x + bw, zy - bh); x += bw; } q.lineTo(3200, zy + 40); q.closePath(); }), .56, 1, { kw: 2 }); R.sis(.4, '230,218,194'); }
  return I_ayProfil(R, t, o); }
// kuş (kâğıt kesik, kanat çırpma ≤ 2/sn): x, y, s, faz
function I_kus(R, x, y, s, faz) { const k = Math.sin(faz * TAU) * .6; R.koyu(I_P.P(q => { q.moveTo(x - s, y - s * .25 * k - s * .1); q.quadraticCurveTo(x - s * .4, y - s * .45 * k - s * .2, x, y); q.quadraticCurveTo(x + s * .4, y - s * .45 * k - s * .2, x + s, y - s * .25 * k - s * .1); q.quadraticCurveTo(x + s * .4, y - s * .1 * k + s * .05, x, y + s * .16); q.quadraticCurveTo(x - s * .4, y - s * .1 * k + s * .05, x - s, y - s * .25 * k - s * .1); q.closePath(); }), { pay: 2, payA: .3 }); }
// P112 (463,37; 2,36 sn) geniş: sayfa çevrilir (büyük sıçrama). 537 silueti; kuşlar kubbenin önünden geçer. `Aralık`ta damga (sol üst).
// `otuz`da kubbe eteğini örten düz, çizgisiz yapım örtüsü kâğıdı aşağı kayıp çıkar (Ön sınama 26 yedeği); (açılan: çapa atıldı) eteğin küçük pencereleri koyudan açığa çıkar.
pf('P112', (R, st) => { const t = st.t, lt = fT(t) - st.at, ot = clamp((fT(t) - E_(st, 'otuz')) / .6), ac = clamp((fT(t) - H_soz(st, 'açılan')) / .5), { cx, dy, rx } = I_AY;
  R.havuz(960, 360, 1500, { kar: .22, isi: .1, renk: '255,238,206' });
  I_ay537(R, t, { pen: ac });
  // yapım örtüsü kâğıdı (düz, çizgisiz): eteği örter; `otuz`da aşağı kayar, kubbenin ardına düşüp çıkar
  if (ot < 1) { const yy = dy - 56 + 300 * E.in2(ot), a = 1 - clamp((ot - .55) / .45); R.kat(2, 1, .7); R.ton(I_P.poly([[cx - rx - 30, yy], [cx + rx + 30, yy + 6], [cx + rx + 26, yy + 60], [cx - rx - 26, yy + 54]]), .84, a, { kw: 3 }); }
  // kuşlar: kubbenin önünden soldan sağa
  R.kat(4, 1, 0); for (let i = 0; i < 5; i++) { const x = 380 + (lt + .3) * 300 + i * 70 - (i % 2) * 30, y = 300 + Math.sin(i * 1.7) * 40 + i * 8; I_kus(R, x, y, 26 - i * 2, lt * 1.8 + i * .3); }
}, { aralik: [180, 60, 620, 200], otuz: [I_AY.cx - 360, I_AY.dy - 70, 720, 140] },
  [[0, { x: 960, y: 540, z: 1.0 }], [1, { x: 960, y: 520, z: 1.06 }, E.lin]],
  { tr: { type: 'zaman', dur: .45 }, ust: (ctx, st) => { const T = E_(st, 'aralik'); I_damga(ctx, '27 Aralık 537', 470, 150, st.t, T, T + 3.0, { koyu: true, px: 104 }); } });

// bugünkü bina (merkez v4): bütün profil uzaktan, aynı açıdan; açık sıva tonu, iri payandalar, kurşun dilimli kubbe. Yan kanatlar kadrajın iki kenarından taşar:
// minarelerin durduğu köşeler kadraj dışında (kırpma okunur). Bulut gölgesi bina üstünde kayar.
function I_bugun(R, t, o = {}) { const { zy } = I_AY;
  R.palet('krem');
  R.kat(0, .3, 0); R.tonGrad(I_P.rect(-1200, -900, 4400, 2200), .74, .9, -200, zy); R.resim('gok', null, I_P.rect(-1200, -900, 4400, 2200), [-1200, -800, 4400, 2000], { mod: 'multiply', a: .16 });
  { const r = rng(2026); for (let i = 0; i < 5; i++) { const x = ((r() * 2600 + t * (16 + r() * 10)) % 2800) - 600, y = 60 + r() * 260; R.ton(I_P.sp(Array.from({ length: 10 }, (_, j) => { const a = j / 10 * TAU; return [x + Math.cos(a) * (140 + r() * 60), y + Math.sin(a) * (24 + r() * 10)]; }), true, .9), .93, .55, { kenar: false }); } }
  R.kat(1, .6, 0); R.ton(I_P.rect(-1200, zy - 30, 4400, 80), .6, 1, { kenar: false }); R.sis(.3, '230,220,200');   // uzak ağaç ve çatı şeridi (alçak)
  const kub = I_ayProfil(R, t, { ...o, bugun: true });
  R.kat(2, 1, 0); { const bx = -600 + ((t * 80) % 2800); E_dol(R, I_P.ell(bx, 640, 380, 200, -.1), 'rgba(40,30,22,.14)', 1, 30); }   // bulut gölgesi
  return kub; }
// P113 (465,73; 3,98 sn) orta: kesmede yeni sayfa sağdan kayar (küçük sıçrama). Bugünkü kubbe yakın kırpılmış; bulut gölgesi kayıyor. `bugün`de damga. `Ayasofya`da kubbeye güneş vurur (üst).
pf('P113', (R, st) => { const t = st.t, g = ey(st, 'ayasofya', .55, E.out2);
  R.havuz(900, 360, 1600, { kar: .2, isi: .06 + .1 * g, renk: '255,236,200' });
  I_bugun(R, t, { gun: g });
}, { bugun: [700, 40, 520, 190], ayasofya: [I_AY.cx - 320, I_AY.dy - 170, 640, 160] },
  [[0, { x: 960, y: 560, z: 1.02 }], [1, { x: 966, y: 552, z: 1.06 }, E.lin]],
  { tr: { type: 'zaman', dur: .4 }, ust: (ctx, st) => { const T = E_(st, 'bugun'); I_damga(ctx, 'Bugün', 960, 130, st.t, T, T + 2.7, { koyu: true }); } });   /* bütün binanın üstünde, ortada (yalnız kubbeye değil) */

// ═══ AYASOFYA 537 İÇİ (P114 = P114 + P115): kubbe altından kümenin içine iniş ═══
// İç: basık kubbe (içten), eteğinde ayrık küçük pencereler; sol duvarın pencerelerinden yatık ışık şeritleri (yukarıdan ışık sütunu yok); döşeme.
// Kalabalık: dağınık öbekler (F_kume dagink), başlar ve gövdeler farklı yönlere; sıra, saf, eğilme yok (Ön sınama 27 yedeği). Haç, mozaik figür yok.
const I_IC = { zy: 780, dx: 960, dyy: 470, drx: 600, dry: 300 };
// yakın küme (iniş): omuz altından kırpılır (baş kadraj dışında), farklı yönlere bakar, aralar eşit değil. [x, ayak y, boy, f, yaş, cins]
// yakın küme (merkez v3: omuz altı gövde başsız beden okunuyordu): diz üstü ölçek, başlar kadrajda, sırttan/yandan yüzsüz figürler; aralar boşluklu. [x, ayak y, boy, yön, cins]
const I_YAK = [[830, 2090, 640, 1, 'e'], [1110, 2110, 620, -1, 'k'], [1570, 2085, 650, 1, 'k'], [1950, 2100, 630, -1, 'e']];
const I_TMP = () => I_TMP.c || (I_TMP.c = makeCanvas(DW, DH));   // dış kontur için geçici tuval
const I_IZV = .3;   /* boşluk izi tonu: zeminden koyu (açık iz hayalet okunur) */
const I_BOS = [[1345, 2098, 630, 1, 'e'], [1772, 2104, 600, -1, 'k']];   /* merkez v4: boş kalan yer = insan biçimli boşluk izi (filmin iz dili: baş-omuz konturu, çöküntü tonu), kum onun içine dolar */
const I_bosYol_eski = ([x, y0, y1, w], tohum) => { const r = rng(tohum), L = [], Rr = []; for (let i = 0; i <= 12; i++) { const y = lerp(y0, y1, i / 12); L.push([x - w / 2 + (r() - .5) * 26, y]); Rr.push([x + w / 2 + (r() - .5) * 26, y]); } return I_P.poly([...L, ...Rr.reverse()]); };
function I_ic537(R, t, o = {}) { const { zy, dx, dyy, drx, dry } = I_IC;
  R.kat(0, .4, 0); R.ton(I_P.rect(-1400, -1200, 4800, 3800), .34, 1, { kenar: false });   /* sepya kâğıt (P112-P113 ile aynı aile; altın palet kalktı) */
  // kubbe (içten): basık yarım elips, açık; eteğinde ayrık küçük pencereler (sürekli halka değil)
  R.kat(1, .6, .4); R.tonGrad(I_P.P(q => { q.ellipse(dx, dyy, drx, dry, 0, Math.PI, 0); q.closePath(); }), .56, .44, dyy - dry, dyy); R.ton(I_P.rect(dx - drx - 20, dyy - 4, 2 * drx + 40, 22), .26, 1, { kenar: false });
  for (let i = 0; i < 18; i++) { const an = Math.PI + (i + .5) / 18 * Math.PI, x = dx + Math.cos(an) * drx * .96, y = dyy + Math.sin(an) * dry * .2 - 14; R.ton(I_P.P(q => { q.moveTo(x - 13, y + 22); q.lineTo(x - 13, y - 4); q.arc(x, y - 4, 13, Math.PI, 0); q.lineTo(x + 13, y + 22); q.closePath(); }), .9, 1, { kenar: false }); }
  // iki yanda büyük kemer duvarı (timpan) + pencereler; ayaklar
  R.kat(2, .75, .5); R.ton(I_P.P(q => { q.rect(-1400, dyy, 4800, zy - dyy + 20); }), .36, 1, { kenar: false });
  for (const [x0, x1] of [[-1200, 260], [1660, 3100]]) { R.ton(I_P.rect(x0, dyy - 40, x1 - x0, zy - dyy + 60), .26, 1, { kw: 3 }); for (let i = 0; i < 4; i++) { const wx = x0 + 120 + i * ((x1 - x0 - 240) / 4); R.ton(I_P.P(q => { q.moveTo(wx, 700); q.lineTo(wx, 600); q.arc(wx + 30, 600, 30, Math.PI, 0); q.lineTo(wx + 60, 700); q.closePath(); }), .86, 1, { kenar: false }); } }
  for (let i = 0; i < 9; i++) { const x = dx - drx + 70 + i * (2 * drx - 140) / 9; R.ton(E_kemer(x, zy + 10, 70, zy - 150), .2, 1, { kenar: false }); R.ton(E_kemer(x + 18, dyy + 150, 34, dyy + 70), .24, 1, { kenar: false }); }   /* iki kat revak (galeri) */
  for (const sg of [-1, 1]) { const px = dx + sg * (drx + 40); R.ton(I_P.poly([[px, dyy + 18], [dx + sg * (drx - 150), dyy + 18], [px, dyy + 200]]), .3, 1, { kenar: false }); R.ton(I_P.rect(px - 50, dyy + 18, 100, zy - dyy), .2, 1, { kw: 3 }); }   /* pandantif + ayak */
  // döşeme (yakına dek uzanır): perspektif derzleri
  R.kat(3, 1, 0); R.tonGrad(I_P.rect(-1400, zy, 4800, 1900), .52, .66, zy, 2300);
  for (let k = 1; k < 16; k++) R.cizgi(I_P.poly([[-1400, zy + k * k * 6 + k * 14], [3400, zy + k * k * 6 + k * 14]], false), 1.4, .44, .5); for (let i = -20; i < 24; i++) R.cizgi(I_P.poly([[dx + i * 70, zy], [dx + i * 300, 2400]], false), 1.3, .44, .4);
}
// dağınık öbekler: [x, y (zemin), en, baş yarıçapı]; derinlikte farklı satırlarda, eşit aralıksız (sıra ve saf kurmaz)
// Merkez düzeltmesi (hassasiyet): alçak baş-omuz öbekleri secde/saf okunuyordu. Yerine ayakta, tam boy, yüzsüz küçük gruplar (7 grup, 2-3 kişi);
// her figür farklı yöne (f ±1, baş eğimi farklı), gruplar arası geniş boşluk, hizalı sıra yok; eğilen, diz çöken yok. [x, zemin y, boy, [dx, f, cins] …]
const I_OBEK = [[180, 836, 150, [[0, 1, 'e'], [46, -1, 'k']]], [640, 820, 138, [[0, -1, 'e'], [40, -1, 'k'], [-44, 1, 'e']]], [1300, 828, 144, [[0, 1, 'k'], [52, 1, 'e']]], [1700, 846, 156, [[0, -1, 'e'], [-48, 1, 'k']]],
  [420, 930, 184, [[0, 1, 'k'], [-60, -1, 'e'], [58, -1, 'e']]], [1060, 960, 196, [[0, -1, 'e'], [66, 1, 'k']]], [1520, 1000, 210, [[0, 1, 'e'], [-70, -1, 'k']]]];
// P114 (469,71; 7,84 sn) geniş → yakın. Kesmede BUGÜN sayfası sola kayıp çekilir (geri kayma). `günü`nde öbekler kubbe altına doğru kayar (alt);
// `duranların`da sol penceredeki ışık şeridi kümenin üstüne uzanır. Kamera kümenin içine iner (omuz altı). `ihtimalle`de iki aralık gölgeye çekilir (noktalı boşluk yok);
// `kadar`da ışık şeridi figürlerin omuzlarına kayar, aralıklara değmez; `Hipodrom'da` aralıkların içi kum dokusuyla dolar (yarım ölçek); `kaybetmişti`de ışık geri çekilir, kum kalır.
pf('P114', (R, st) => { const t = st.t, gu = ey(st, 'gunu', .35, E.out2), du = ey(st, 'duranlarin', .3), ih = ey(st, 'ihtimalle', .45), ka = ey(st, 'kadar', .5), hp = ey(st, 'hipodromda', .55), kb = ey(st, 'kaybetmisti', .45, E.out2), { zy } = I_IC;
  R.havuz(820, 760, 1700, { kar: .38, isi: .1, renk: '255,232,196' });
  I_ic537(R, t);
  // ışık şeritleri (sol duvardaki pencerelerden, yatık): biri `duranların`da kümeye dek uzanır
  R.kat(3, 1, 0); for (const [wy, L0, L1, a] of [[610, 360, 360, .7], [640, 300, 1180, 1]]) { const L = lerp(L0, L1, wy === 640 ? du : 0), x0 = 200, x1 = x0 + L, dyb = L * .36;
    I_huzme(R, [[x0, wy - 30], [x1, wy - 30 + dyb], [x1, wy + 40 + dyb * 1.3], [x0, wy + 40]], a * (wy === 640 ? 1.6 : 1)); }
  // dağınık öbekler: sol yarı sağa, sağ yarı sola kayar (`günü`)
  R.kat(4, 1, .6); I_OBEK.forEach(([x, y, boy, uy], i) => { const yon = x < 960 ? 1 : -1, D = (110 - (y - 820) * .3), d = yon * D * gu, yurur = gu > 0 && gu < 1;
    uy.forEach(([dx, f0, cins], j) => { const f = yurur && j === 0 ? yon : f0; const k = KISI.yap({ cins, yas: .35 + ((i * 3 + j) % 5) * .1, donem: '532', x: x + dx + d, y: y + j * 6, boy: boy * (1 - j * .04), f, poz: yurur ? 'yuru' : 'dur', faz: Math.abs(d) / (boy * .68) + j * .4, go: yurur ? 1 : 0, ruzgar: .06 * Math.sin(t + i + j), basEgim: .06 * Math.sin(t * .7 + i * 2 + j) - .03 }); R.koyu(k.koyu, { pay: 2, payA: .4 }); });   /* iç çizgi yok: küçük boyda çizgili doku okunuyordu */ });   /* ayakta; yürüyen yalnız öndeki, ötekiler kendi yönünde */
  // ışık kümenin üstünde (sıcak, yarı saydam): `duranların`dan sonra
  R.kat(5, 1, 0); if (du > 0) I_huzme(R, [[760, 820], [1480, 820 + 160], [1480, 1010], [760, 960]], du * 1.5);
  // ışık zerreleri (dönen toz)
  R.kat(5, 1, 0); { const r = rng(1145); for (let i = 0; i < 40; i++) { const u = (r() + t * (.03 + r() * .03)) % 1, x = 220 + u * 1100, y = 600 + u * 360 + Math.sin(t * .8 + i) * 24 + r() * 80; R.ton(I_P.ell(x, y, 2.6, 2.6), .95, .7, { kenar: false }); } }
  // yakın küme: aralıklar (önce döşeme; `ihtimalle`de gölgeye çekilir; `Hipodrom'da` kum tonu ve dokusu aşağıdan yukarı dolar)
  R.kat(6, 1, 0); I_BOS.forEach(([x, y, boy, f, cins], i) => { const K = KISI.yap({ cins, yas: .5, donem: '532', x, y, boy, f, poz: 'dur' }), Pz = K.koyu.l;
    if (ih > 0) { const U0 = new Path2D(); for (const q of Pz) U0.addPath(q); const g = R.g(); R.ton(I_P.rect(0, 0, 1, 1), .5, 0); const c = I_TMP(), x2 = c.getContext('2d'); x2.setTransform(1, 0, 0, 1, 0, 0); x2.clearRect(0, 0, c.width, c.height); x2.setTransform(g.getTransform()); x2.setLineDash([14, 10]); x2.lineWidth = 6; x2.lineJoin = 'round'; x2.strokeStyle = 'rgba(46,34,24,.8)'; for (const q of Pz) x2.stroke(q); x2.globalCompositeOperation = 'destination-out'; for (const q of Pz) x2.fill(q); x2.globalCompositeOperation = 'source-over';
      g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = E.out2(ih); g.drawImage(c, 0, 0); g.restore(); }   /* yalnız birleşik dış hat: iç çizgiler (kol, kuşak) silinir */   /* merkez v5: dolgu yok, içi zemin tonunda; yalnız ince kesik kontur (baş-omuz okunur) */   /* iz: zeminden koyu düz dolgu, kontursuz; üst kenarda ince gölge (H_cukur) */
    if (hp > 0) { const ust = lerp(y + 20, y - boy - 20, hp), U = new Path2D(); for (const q of Pz) U.addPath(q); R.klipYol(U); R.klipYol(I_P.rect(x - 400, ust, 800, y - ust + 40)); R.ton(I_P.rect(x - 400, y - boy - 40, 800, boy + 80), .6, .35, { kenar: false });   /* kum: zemine yakın ton, asıl okuma dokudan */
      const r = rng(1160 + i); for (let k = 0; k < 70; k++) { const yy = y - r() * boy, xx = x + (r() - .5) * boy * .34, L = 12 + r() * 28; R.cizgi(I_P.poly([[xx - L / 2, yy], [xx + L / 2, yy + 1]], false), 2, .44, .7); if (k % 2) R.ton(I_P.ell(xx + 6, yy + 6, 2.4, 2), .4, .8, { kenar: false }); } R.klipBitir(); R.klipBitir(); } });
  // yakın figürler (omuz altı kadraj; yüzsüz; baş kadraj dışında kalır)
  R.kat(7, 1, .7); const fig = I_YAK.map(([x, y, boy, f, cins], i) => { const k = KISI.yap({ cins, yas: .4 + i * .1, donem: '532', x, y, boy, f, poz: 'dur', ruzgar: .08 * Math.sin(t * .9 + i * 1.3), basEgim: .05 * Math.sin(t * .6 + i * 1.7) + (i % 2 ? .04 : -.03) }); R.koyu(k.koyu, { pay: 3, payA: .45 }); return k; });   /* iç çizgi yok */
  // `kadar`da ışık şeridi figürlerin omuzlarına kayar (yalnız figürlerin içinde; aralıklara değmez); `kaybetmişti`de geri çekilir
  const ls = ka * (1 - kb); if (ls > 0) { const U = new Path2D(); for (const k of fig) for (const q of k.koyu.l) U.addPath(q); R.klipYol(U); const off = -900 * (1 - E.out3(ka)) - 900 * kb;
    const gr = I_GR.createLinearGradient(0, 1570, 0, 1830); gr.addColorStop(0, 'rgba(232,190,124,0)'); gr.addColorStop(.3, 'rgba(232,190,124,.55)'); gr.addColorStop(1, 'rgba(232,190,124,0)'); D_ust(R, I_P.poly([[200 + off, 1570], [2400 + off, 1570], [2400 + off, 1760], [200 + off, 1840]]), gr, ls);   /* yalnız omuz-sırt; baş ışık almaz (hale okunmasın) */ R.klipBitir(); }   /* yumuşak alt kenar (degrade) */
}, { gunu: [100, 800, 1720, 200], duranlarin: [700, 640, 700, 340], ihtimalle: [1240, 1440, 620, 500], kadar: [740, 1440, 1240, 300], hipodromda: [1240, 1700, 620, 240], kaybetmisti: [740, 1440, 1240, 300] },
  [[0, { x: 960, y: 560, z: 1.0 }], ['@duranlarin+0.2', { x: 962, y: 590, z: 1.04 }, E.lin], ['@ihtimalle-0.8', { x: 1310, y: 1600, z: 1.6 }, E.io2], [1, { x: 1316, y: 1606, z: 1.65 }, E.lin]],
  { tr: { type: 'I_geri', dur: .4 } });

// ═══════════ L. KAPANIŞ ═══════════
// ═══ LİMAN (P147, P150a, P150b): P002 ve P008'in dünyası (kanca kafiyesi); sabahta yangın ve duman yok, gecede yangın yok ═══
// gök + uzak şehir (alçak çatılar; kubbe ve kule yok) + deniz; o.gece: gece paleti, pencereler (o.pen: yanan pencere oranı 0..1, tek tek)
function L_liman(R, t, o = {}) { const zy = o.zy ?? 580, gece = !!o.gece;
  if (gece) R.palet('gece');
  R.kat(0, .2, 0); R.tonGrad(I_P.rect(-1600, -900, 5200, 1700), gece ? .14 : .7, gece ? .4 : .86, -200, zy); if (!gece) R.resim('gok', null, I_P.rect(-1600, -900, 5200, 1600), [-1600, -700, 5200, 1500], { mod: 'multiply', a: .25 });
  if (gece) { R.kat(0, .2, 0); const r = rng(1500); for (let i = 0; i < 5; i++) { const x = ((r() * 2800 + t * (22 + r() * 14)) % 3200) - 800, y = 60 + r() * 300; if (o.bulutX1 != null && x + 230 > o.bulutX1) continue; R.ton(I_P.sp(Array.from({ length: 10 }, (_, j) => { const a = j / 10 * TAU; return [x + Math.cos(a) * (170 + r() * 60), y + Math.sin(a) * (26 + r() * 10)]; }), true, .9), .36, .5, { kenar: false }); } }   /* gece bulutları: ağır kayar */
  R.kat(1, .35, 0); { const r = rng(147), dam = []; R.ton(I_P.P(q => { q.moveTo(-1600, zy + 60); let x = -1600; while (x < 3600) { const bw = 60 + r() * 120, bh = (20 + r() * 60) * (o.yuk || 1); q.lineTo(x, zy - bh); if (r() < .5) q.lineTo(x + bw * .5, zy - bh - bw * .14); q.lineTo(x + bw, zy - bh); dam.push([x, bw, zy - bh]); x += bw; } q.lineTo(3600, zy + 60); q.closePath(); }), gece ? .1 : .42, 1, { kw: 2 });
    if (gece) { const rr = rng(1470); let k = 0; for (const [x, bw, top] of dam) { if (x < -700 || x > 2700) continue; const n = Math.floor(bw / 40); for (let i = 0; i < n; i++) { if (rr() > .8) continue; const wx = x + 14 + i * 40, wy = top + 8 + rr() * Math.max(1, zy - top - 40), sira = (k++ * 7) % 23 / 23; const a = clamp(((o.pen || 0) - sira) * 8) * (o.kirp ? (.35 + .65 * (Math.sin(t * (.4 + (k % 5) * .13) + k * 1.7) > -.6)) : 1); if (a > 0) { okre(R, I_P.rect(wx, wy, 18, 24), a); R.isik(wx + 9, wy + 12, 40, .5 * a); } } } }
    if (!gece) R.sis(.3, '226,214,190'); }
  R.kat(2, .6, 0); R.tonGrad(I_P.rect(-1600, zy, 5200, 1100), gece ? .34 : .56, gece ? .22 : .4, zy, zy + 600);
  for (let i = 0; i < 16; i++) { const yy = zy + 20 + i * i * 2.6 + i * 8, ph = t * (gece ? 1.3 + i * .08 : .7 + i * .05) + i; R.cizgi(I_P.sp(Array.from({ length: 34 }, (_, j) => [-1600 + j * 160, yy + Math.sin(j * 1.3 + ph) * (2 + i * .4)]), false, .8), 1.2 + i * .14, gece ? .55 : .7, gece ? .6 : .45); }   // dalga kıpırtısı
}
// pruva feneri (filmde tek yer; direğe sabit, gövdeye oturur, sarkmaz): kısa dikme güverteye oturur, üstünde kutu fener. x, y güverte noktası; s ölçek; yan 0..1 (alev)
function L_fener(R, x, y, s, yan, t) { const h = 62 * s, bw = 30 * s, bh = 40 * s;
  R.koyu(I_P.poly([[x - 5 * s, y + 4], [x + 5 * s, y + 4], [x + 4 * s, y - h], [x - 4 * s, y - h]]), { pay: 2, payA: .4 });   // dikme (gövdeye oturur)
  R.koyu(I_P.poly([[x - bw / 2 - 3 * s, y - h], [x + bw / 2 + 3 * s, y - h], [x + bw / 2, y - h - bh], [x + bw * .3, y - h - bh - 9 * s], [x - bw * .3, y - h - bh - 9 * s], [x - bw / 2, y - h - bh]]), { pay: 2, payA: .45 });   // kutu (dikmeye oturur; ip yok)
  const cam = I_P.rect(x - bw * .36, y - h - bh * .88, bw * .72, bh * .76); R.ton(cam, lerp(.12, .9, yan), 1, { kenar: false });
  if (yan > 0) { const fl = 1 + .12 * Math.sin(t * 11) + .07 * Math.sin(t * 17.3); R.ates(I_P.sp([[x - bw * .2, y - h - bh * .18], [x - bw * .1, y - h - bh * .5 * fl], [x, y - h - bh * .76 * fl], [x + bw * .12, y - h - bh * .48 * fl], [x + bw * .2, y - h - bh * .18]], true, .9), .8, { a: yan }); R.isik(x, y - h - bh / 2, 170 * s, .42 * yan); } }
// bağlama halatı: (ax, ay) güverte → (bx, by) baba; ger 0 (gevşek) .. 1 (gergin)
function L_halat(R, ax, ay, bx, by, ger, v = .18) { const sag = lerp(46, 3, ger); R.cizgi(I_P.sp([[ax, ay], [(ax + bx) / 2, (ay + by) / 2 + sag], [bx, by]], false, .8), 4, v, 1); }
// P147 (613,01; 4,50 sn) geniş: P002'nin limanı genişte, sabah; üç gemi bağlı, iskele inik, dalgalar kıpırdıyor. `gemileri`nde üç geminin sarılı yelkenleri rüzgârla bir kez kabarır (üst).
// `kaldı`da halatlar gerilir, gemiler yerinde kalır (alt). Yangın ve duman yok.
pf('P147', (R, st) => { const t = st.t, G = fT(t) - E_(st, 'gemileri'), gk = G > 0 ? (G < .25 ? E.out2(G / .25) : 1 - E.in2(clamp((G - .25) / .6))) : 0, ka = ey(st, 'kaldi', .35, E.out2), itme = G > .1 ? Math.sin(Math.PI * clamp((G - .1) / 1.1)) * (1 - ka) : 0;
  R.havuz(1300, 460, 1500, { kar: .28, isi: .14, renk: '255,226,180' });
  L_liman(R, t, { zy: 580 });
  R.kat(2, .6, 0); for (const [x, s2] of [[300, .8], [1200, .9]]) for (let i = 0; i < 10; i++) okre(R, I_P.ell(x + Math.sin(t * 2 + i) * 14, 620 + i * 22 + i * i, Math.max(6, (70 - i * 4) * s2), 2.6), Math.max(0, .55 - i * .05));
  R.kat(3, .75, .5); L_gemi(R, 380 + 4 * itme, 640, 80, t, { g: gk, v: .36 }); L_gemi(R, 820 + 5 * itme, 650, 95, t, { g: gk, v: .36, serenDy: -120 });
  R.kat(4, 1, .6); R.ton(I_P.poly([[1180, 900], [2600, 900], [2600, 1400], [1100, 1400]]), .4, 1, { kw: 5 }); R.ton(I_P.rect(1180, 900, 1420, 16), .52, 1, { kenar: false });   // taş rıhtım
  for (const bx of [1760, 1990]) R.ton(I_P.poly([[bx - 16, 912], [bx + 16, 912], [bx + 12, 884], [bx - 12, 884]]), .2, 1, { kw: 2 });   // alçak babalar
  R.kat(5, 1, .7); const G1 = L_gemi(R, 1040 + 9 * itme, 860, 150, t, { g: gk, v: .36, iskele: { x: 130, L: 300 } });
  // halatlar (pruvadan ve kıçtan rıhtım babalarına): `kaldı`da gerilir
  R.kat(5, 1, 0); { const [ax, ay] = G1.dek(250), [bx, by] = G1.dek(170); L_halat(R, ax, ay, 1760, 888, ka); L_halat(R, bx, by, 1990, 890, ka); }
}, { gemileri: [200, 150, 860, 330], kaldi: [1460, 690, 560, 230] },
  [[0, { x: 940, y: 560, z: 1.0 }], [1, { x: 1020, y: 556, z: 1.03 }, E.lin]]);

// gemi (Sabit 10; merkez v3): alçak bordalı gövde, direk serenin altında biter (kesişme yok), eğik seren; sarılı yelken serenin altında ince rulo (kadraj içinde, yaprak parçası yok).
// o.g: kabarma 0..1 (rulo ortadan bir kez şişer, bağlar gevşer); o.v rulo tonu; o.iskele: { x (gövde payı), L, a, kalk } kıyıya inen tek tahta; döner: güverte yardımcıları
function L_gemi(R, x, y, s, t, o = {}) {   /* gemi birleştirmesi (13 Aralık): tek çizim G_gemi (sahne_g.js); sarılı kip, kabarmada yelken bir kez iner. Eski L_gemi: yapim_turlari/eski_gemi/ */
  const f = o.f ?? 1, k = s * .82 / 100, X = v => x + v * k * f, sal = Math.sin(t * 1.1 + x * .01) * 2.5 * k, gece = (o.v ?? .62) < .34;
  const is = o.iskele ? { iskele: clamp(1 - (o.iskele.kalk || 0) * .23), iskeleX: o.iskele.x ?? 130, iskeleL: o.iskele.L ?? 260 } : {};
  G_gemi(R, x, y, s * .82, t, { f, pay: o.pay ?? 3, su: false, yelken: .3 * (o.g || 0), serenDy: o.serenDy || 0, ...(gece ? { rulo: 'rgb(84,80,86)', yelkenRenk: 'rgb(96,92,98)' } : {}), ...is });
  return { X, dek: v => [X(v), y + (-58 + sal / k) * k] }; }

// ═══ HİPODROM, TEPEDEN (P148): kanca P009'un aynası ═══
// P009 kızlara iterek bitmişti ({1105, 735, z 2,0}); burada aynı yerden başlar ve P007a'nın tepe kadrajına geri çekilir.
// P148 (617,51; 4,68 sn) orta → geniş: Hipodrom kumu, kum tozu akıyor. `kız`da ortanca kızın kâğıdı uzakta, ışığın dışında, bir kademe soluk belirir (atkı; altında yırtık kodeks sayfası parçası);
// sağ üstte "OTUZ YIL ÖNCE" damgası (P009'daki sol üst damganın aynası). (kaldı: çapa atıldı) atkının ucu rüzgârla kalkar. Kamera yukarı vinçle tepeye çıkar.
// `ölenler`de kumun her yanında izler belirir (P104'ün izleri, aynı yerde: çöküntü tonu). `aynı`da kızın kâğıdı ve izler aynı ışığa girer.
const L_KIZ = [1150, 752];
pf('P148', (R, st) => { const t = st.t, kz = ey(st, 'kiz', .4, E.out2), kl = ey(st, 'kald', .5, E.out2), K = clamp((fT(t) - H_soz(st, 'kaldı')) / .5), Ol = fT(t) - E_(st, 'olenler'), ay = ey(st, 'ayni', .6, E.out2), [kx, ky] = L_KIZ;
  R.havuz(lerp(760, 900, ay), lerp(520, 600, ay), lerp(520, 1250, ay), { kar: lerp(.5, .24, ay), isi: .1, renk: '255,228,186' });
  HIPO.tepe(R, t, { tribun: 'dolu', tribunV: .3, ekSira: 0, p1: true });
  // izler: P104'ün kümeleriyle aynı yerde (çöküntü; beyaz yok); `ölenler`de dağınık sırayla belirir
  R.kat(1, 1, 0); if (Ol > 0) H_KUM.forEach((Kk, i) => { const A = E.out2(clamp((Ol - ((i * 37) % 11) * .02) / .25)); if (A > 0) H_cukur(R, Kk.paths, A, H_IZV, 2.5); });
  // ortanca kız (Theodora, çocuk): yana bacaklı değil dizi kalkık (P009 ile aynı oturuş), kurdele; bir kademe soluk (ayrı katman + sis); altında yırtık kodeks parçası
  if (kz > 0) { R.kat(6, 1, .3); const sc = lerp(1.2, 1, kz), m = new DOMMatrix([sc, 0, 0, sc, kx - kx * sc, ky - ky * sc]);
    R.ton(yolMat(C_yirtik(kx + 14, ky + 14, 74, 40, 148), m), .88, 1, { kw: 2 }); for (let i = 0; i < 3; i++) R.cizgi(yolMat(I_P.poly([[kx - 18, ky + 4 + i * 9], [kx + 44, ky + 6 + i * 9]], false), m), 1.6, .45, .6);
    const g = R.g(); const k = (() => { R.ton(I_P.rect(0, 0, 1, 1), .5, 0); return dizKalkik(R, kx - 32 + (1 - sc) * 0, ky, 72 * sc, 1, t, { pay: 2 }); })(); kurdele(R, k, 1);
    // atkı: boyundan yana düşen kısa kâğıt şerit; (kaldı) ucu rüzgârla kalkar
    const [bx, by] = k.bas, u = K, a = lerp(.35, -.9, E.out2(u)) + .08 * Math.sin(t * 3), L = 22; R.ton(I_P.poly([[bx - 4, by + 8], [bx + 4, by + 9], [bx + 4 + Math.cos(a) * L, by + 9 + Math.sin(a) * L], [bx - 2 + Math.cos(a) * L, by + 7 + Math.sin(a) * L]]), .62, 1, { kw: 1 });
    R.sis(.3, '214,198,170'); }
  R.kat(7, 1, 0); HIPO.kumTozu(R, t * .6, 520, 860, .35);
}, { kiz: [1090, 700, 140, 110], olenler: [200, 400, 1400, 480], ayni: [400, 380, 1100, 520] },
  [[0, { x: 1130, y: 736, z: 2.0 }], ['@kiz+0.05', { x: 1128, y: 735, z: 1.98 }], ['@olenler-0.8', { x: 900, y: 560, z: .97 }, E.io2], [1, { x: 900, y: 566, z: 1.0 }, E.lin]],
  { ust: (ctx, st) => { const T = Math.min(E_(st, 'kiz'), st.at + .2); I_damga(ctx, 'Otuz yıl önce', 1670, 120, st.t, T, H_soz(st, 'gün') + .1, { px: 64, rot: .04, sc0: 1.25 }); } });   /* merkez v4: `O gün` sözünde söner */

// ═══ SULTANAHMET KESİTİ (P149) ═══
// Kesit: üstte gök; yüzey çizgisinde yürüyen küçük figürler; altında 532 kum katmanı (dikilitaş kaidesiyle), daha altta toprak. Kâğıt yırtığı kesit kenarı.
// `bugün`de kum katmanı dikilitaşla birlikte aşağı çekilir, üstüne bugünkü zemin katmanı yapışır (dolgu + döşeme; ağaçlar; cami ve alem yok). Yürüyenler yüzeyde kalır.
// `iki`de iki katmanın arasına ışık şeridi düşer (ölçü). (altında: çapa atıldı) kum katmanında dikilitaşın eski kaidesi ışık alır. Figür ya da gömülü beden yok.
const L_KS = { yz: 560, D: 190, ox: 1060 };
function L_dikilitas(R, x, yb, v = .34) { const P = I_P; R.ton(P.rect(x - 110, yb - 74, 220, 74), v - .06, 1, { kw: 3 }); R.ton(P.rect(x - 84, yb - 128, 168, 54), v - .02, 1, { kw: 3 });   // iki kademeli geniş kaide
  R.ton(P.poly([[x - 48, yb - 128], [x - 36, yb - 420], [x + 36, yb - 420], [x + 48, yb - 128]]), v, 1, { kw: 3 }); R.ton(P.poly([[x + 14, yb - 128], [x + 12, yb - 420], [x + 36, yb - 420], [x + 48, yb - 128]]), v - .08, 1, { kenar: false });   // kalın gövde, gölgeli yüz
  R.ton(P.poly([[x - 37, yb - 420], [x, yb - 452], [x + 37, yb - 420]]), v + .06, 1, { kw: 3 }); }   // küçük, küt piramidyon
pf('P149', (R, st) => { const t = st.t, lt = fT(t) - st.at, bg = ey(st, 'bugun', .55, E.out3), ik = ey(st, 'iki', .4, E.out2), al = clamp((fT(t) - H_soz(st, 'altında')) / .5), { yz, D, ox } = L_KS, dy = D * bg;
  R.palet('krem'); R.havuz(960, 420, 1500, { kar: .26, isi: .1, renk: '255,232,196' });
  R.kat(0, .4, 0); R.tonGrad(I_P.rect(-1200, -900, 4400, 1500), .8, .92, -100, yz);
  R.kat(1, .8, 0); { const r = rng(149); for (let i = 0; i < 4; i++) { const x = ((r() * 2400 + t * 14) % 2600) - 400, y = 120 + r() * 160; R.ton(I_P.sp(Array.from({ length: 10 }, (_, j) => { const a = j / 10 * TAU; return [x + Math.cos(a) * (130 + r() * 50), y + Math.sin(a) * (22 + r() * 8)]; }), true, .9), .93, .6, { kenar: false }); } }
  // derin toprak (sabit)
  R.kat(2, 1, .5); R.ton(I_P.rect(-1200, yz + 260 + dy, 4400, 1200), .24, 1, { kw: 3 }); { const r = rng(1490); for (let i = 0; i < 40; i++) R.ton(I_P.ell(-600 + r() * 3200, yz + 300 + dy + r() * 500, 8 + r() * 18, 6 + r() * 10), .24, 1, { kenar: false }); }
  // 532 kum katmanı (yırtık üst kenar), dikilitaş kaidesiyle birlikte `bugün`de aşağı çekilir
  R.kat(3, 1, .5); { const r = rng(1491), pts = [[-1200, yz + dy]]; for (let x = -1200; x <= 3200; x += 80) pts.push([x, yz + dy + (r() - .5) * 8]); pts.push([3200, yz + 270 + dy], [-1200, yz + 270 + dy]); R.ton(I_P.poly(pts), .6, 1, { kw: 4 });
    for (let i = 0; i < 40; i++) { const x = -800 + r() * 3200, y = yz + dy + 20 + r() * 220, L = 30 + r() * 70; R.cizgi(I_P.poly([[x, y], [x + L, y + 1]], false), 1.4, .5, .5); } }
  L_dikilitas(R, ox, yz + dy);
  // kaide `altında` ışık alır (kum katmanının içinde)
  if (al > 0) E_dol(R, I_P.ell(ox, yz + dy - 60, 170, 80), 'rgba(255,234,190,.55)', al, 14);
  // bugünkü zemin katmanı: dolgu (koyu, çakıllı) + döşeme şeridi; yukarıdan iner, yapışır (dikilitaşın gövdesi içinden geçer)
  if (bg > 0) { R.kat(4, 1, .6); const yy = yz - 30 * (1 - bg), a = clamp(bg * 3);
    const dol = I_P.P(q => { q.rect(-1200, yy, 4400, dy); }); R.ton(dol, .4, a, { kw: 4 }); { const r = rng(1492); for (let i = 0; i < 60; i++) R.ton(I_P.ell(-800 + r() * 3200, yy + 20 + r() * Math.max(1, dy - 40), 6 + r() * 12, 4 + r() * 7), .32, a, { kenar: false }); }
    R.ton(I_P.rect(-1200, yy - 4, 4400, 22), .64, a, { kw: 3 }); for (let x = -1180; x < 3200; x += 70) R.cizgi(I_P.poly([[x, yy - 2], [x, yy + 16]], false), 1.5, .5, .6 * a);
    R.kat(4, 1, .6); L_dikilitas(R, ox, yz + dy);
    // kaide bugünkü zeminin altında: dolgunun içinde görünür kalır (kesit); `altında` ışığı yukarıda
    if (al > 0) E_dol(R, I_P.ell(ox, yz + dy - 60, 170, 80), 'rgba(255,234,190,.55)', al, 14);
    // ağaçlar (yuvarlak taçlı, kısa gövde; ince uzun kule yok)
    R.kat(5, 1, .6); for (const [x, s] of [[360, 1], [620, .82], [1520, .95], [1800, .85]]) { const sc = lerp(1.25, 1, bg), h = 120 * s * sc; R.ton(I_P.rect(x - 9 * s, yy - h, 18 * s, h), .28, a, { kw: 2 });
      R.ton(I_P.sp(Array.from({ length: 12 }, (_, j) => { const an = j / 12 * TAU, k = .85 + .15 * Math.sin(j * 2.3 + x); return [x + Math.cos(an) * 95 * s * sc * k, yy - h - 60 * s * sc + Math.sin(an) * 70 * s * sc * k]; }), true, .9), .32 + .03 * Math.sin(t + x), a, { kw: 3 }); } }
  // `iki`de iki katmanın arasına ışık şeridi (ölçü): soldan sağa açılır
  if (ik > 0) { R.kat(6, 1, 0); const xe = lerp(-200, 2200, ik); E_dol(R, I_P.rect(-200, yz + dy - 6, xe + 200, 12), 'rgba(255,240,200,.9)', 1, 3); E_dol(R, I_P.rect(-200, yz + dy - 22, xe + 200, 44), 'rgba(255,232,186,.3)', 1, 10); }
  // yüzeyde yürüyen küçük figürler (yüzey hep yz; yürüyüş araclar/hareket ile, ayak kaymaz)
  R.kat(7, 1, .6); for (const [x0, v, f, boy, i] of [[180, 62, 1, 118, 0], [880, -54, -1, 112, 1], [1500, 48, 1, 122, 2], [1720, -60, -1, 108, 3]]) { const x = x0 + v * lt;
    D_kisi(R, { cins: i % 2 ? 'k' : 'e', yas: .45 + i * .08, donem: bg > .5 ? '1920' : '532', x, y: yz, boy, f, poz: 'yuru', faz: Math.abs(v * lt) / (boy * .68) + i * .3, go: 1 }, { pay: 2 }); }
}, { bugun: [0, 380, 1920, 460], iki: [0, L_KS.yz + L_KS.D - 40, 1920, 80] },
  [[0, { x: 960, y: 560, z: 1.0 }], [1, { x: 980, y: 580, z: 1.06 }, E.lin]]);

// ═══ GECE LİMANI: KAPANIŞ SORUSU (P150a) ve BİTİŞ EKRANI (P150b) ═══
// P150a (627,35; 4,52 sn) yakın: P008'in kadrajı, gece: iskele tahtasının ucu, öndeki geminin pruvası ve feneri (direğe sabit, gövdeye oturur). Kamera çok yavaş geri çekilir; su baştan kıpırdar.
// `başkaları`nda arkadaki şehrin pencereleri tek tek yanar; (gemiye: çapa atıldı) fener yanar; gemi kalkmaz. `biner`de iskele tahtası dalgayla bir kez kalkıp iner (alt).
const L_P150 = { gx: 1480, gy: 1030, gs: 290 };
pf('P150a', (R, st) => { const t = st.t, B = ey(st, 'baskalari', .45, E.lin), gm = clamp((fT(t) - H_soz(st, 'gemiye')) / .35), bn = ey(st, 'biner', .7, E.lin), { gx, gy, gs } = L_P150, fx = gx + 150 * gs / 100, fy = gy - 56 * gs / 100;
  R.havuz(1100, 700, 1300, { kar: .45, isi: .06, renk: '255,206,140' });   /* sabit havuz: fenerin ışığı yalnız yerel (biner ölçümünü bozmasın) */
  L_liman(R, t, { zy: 720, gece: true, pen: B, yuk: 2.2 });
  R.kat(3, .62, .3); for (const [x, s] of [[300, 60], [560, 70], [760, 55]]) L_gemi(R, x, 790, s, t, { pay: 2, v: .26 }); R.sis(.2, '40,44,56');
  // fenerin suya ışığı (yalnız yanınca)
  R.kat(2, .6, 0); if (gm > 0) for (let i = 0; i < 10; i++) okre(R, I_P.ell(fx * .6 + 300 + Math.sin(t * 2 + i) * 12, 800 + i * 18 + i * i, Math.max(5, 40 - i * 3), 2.4), gm * Math.max(0, .6 - i * .05));
  R.kat(4, 1, .8); L_gemi(R, gx, gy, gs, t, { v: .3 });
  // taş rıhtım (sol önde) ve iskele tahtası: geminin kıç bordasından rıhtıma iner; `biner`de dalgayla bir kez kalkıp iner (tek kalın tahta, çubuk yok)
  R.kat(5, 1, .6); R.ton(I_P.poly([[-800, 1040], [760, 1034], [700, 1500], [-800, 1500]]), .34, 1, { kw: 4 }); R.ton(I_P.rect(-800, 1028, 1560, 16), .5, 1, { kenar: false });
  { const ix = 1010, iy = 884 + 3 * Math.sin(t * 1.1), L = 420, a = Math.PI - .36 + .22 * Math.sin(bn * Math.PI), ex = ix + Math.cos(a) * L, ey = iy + Math.sin(a) * L * -1 * -1;
    R.ton(I_P.poly([[ix, iy - 9], [ex, ey - 9], [ex - 4, ey + 9], [ix, iy + 9]]), .46, 1, { kw: 3 }); for (let k = 1; k < 6; k++) { const u = k / 6, x = lerp(ix, ex, u), y = lerp(iy, ey, u); R.cizgi(I_P.poly([[x, y - 8], [x + 3, y + 8]], false), 1.5, .3, .7); } }

  R.kat(5, 1, .4); L_fener(R, fx, fy, 1.4, gm, t);
}, { baskalari: [500, 560, 1000, 160], biner: [600, 860, 460, 200] },
  [[0, { x: 1280, y: 820, z: 1.25 }], [1, { x: 1160, y: 720, z: 1.06 }, E.lin]]);

// P150b (631,87; 5,28 sn) geniş, bitiş ekranı: gece limanı genişte (P002'nin kadrajı); üç gemi, öndekinin feneri yanık; şehirde pencereler; su kıpırdar.
// Bitiş kartları için gökte iki yan alan boş (sol ve sağ üst yarı); y > 880 bandına yazı yok. Sözcüksüz eylem 2,6 sn'de: son geminin fenerinin ışığı suya düşer.
pf('P150b', (R, st) => { const t = st.t, lt = fT(t) - st.at, su = clamp((lt - 2.6) / .3), fx = 880 + 150 * 1.5, fy = 840 - 56 * 1.5;
  R.havuz(fx, fy - 40, 1000, { kar: .45, isi: .12, renk: '255,206,140', parla: { x: fx, y: fy - 58, r: 70, a: .45 } });
  L_liman(R, t, { zy: 580, gece: true, pen: 1, bulutX1: 1150, kirp: true });   /* sağ üst çeyrek bitiş kartlarına boş ve sakin */
  R.kat(3, .75, .5); L_gemi(R, 230, 640, 80, t, { v: .55 }); L_gemi(R, 480, 655, 95, t, { v: .55, serenDy: 120 });
  R.kat(4, 1, .6); R.ton(I_P.poly([[1180, 900], [2600, 900], [2600, 1400], [1100, 1400]]), .26, 1, { kw: 3 }); R.ton(I_P.rect(1180, 900, 1420, 16), .36, 1, { kenar: false });
  // su: ay ışığı değil, şehir ışığının kırıntıları; kısa açık çizgiler dalgayla kayar (her uzunlukta canlı, donma yok)
  R.kat(2, .6, 0); { const r = rng(1502); for (let i = 0; i < 70; i++) { const y = 600 + r() * 440, sp = 18 + r() * 30, x = ((r() * 2600 + t * sp) % 2600) - 400, L = 20 + r() * 50, a = .25 + .25 * Math.sin(t * (1.5 + r() * 2) + i); if (x > 1250 && y < 640) continue; R.cizgi(I_P.poly([[x, y], [x + L, y]], false), 3, .78, a * 1.5); } }
  // sessiz olaylar (bitiş beklemesi uzadıkça eylemsiz kalmasın): 6,0 sn halat bir kez gerilir ve gevşer; 9,4 sn iskele dalgayla bir kez kalkıp iner
  const hl = Math.sin(Math.PI * clamp((lt - 6) / .9)), is = Math.sin(Math.PI * clamp((lt - 9.4) / .8));
  R.kat(4, 1, .6); R.ton(I_P.poly([[1400, 904], [1432, 904], [1428, 878], [1404, 878]]), .16, 1, { kw: 2 });   /* alçak baba */
  R.kat(5, 1, .7); const G2 = L_gemi(R, 880, 840, 150, t, { v: .5, iskele: { x: 130, L: 300, kalk: is * 1.4 }, iskeleV: .42 });   /* sağ üst çeyrek kartlara boş: seren ucu x ≈ 1225 */
  { const [ax, ay] = G2.dek(240); L_halat(R, ax, ay, 1416, 882, hl, .5); }
  R.kat(5, 1, .4); L_fener(R, fx, fy, 1.0, 1, t);
  // 2,6 sn: fenerin ışığı suya düşer (gövdenin önünde, dalgayla kırılan dikey yansıma)
  R.kat(6, 1, 0); if (su > 0) for (let i = 0; i < 9; i++) okre(R, I_P.ell(fx - 30 + Math.sin(t * 2.2 + i) * 10, 905 + i * 16, Math.max(6, (52 - i * 3) * E.out2(su)), 3.4), Math.max(0, .95 - i * .07));
}, { fener: [[990, 860, 220, 200], 2.6], halat: [[1100, 700, 360, 220], 6.0], iskele: [[1040, 700, 520, 240], 9.4] },
  [[0, { x: 1000, y: 560, z: 1.0 }], [2.4, { x: 980, y: 560, z: 1.1 }, E.lin]],   /* anahtar plan süresinin 2,4 katında: DUR uzayınca kamera çok yavaş sürer */
  { ust: (ctx, st) => { const B0 = +(new URLSearchParams(location.search).get('bas') || 0), son = st.end > st.at ? st.end : B0 + window.DUR, k = clamp((st.t - (son - 1)) / 1);   /* kısmi render'da DUR göreli: mutlak sona çevrilir */ if (k <= 0) return; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = `rgba(0,0,0,${E.io2(k)})`; ctx.fillRect(0, 0, DW, DH); ctx.restore(); } });   /* son 1 sn yavaş kararma (st.d: planın gerçek süresi) */
