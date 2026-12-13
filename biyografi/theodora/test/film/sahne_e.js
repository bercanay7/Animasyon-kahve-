// sahne_e.js: E. İsyan (P045-P065, film 184,70-264,55 sn). pf() API (ortak.js); süre, ölçek ve çapalar zaman/film.js'ten.
// Bütün üst düzey adlar E_ önekli (E ve E_ çekim kitaplığında dolu: E kolaylık eğrileri, E_ eylem anı). D_ yardımcıları (sahne_d.js) doğrudan kullanılır.
// Sabitler (cekim.md): 1 tempo, 2 VURGU (bu bölümde Theodora yok: mor hiç yok), 3 kit (yüz yok, el yok), 4 ölüm dili (yatma, KAGIT.yat), 7 hassasiyet, 8 Yeşil açık / Mavi koyu (çizgisiz), 9 Hipodrom.
// Merkez notları: darağacı yalnız P045 ve P047 (Π, ilmiksiz düz ip ucu); başka hiçbir planda direk + yatay kol + sarkan yok (flama bezi direğe boydan bağlı ve yukarı açılır;
// kemer üstündeki bayrak yerine direksiz yatay saçak; kapılar kemerli, düz lentolu kasa yok). Eski Ayasofya ahşap çatılı bazilika, kubbesiz, haçsız; kirişler yatık ve paralel.
'use strict';
const E_P = YOL;
// ── E_ yardımcıları (ortak dosyaya öneri: raporda) ──
// kalabalık şeridi: KALABALIK.serit kopyası + üç olay: o.dx yatay kayma (yürüyüp durma, ileri fırlama), o.don 0..1 baş dönüşü (başların bir kısmı öbür yöne döner),
// o.dalgaF(x) baş dalgasının x'e göre genliği (dalga yerinden yerine geçer). Hassasiyet aynı: kalkık kol yok, eğilen sıra yok, eş aralıklı özdeş dizi yok, sopa ve meşale kısa ve eğik.
function E_serit(R, o) {
  const r = rng(o.tohum || 1), rd = rng((o.tohum || 1) + 4441), rk = rng((o.tohum || 1) + 7771), s = o.s || 18, x1 = o.x1 ?? 2120, t = o.t || 0, dx = o.dx || 0, parcalar = [], mesaleler = [];
  let x = o.x0 ?? -200, egm = 0, yaB = 0; const yol = { addPath: p => { if (!egm) { parcalar.push(p); return; } const q = new Path2D(); q.addPath(p, new DOMMatrix([1, 0, -egm, 1, egm * yaB, 0])); parcalar.push(q); } };
  const r2 = rng((o.tohum || 1) + 977); let gk = 2 + Math.floor(r2() * 4); const yjK = o.yj ?? (o.dagink ? 1.6 : 0);
  while (x < x1) {
    const h = s * (5.2 + r() * 1.6), w = s * (1.6 + r() * .5), ph = r() * 9, hz = 5 + r() * 3, gF = o.dalgaF ? o.dalgaF(x + dx) : 1, dal = (o.dalga || 0) * gF * s * .9 * Math.max(0, Math.sin(t * hz + ph)), yb = o.y - dal;
    const yj = yjK * s * (r() - .5), bx = x + dx + (r() - .5) * s * .4, by = yb - h + yj; let f = r() < .5 ? -1 : 1; if (o.don && rd() < o.don * .85) f = -f;
    const ya = o.y + s * (o.alt || 1); egm = o.egim ? o.egim * (.6 + r() * .7) : 0; yaB = o.y + s;
    yol.addPath(E_P.sp([[bx - w, ya], [bx - w * .95, by + s * 2.6], [bx - w * .55, by + s * 1.7], [bx - s * .35, by + s * 1.45], [bx + s * .35, by + s * 1.45], [bx + w * .55, by + s * 1.7], [bx + w * .95, by + s * 2.6], [bx + w, ya]], true, .8));
    yol.addPath(E_P.ell(bx + f * s * .12, by + s * .6, s * .78, s * .92));
    if (r() < .45 || o.don) { const nx = bx + f * s * .82, ny = by + s * .62; yol.addPath(E_P.poly([[nx - f * s * .1, ny - s * .2], [nx + f * s * .18, ny + s * .05], [nx - f * s * .1, ny + s * .18]])); }
    { const kr = rk(), ks = rk(); if (kr < (o.kol || 0)) { const ka = f * (.5 + ks * .45), sx = bx + f * w * .62, sy = by + s * 2.2, L = s * (2.4 + ks * 1.2); yol.addPath(E_P.poly([[sx - s * .2, sy], [sx + s * .2, sy], [sx + Math.sin(ka) * L + s * .15, sy - Math.cos(ka) * L], [sx + Math.sin(ka) * L - s * .15, sy - Math.cos(ka) * L]])); } }   /* bağırış: seyrek EĞİK kalkan kol (düz kalkık kol yok: selam okunmasın) */
    if (r() < (o.sopa || 0)) { const ex = bx - f * w * .7, ey2 = by + s * 2.2, a = f * (.5 + r() * .5), L2 = s * (3 + r() * 1.5); yol.addPath(E_P.poly([[ex - s * .12, ey2], [ex + s * .12, ey2], [ex + Math.sin(a) * L2 + s * .1, ey2 - Math.cos(a) * L2], [ex + Math.sin(a) * L2 - s * .1, ey2 - Math.cos(a) * L2]])); }
    r();
    if (r() < (o.mesale || 0)) { const ex = bx + f * w * .8, ey2 = by + s * 1.8, tx = ex + f * s * .9, ty = ey2 - s * 3.4; yol.addPath(E_P.poly([[ex - s * .14, ey2], [ex + s * .14, ey2], [tx + s * .12, ty], [tx - s * .12, ty]])); mesaleler.push([tx + egm * (yaB - ty), ty]); }
    x += w * (1.1 + r() * .9);
    if (o.dagink) { if (--gk <= 0) { x += s * (3 + r2() * 7); gk = 2 + Math.floor(r2() * 4); } }
  }
  if (o.ton != null) for (const p of parcalar) R.ton(p, o.ton, 1, { kenar: false }); else R.koyu({ l: parcalar }, { pay: Math.max(2, s * .18), payA: o.payA ?? .5, renk: o.renk });
  for (const [mx, my] of mesaleler) { const rr = rng(Math.round(mx * 7 + my)); for (let k = 0; k < 3; k++) { const fl = 1 + .25 * Math.sin(t * (9 + k * 3) + mx + k), hh = s * (1.3 + rr() * .8) * fl * (k === 1 ? 1 : .65), ddx = (k - 1) * s * .3, yat = s * (.25 + rr() * .35);
    R.ates(E_P.sp([[mx + ddx - s * .45, my + s * .1], [mx + ddx - s * .3 + yat * .3, my - hh * .5], [mx + ddx + yat, my - hh], [mx + ddx + s * .1 + yat * .4, my - hh * .45], [mx + ddx + s * .45, my + s * .1]], true, 1.15), .75, { kutu: [mx - s * 1.5, my - s * 3, s * 4, s * 3.2] }); } }
  return mesaleler;
}
// flama: eğik direk + bez direğin üst kısmına BOYDAN bağlı, serbest kenarı rüzgârla dışa ve yukarı açılır (yatay kol yok: darağacı okunmasın; merkez, E).
// ton 'acik' (Yeşiller: açık, kırlangıç kuyruğu) | 'koyu' (Maviler: koyu, düz uç); çizgi yok (bayrak kuralı). a: direğin dikeyden açısı; u: bezin açılması 0..1; o.faz dalga fazı (eşzamanlılık)
function E_flama(R, x, y, L, a, ton, t, u = 1, o = {}) {
  const sx = Math.sin(a), cx = Math.cos(a), tx = x + sx * L, ty = y - cx * L, w = o.w ?? 3;
  R.koyu(E_P.poly([[x - w, y], [x + w, y], [tx + w, ty], [tx - w, ty]]), { pay: 2, payA: .4 }); if (u <= .01) return;
  const yon = o.yon ?? (a >= 0 ? 1 : -1), d = [sx, -cx], p = [cx * yon, sx * yon], bl = L * .2, uz = L * .62 * u, fz = o.faz ?? x * .01, n = 10, ust = [], alt = [];
  const yn = [p[0] + d[0] * .55, p[1] + d[1] * .55], yl = Math.hypot(...yn), e = [yn[0] / yl, yn[1] / yl], nn = [-e[1], e[0]];   // bezin uzandığı yön: dışa ve yukarı (yatay kol yok)
  for (let i = 0; i <= n; i++) { const v = i / n, dal = Math.sin(t * 3.4 + fz - v * 4) * L * .035 * v, gen = bl * (1 - v * .72), bx = tx + e[0] * uz * v + nn[0] * dal, by = ty + e[1] * uz * v + nn[1] * dal;
    ust.push([bx, by]); alt.push([bx - d[0] * gen, by - d[1] * gen]); }
  const uc = ton === 'acik' ? [[lerp(ust[n][0], alt[n][0], .5) - e[0] * uz * .12, lerp(ust[n][1], alt[n][1], .5) - e[1] * uz * .12]] : [];
  R.ton(E_P.sp([...ust, ...uc, ...alt.reverse()], true, .4), ton === 'koyu' ? .24 : .8, 1, { kw: 3 });
}
// darağacı (Π: iki direk + kalas; kaynaklı, yalnız P045 ve P047). Üç ip ("üçü asılıyor"), ip uçları düz, ilmik yok; önde dolu tahta iskele eteği (beden görünmez).
// o.tk (sn, çöküşten beri; P047): ÇÖKÜŞ (Neon üçüncü deneme: kalan dik direk + kırık kiriş "L7", devrik direkten sarkan ip darağacı okunuyordu).
// Yöntem: direklerin iskele üstündeki gövdesi ikişer, kalas üçe kırılır; parçalar asimetrik sırayla (sol önce, sağ ~0,2 sn sonra) hızla düşer ve iskelenin üstünde
// kısa kalas YIĞINI olur: hiçbiri dik değil, hepsi farklı eğik açıda, uç uca binerek (ortadan kesişip haç kurmaz). İpler kalas parçasıyla birlikte düşer, yığının üstüne yatar; direkte ip kalmaz.
// Direklerin iskele altındaki kökü iskele eteğinin ardında kalır (görünmez).
const E_YIGIN = [   /* [başlangıç cx, cy (s'ye göre), başlangıç açı, boy, en, bitiş cx, cy (iskele üstüne göre), bitiş açı, gecikme, ip?]: bitiş açıları tek yöne eğik (X ve haç yok) */
  [-.42, -.82, Math.PI / 2, .35, .05, -.2, -.035, .1, 0], [-.42, -.475, Math.PI / 2, .3, .05, .02, -.03, -.07, .05],
  [-.335, -.965, 0, .33, .07, -.1, -.085, .3, .02, 1], [0, -.965, 0, .3, .07, .13, -.075, .2, .09, 1],
  [.335, -.965, 0, .33, .07, .29, -.04, .4, .17, 1], [.42, -.82, Math.PI / 2, .35, .05, .02, -.12, .24, .2], [.42, -.475, Math.PI / 2, .3, .05, .36, -.02, .09, .24]];
function E_kalas(cx, cy, L, W, a, kir = 1) { const c = Math.cos(a), sn = Math.sin(a), P = ([u, v]) => [cx + u * c - v * sn, cy + u * sn + v * c], h = L / 2, w = W / 2;
  return E_P.poly([[-h, -w], [h - W * .5 * kir, -w], [h, -w * .2], [h - W * .3 * kir, w * .5], [h - W * .1, w], [-h + W * .4 * kir, w], [-h, w * .1], [-h + W * .25 * kir, -w * .5]].map(P)); }   // kırık uçlu kalas (iki ucu kıymıklı)
function E_daragaci(R, x, y, s, t, o = {}) {
  const dw = s * .05, px = s * .42, ty = y - s, kh = s * .07, ipL = s * .38, ipW = o.ipW ?? Math.max(2.5, s * .009), iy = y - s * .3, tk = o.tk ?? -1;
  const iskele = () => { R.ton(E_P.rect(x - s * .62, y - s * .3, s * 1.24, s * .3), o.iskeleV ?? .36, 1, { kw: 4 }); for (let k = 1; k < 3; k++) R.cizgi(E_P.poly([[x - s * .6, y - s * .3 + k * s * .1], [x + s * .6, y - s * .3 + k * s * .1]], false), 2, (o.iskeleV ?? .36) - .1, .6);
    R.ton(E_P.rect(x - s * .64, y - s * .31, s * 1.28, s * .025), o.v ?? .5, 1, { kw: 2 }); };
  if (tk <= 0) {   // ayakta Π
    const q = [E_P.rect(x - px - dw / 2, ty, dw, s), E_P.rect(x + px - dw / 2, ty, dw, s), E_P.rect(x - px - s * .08, ty, (px + s * .08) * 2, kh)];
    R.koyu({ l: q }, { pay: o.pay ?? 3, payA: .5, renk: o.renk });
    [x - s * .22, x - s * .02, x + s * .2].forEach((ix, i) => { const a = o.ipAci ? o.ipAci(i) : (o.sal || 0) * Math.sin(t * 1.6 + i * 1.3), ex = ix + Math.sin(a) * ipL, ey2 = ty + kh + Math.cos(a) * ipL;
      R.koyu(E_P.poly([[ix - ipW / 2, ty + kh], [ix + ipW / 2, ty + kh], [ex + ipW / 2, ey2], [ex - ipW / 2, ey2]]), { pay: 1.5, payA: .4, renk: o.renk }); });
    iskele(); return; }
  iskele();
  // çöküş: her parça kendi gecikmesiyle 0,42 sn'de düşer (yatay kayma hızlı başlar, düşüş yerçekimiyle), yere değince küçük sekme
  const q = [], ip = [];
  for (const [sx, sy, a0, L, W, ex, ey, a1, d, hasIp] of E_YIGIN) { const u = clamp((tk - d) / .42), ux = E.out2(u), uy = u * u, sek = u >= 1 ? Math.exp(-(tk - d - .42) * 9) * Math.sin((tk - d - .42) * 30) * .04 : 0;
    const cx = x + lerp(sx, ex, ux) * s, cy = lerp(y + sy * s, iy + ey * s, uy) - Math.abs(sek) * s * .3, a = lerp(a0, a1, E.out2(clamp(u * 1.25))) + sek;
    q.push(E_kalas(cx, cy, L * s, W * s, a, clamp(u * 3)));
    if (hasIp) { const iL = lerp(ipL, ipL * .5, u), ia = lerp(Math.PI / 2, a1 + .35 * Math.sign(a1 || 1), E.out2(u)), bx = cx + Math.sin(a) * W * s * .5, by = cy + Math.cos(a) * W * s * .5;   /* ip parçasıyla birlikte düşer, sonunda kalasın üstüne yatar */
      const ix2 = bx + Math.cos(ia) * iL, iy2 = by + Math.sin(ia) * iL * (u >= 1 ? .35 : 1); ip.push(E_P.poly([[bx - ipW / 2, by], [bx + ipW / 2, by], [ix2 + ipW / 2, iy2], [ix2 - ipW / 2, iy2]])); } }
  const hm = E.out2(clamp((tk - .25) / .45)), r = rng(471), hp = [[x - s * .36, iy + 2]];   // yığının tabanı: kalasların gömüldüğü düzensiz alçak tümsek (çubuk harf okunmasın)
  for (let i = 0; i <= 9; i++) { const u = i / 9; hp.push([x + lerp(-.33, .44, u) * s, iy - hm * s * (.03 + .07 * Math.sin(u * Math.PI) * (.6 + r() * .6))]); } hp.push([x + s * .47, iy + 2]);
  R.koyu({ l: [...q, ...ip, ...(hm > 0 ? [E_P.sp(hp, true, .6)] : [])] }, { pay: o.pay ?? 3, payA: .5, renk: o.renk });
}
// toz bulutu: düzensiz açık yamalar; a görünürlük, u yayılma; tohumlu
function E_toz(R, cx, cy, w, h, a, u, t, tohum = 1, v = .76) { if (a <= .01) return; const r = rng(tohum);
  for (let i = 0; i < 16; i++) { const ox = (r() - .5) * w * (.4 + .6 * u), oy = -r() * h * (.3 + .7 * u), rr = (40 + r() * 70) * (.5 + .7 * u) * w / 900, dr = Math.sin(t * .7 + i) * 8;
    const pts = Array.from({ length: 12 }, (_, j) => { const an = j / 12 * TAU, k = .7 + r() * .45; return [cx + ox + dr + Math.cos(an) * rr * 1.4 * k, cy + oy + Math.sin(an) * rr * k]; });
    R.ton(E_P.sp(pts, true, .9), v + (r() - .5) * .08, a * (.55 + r() * .35), { kenar: false }); } }
// yangın (gece ve yakın): yanginY'nin yuvarlak dilli geometrisi, iki sıcak tonla dolu (açık ton gece beyaz diş, BIZ.yangin'in sivri ucu diş okunuyordu)
function E_yangin(R, x0, x1, y, h, t, tohum = 1, A = 1) { if (A <= .01 || h < 2) return; const r = rng(tohum), n = Math.max(2, Math.round((x1 - x0) / 110)), dis = [], ic = [];
  for (let k = 0; k < n; k++) { const u = (k + .5) / n, cx = x0 + (x1 - x0) * u + (r() - .5) * 30, hh = h * (.5 + .9 * Math.sin(Math.PI * u) * (.5 + r() * .7)) * (1 + .14 * Math.sin(t * (3 + r() * 2) + k * 2.1)), w = (x1 - x0) / n * (.55 + r() * .3), yat = hh * (.22 + .1 * Math.sin(t * 1.5 + k)), sw = Math.sin(t * 2.6 + k) * 8;
    dis.push(E_P.sp([[cx - w, y + 40], [cx - w * .95, y - hh * .45], [cx - w * .55 + yat * .4 + sw, y - hh * .85], [cx + yat * .7 + sw, y - hh], [cx + w * .55 + yat * .6 + sw, y - hh * .82], [cx + w * .95, y - hh * .4], [cx + w, y + 40]], true, 1.0));
    ic.push(E_P.sp([[cx - w * .5, y + 40], [cx - w * .3, y - hh * .4], [cx + yat * .4 + sw * .6, y - hh * .58], [cx + w * .3, y - hh * .38], [cx + w * .5, y + 40]], true, 1.0)); }
  const kutu = [x0 - 60, y - h * 1.3, x1 - x0 + 120, h * 1.3 + 40]; R.ates({ l: dis }, .35, { kutu, a: .85 * A }); R.ates({ l: ic }, .8, { kutu: [kutu[0], y - h * .7, kutu[2], h * .7 + 40], a: .85 * A });
  const rk = rng(tohum + 9); for (let i = 0; i < 10; i++) { const u = ((t * (.3 + rk() * .3) + rk()) % 1), kx = x0 + rk() * (x1 - x0) + u * u * 100, ky = y - h * .6 - u * 260; R.ates(E_P.ell(kx, ky, 3 * (1 - u * .6), 3 * (1 - u * .6)), 1, { a: .6 * (1 - u) * A }); } }
// açık duman (gündüz yıkıntı): yukarı açılan soluk sütun
function E_duman(R, x, y, s, t, a = 1, tohum = 2, v = .66) { const r = rng(tohum);
  for (let i = 0; i < 8; i++) { const u = ((t * .12 + i / 8 + r() * .05) % 1), yy = y - u * 620 * s, ww = (50 + u * 220) * s, xx = x + Math.sin(u * 3 + i) * 24 * s + u * u * 200 * s, rr = rng(tohum * 31 + i);
    const pts = Array.from({ length: 12 }, (_, j) => { const an = j / 12 * TAU, q = .62 + rr() * .5 + .1 * Math.sin(t * .8 + j + i); return [xx + Math.cos(an) * ww * q, yy + Math.sin(an) * ww * .5 * q]; });
    R.ton(E_P.sp(pts, true, .95), v - .1 + u * .12, a * (.55 - u * .45), { kenar: false }); } }
// mızrak: ince sap + yaprak uç; a dikeyden açı (eğik), kesişme yok
function E_mizrak(R, x, y, L, a, o = {}) { const sx = Math.sin(a), cx = Math.cos(a), tx = x + sx * L, ty = y - cx * L, w = o.w ?? 2.5, uL = L * .1, px = cx * uL * .22, py = sx * uL * .22;
  R.koyu({ l: [E_P.poly([[x - w, y], [x + w, y], [tx + w, ty], [tx - w, ty]]), E_P.poly([[tx - px, ty - py], [tx + sx * uL * .5 - px * 1.1, ty - cx * uL * .5 - py * 1.1], [tx + sx * uL, ty - cx * uL], [tx + sx * uL * .5 + px * 1.1, ty - cx * uL * .5 + py * 1.1], [tx + px, ty + py]])] }, { pay: o.pay ?? 2, payA: .4, renk: o.renk }); }
// takım şeridi (Sabit 8 tonu, çizgisiz): omuzdan karşı kalçaya ÇAPRAZ kuşak (Neon: göğüsteki dörtgen kart gibi duruyordu). Mavi orta gri, Yeşil açık krem; iki uzun kenarı açık ince kesik.
// u 0..1: kuşak omuzdan kalçaya doğru uzayarak yapışır (ilk 0,1 sn'de görünür); b en çarpanı (uzak figürde kalınlaşır)
function E_omuzSerit(R, k, f, ton, u, b = 1, isik = 0) { if (u <= 0) return; const [ox, oy] = k.omuz, S = k.boy, a0 = [ox + f * S * .07, oy + S * .006], a1e = [ox - f * S * .13, oy + S * .27], L = E.out2(clamp(u * 1.4)), a1 = [lerp(a0[0], a1e[0], .25 + .75 * L), lerp(a0[1], a1e[1], .25 + .75 * L)];
  const w = S * .017 * b, n = [-(a1[1] - a0[1]), a1[0] - a0[0]], nl = Math.hypot(...n) || 1, nx = n[0] / nl * w, ny = n[1] / nl * w, P = E_P.poly([[a0[0] + nx, a0[1] + ny], [a1[0] + nx, a1[1] + ny], [a1[0] - nx, a1[1] - ny], [a0[0] - nx, a0[1] - ny]]);
  D_ust(R, P, R.renk(clamp((ton === 'koyu' ? .46 : .86) + .14 * isik)), clamp(u * 4));   /* Mavi orta gri (koyu siluet üstünde seçilsin; Neon v3), Yeşil krem; isik: sözcükte hafif aydınlanma */
  const kw = Math.max(1.6, S * .0045 * Math.min(b, 1.6)); for (const sg of [1, -1]) R.ic(E_P.poly([[a0[0] + sg * nx, a0[1] + sg * ny], [a1[0] + sg * nx, a1[1] + sg * ny]], false), kw); }
// sıradan erkek, dikey basık (yerden doğrulma ara pozu): sy 0..1 boy (taban sabit), egim öne eğilme
function E_kisiB(R, o, m = {}, sy = 1) { const k = KISI.yap(o), M = new DOMMatrix([1, 0, 0, sy, 0, o.y - o.y * sy]), T = P => ({ l: P.l.map(q => yolMat(q, M)) });
  R.koyu(T(k.koyu), { renk: m.renk, payA: m.payA, pay: m.pay }); if (k.ic.l.length) R.ic(T(k.ic), Math.max(1.4, k.boy * .004));
  return { ...k, omuz: [k.omuz[0], o.y - (o.y - k.omuz[1]) * sy], bas: [k.bas[0], o.y - (o.y - k.bas[1]) * sy] }; }
// tek dizde çöküş (P047; hassasiyet: teşehhüd/secde okunmasın): ön bacak dizi KALKIK (KISI 'otur': uyluk öne, baldır dik, ayak yerde), arka diz yerde ve baldırı geriye yatık
// (kalça topuğa oturmaz, iki diz yan yana yerde değil); el (u 0..1): öndeki kol omuzdan öne inip yen ağzıyla yere dayanır (el çizilmez). Tek siluet; döner: KISI kişisi
function E_diz(R, o, m = {}, el = 0) { const k = KISI.yap({ ...o, poz: 'otur' }), S = k.boy, f = o.f || 1, X = o.x, Y = o.y, ek = [];
  const H = [X - f * S * .03, Y - S * .27], Kn = [X - f * S * .2, Y - S * .03], Ft = [X - f * S * .4, Y - S * .035], w = S * .05;
  ek.push(E_P.sp([[H[0] - f * w, H[1] - w * .4], [H[0] + f * w * .6, H[1] + w * .3], [Kn[0] + f * w * .3, Kn[1] + w * .6], [Ft[0], Ft[1] + w * .55], [Ft[0] - f * w * .2, Ft[1] - w * .2], [Kn[0], Kn[1] - w * .7]], true, .5));   // arka bacak: kalçadan yerdeki dize, baldır geriye yatık
  if (el > 0) { const [ox, oy] = k.omuz, sh = [ox + f * S * .03, oy + S * .03], asa = [sh[0] + f * S * .06, sh[1] + S * .3], G = [X + f * S * (o.elX ?? .33), Y - S * .01], e = [lerp(asa[0], G[0], el), lerp(asa[1], G[1], el)], mid = [lerp(sh[0], e[0], .5) + f * S * .03 * el, lerp(sh[1], e[1], .5) - S * .02];
    const aw = S * .028; ek.push(E_P.sp([[sh[0] - aw, sh[1]], [mid[0] - aw, mid[1]], [e[0] - aw * 1.4, e[1]], [e[0] + aw * 1.4, e[1]], [mid[0] + aw, mid[1]], [sh[0] + aw, sh[1]]], true, .5)); }   // kol: yen ağzı yere dayanır
  R.koyu({ l: [...k.koyu.l, ...ek] }, { renk: m.renk, payA: m.payA, pay: m.pay }); if (k.ic.l.length) R.ic(k.ic, Math.max(1.4, S * .004)); return k; }
// genç general Belisarius (merkez: doruğu taşıyacak; sonraki bölümler de bunu kullanır). Siluet + TEK imza: tüylü miğfer (sorguç). Kılıç omuz askısında:
// tek çapraz askı sağ omuzdan karşı kalçaya iner, kemer yok, askı hiçbir çizgiyle kesişmez (göğüs kıvrım kesiği çizilmez); kın pelerin altında, yalnız kısa kabza bel hizasında (çaprazsız).
// o: KISI.yap seçenekleri (x, y, boy, f, poz, faz, go) + isik 0..1 (miğfer kenarı, tüy ve askı ışık alır), tuy 0..1 (tüy rüzgârla açılır), kilic 0..1 (P099: kılıç askıya paralel çapraz yükselir)
function E_belisarius(R, o = {}) {
  const f = o.f || 1, isik = o.isik ?? 1, tuy = o.tuy ?? 1, k = KISI.yap({ cins: 'e', yas: .34, donem: '532', ...o, sapka: null, kolPelerin: true });
  const [bx, by] = k.bas, S = k.boy, r = S * .066;
  // miğfer: alçak kubbe başı örter (alın hattında kenar), kısa ense siperi; sorguç kubbenin tepesinde önden arkaya, siluetin parçası (koyu): profilde tepeli miğfer okunur
  const mig = E_P.P(q => { q.moveTo(bx + f * r * 1.02, by - r * .12); q.ellipse(bx, by - r * .18, r * 1.06, r * .98, 0, f > 0 ? 0 : Math.PI, f > 0 ? -Math.PI : 0, f > 0); q.lineTo(bx - f * r * 1.08, by + r * .42); q.lineTo(bx - f * r * .62, by + r * .3); q.closePath(); });
  const sw = Math.sin((o.t || 0) * 2.3) * .08 * tuy, P2 = ([a, b]) => [bx + f * a * r, by + b * r];
  const sor = E_P.sp([[.55, -.92], [.52, -1.42], [.18, -1.74], [-.32, -1.82 - .1 * tuy], [-.82 - .35 * tuy, -1.64 + sw], [-1.12 - .55 * tuy, -1.3 + .05 * tuy + sw], [-1.06 - .5 * tuy, -1.02 + sw * .5], [-.72, -.86], [-.4, -1.02], [0, -1.12], [.3, -1.06]].map(P2), true, .75);   // sorguç: tepeden arkaya, rüzgârla kabarıp savrulur (başı çevrelemez: hale değil)
  R.koyu({ l: [...k.koyu.l, mig, sor] }, { renk: o.renk, payA: o.payA });
  D_ust(R, E_P.P(q => { q.moveTo(bx + f * r * 1.02, by - r * .1); q.quadraticCurveTo(bx, by - r * .32, bx - f * r * 1.04, by - r * .02); q.lineTo(bx - f * r * 1.02, by + r * .1); q.quadraticCurveTo(bx, by - r * .18, bx + f * r * 1.0, by + r * .04); q.closePath(); }), R.renk(lerp(.28, .5, isik)));   // miğfer kenar bandı (alın hattı; başın içinde)
  for (let i = 0; i < 5; i++) { const u = (i + 1) / 6; R.ic(E_P.sp([P2([lerp(.4, -.7, u), lerp(-1.1, -.95, u)]), P2([lerp(.3, -1.0 - .5 * tuy, u), lerp(-1.6, -1.25, u) - .08 * tuy])], false, .8), Math.max(1.4, S * .003)); }   // tüy kesikleri (açık ince)
  // askı: sağ omuzdan karşı kalçaya tek çapraz şerit (açık deri)
  const [ox, oy] = k.omuz, a0 = [ox + f * S * .07, oy + S * .012], a1 = [o.x - f * S * .075, o.y - S * .5], aw = S * .013, n = [-(a1[1] - a0[1]), a1[0] - a0[0]], nl = Math.hypot(...n), nx = n[0] / nl * aw, ny = n[1] / nl * aw;
  D_ust(R, E_P.poly([[a0[0] + nx, a0[1] + ny], [a1[0] + nx, a1[1] + ny], [a1[0] - nx, a1[1] - ny], [a0[0] - nx, a0[1] - ny]]), R.renk(lerp(.32, .58, isik)));
  // kabza: askının ucunda, pelerin kenarından kısa (kabza + topuz; balçak yok: çapraz okunmasın)
  const kl = o.kilic || 0, th = lerp(.7, 1.05, kl), kx = a1[0] - f * S * .006, ky = a1[1] + S * .01, kL = S * lerp(.07, .5, kl), ke = [kx + f * Math.cos(th) * kL, ky - Math.sin(th) * kL];
  D_ust(R, E_P.poly([[kx - S * .006, ky], [kx + S * .006, ky + S * .004], [ke[0] + S * .005, ke[1]], [ke[0] - S * .005, ke[1] - S * .003]]), R.renk(lerp(.26, .5, isik)));
  return k;
}
// sıradan erkek (isyancı, keşiş değil): D_kisi + göğüs kıvrımı; o KISI seçenekleri
const E_ER = { cins: 'e', yas: .42, donem: '532' };
// keşiş: alçak, yuvarlak başlık (sivri değil), uzun cübbe
function E_kesis(R, o) { const k = KISI.yap({ cins: 'e', yas: .6, donem: '532', ...o }); const [bx, by] = k.bas, r = k.boy * .064, f = o.f || 1;
  R.koyu({ l: [...k.koyu.l, E_P.P(q => { q.ellipse(bx - f * r * .1, by - r * .05, r * 1.22, r * 1.12, 0, Math.PI * .92, Math.PI * 2.08); q.lineTo(bx + f * r * .9, by + r * .5); q.lineTo(bx - f * r * 1.3, by + r * .9); q.closePath(); })] }, { renk: o.renk, pay: o.pay });
  return k; }
// ekran damgası (P009 kipi): köşede, büyükten oturur
function E_damga(ctx, s, x, y, t, t0, t1) { if (t < t0 || t > t1) return; const u = clamp((t - t0) / .18), a = clamp((t1 - t) / .25), sc = lerp(1.3, 1, E.out2(u));
  ctx.save(); ctx.globalAlpha = a; ctx.translate(x, y); ctx.rotate(-.04); ctx.scale(sc, sc); s = trBuyuk(s); ctx.font = '400 84px "Bebas Neue"'; ctx.letterSpacing = '4px'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  const w = ctx.measureText(s).width + 56; ctx.strokeStyle = 'rgba(40,30,22,.9)'; ctx.lineWidth = 4; ctx.strokeRect(-w / 2, -58, w, 116); ctx.lineWidth = 1.8; ctx.strokeRect(-w / 2 + 9, -49, w - 18, 98);
  ctx.fillStyle = 'rgba(40,30,22,.95)'; ctx.fillText(s, 0, 4); ctx.restore(); }
// araba (quadriga) yolu: gölge için (HIPO.araba geometrisi, tek renk dolgu)
function E_arabaYol(x, y, s, f, faz) { const q = []; q.push(E_P.rect(x - s * .5, y - s * .55, s, s * .5)); q.push(E_P.ell(x - s * .1 * f, y - s * .12, s * .28, s * .28));
  for (let k = 0; k < 2; k++) { const ax = x + f * s * (1.1 + k * .2), ay = y - s * .55 - k * s * .1, b = Math.sin(faz * TAU + k) * .25; q.push(E_P.sp([[ax - s * .5 * f, ay - s * .1], [ax + s * .3 * f, ay - s * .25], [ax + s * .55 * f, ay - s * .65], [ax + s * .75 * f, ay - s * .55], [ax + s * .5 * f, ay], [ax - s * .5 * f, ay + s * .1]], true, .8));
    for (const lb of [-.35, .3]) q.push(E_P.poly([[ax + lb * s * f, ay], [ax + (lb + b * (lb > 0 ? 1 : -1)) * s * f, ay + s * .45], [ax + (lb + .06 + b * (lb > 0 ? 1 : -1)) * s * f, ay + s * .45], [ax + (lb + .1) * s * f, ay]])); } return q; }
// bulanık tek renk dolgu (gölge, ışık): ton tuvalinde
function E_dol(R, P, renk, a = 1, blur = 0) { const g = R.g(); R.ton(E_P.rect(0, 0, 1, 1), .5, 0); g.save(); g.globalAlpha = a; g.fillStyle = renk; if (blur) g.filter = `blur(${blur}px)`; for (const p of (P.l || [P])) g.fill(p); g.restore(); }
// kemerli açıklık yolu (düz lentolu kasa yok: darağacı/haç okunmasın)
const E_kemer = (x, yb, w, ust) => E_P.P(q => { q.moveTo(x, yb); q.lineTo(x, ust + w / 2); q.arc(x + w / 2, ust + w / 2, w / 2, Math.PI, 0); q.lineTo(x + w, yb); q.closePath(); });
// çatı sırtı silueti (kubbesiz, kulesiz): x0..x1, taban zy
function E_catilar(R, x0, x1, zy, tohum, o = {}) { const r = rng(tohum); R[o.koyu ? 'koyu' : 'ton'](E_P.P(q => { q.moveTo(x0, zy + 60); let x = x0; while (x < x1) { const w = 90 + r() * 180, h = (o.h ?? 60) * (.4 + r()); q.lineTo(x, zy - h); if (r() < .55) q.lineTo(x + w * .5, zy - h - w * .16); q.lineTo(x + w, zy - h); x += w + r() * 20; } q.lineTo(x1, zy + 60); q.closePath(); }), ...(o.koyu ? [{ pay: 2, payA: .3 }] : [o.v ?? .3, 1, { kw: 3 }])); }

// ═══ E. İsyan ═══
// P045 (184,70; 3,48 sn) geniş: büyük sıçrama (527 → 532), sayfa çevrilir. Kış, soluk gök, açık zemin; uzakta darağacı (Π), rüzgâr duman şeridini sürüklüyor.
// Damga OCAK 532 `Ocak`ta. `yüz`de rüzgâr kalastaki iki boş ipi sallar (ilmiksiz); `idam`da darağacının önüne iki yandan küme yürür, düzensiz sıklaşır.
const E_P45 = { x: 1180, y: 690, s: 250 };
pf('P045', (R, st) => { const t = st.t, lt = t - st.at, dz = t - E_(st, 'yuz'), env = dz > 0 ? E.out3(clamp(dz / .15)) * Math.exp(-dz * 1.1) : 0, id = ey(st, 'idam', .7, E.out3), { x, y, s } = E_P45;
  R.havuz(1100, 380, 1500, { kar: .22, isi: .08, renk: '255,240,220' }); R.kenarIsik({ katlar: [3], d: 3, r: 1400, a: .5, x: 500, y: 100 });
  R.kat(0, .2, 0); R.tonGrad(E_P.rect(-800, -600, 3600, 1500), .64, .86, -100, 700); R.resim('gok', null, E_P.rect(-800, -600, 3600, 1400), [-800, -400, 3600, 1300], { mod: 'multiply', a: .22 });
  R.kat(1, .4, 0); E_catilar(R, -800, 2800, 640, 45, { v: .52, h: 50 }); R.sis(.45, '226,218,204');
  // rüzgârla sürüklenen duman şeridi (soldan sağa, yatık)
  R.kat(2, .5, 0); for (let i = 0; i < 3; i++) { const xx = ((lt * 70 + i * 700) % 2600) - 700, yy = 300 + i * 60 + Math.sin(lt + i) * 10, r = rng(90 + i); R.ton(E_P.sp(Array.from({ length: 12 }, (_, j) => { const an = j / 12 * TAU, q = .7 + r() * .4; return [xx + Math.cos(an) * 520 * q, yy + Math.sin(an) * 34 * q]; }), true, .9), .56, .45, { kenar: false }); }
  R.kat(2, .8, .3); R.ton(E_P.rect(-800, 690, 3600, 900), .8, 1, { kenar: false }); { const r = rng(5); for (let i = 0; i < 30; i++) { const yy = 700 + r() * 360, xx = -300 + r() * 2500, l = 40 + r() * 120; R.cizgi(E_P.poly([[xx, yy], [xx + l, yy + 2]], false), 1.4, .68, .4); } }
  R.kat(3, .8, .6); E_daragaci(R, x, y, s, t, { ipW: 5, ipAci: i => .04 * Math.sin(t * 1.6 + i * 1.3) + .6 * env * Math.cos(dz * 5.5 + i * .5) });   /* `yüz`de rüzgâr: ipler ilk karede savrulur */
  // küme: önce seyrek; `idam`da iki yandan yürüyüp darağacının önünde düzensiz sıklaşır (başlar farklı yönlerde, sıra yok)
  R.kat(4, .9, .6); E_serit(R, { y: 800, x0: 520, x1: 1800, s: 13, tohum: 451, t, dagink: true, yj: 1.8 });
  E_serit(R, { y: 815, x0: -400, x1: 300, s: 14, tohum: 452, t, dagink: true, yj: 1.6, dx: lerp(0, 760, id) });
  E_serit(R, { y: 825, x0: 2000, x1: 2600, s: 14, tohum: 453, t, dagink: true, yj: 1.6, dx: lerp(0, -760, id) });
  R.kat(5, 1.1, 0); HIPO.kumTozu(R, t, 760, 1060, .35);
}, { yuz: [1120, 440, 130, 120], idam: [80, 680, 600, 180] },
  [[0, { x: 960, y: 540, z: 1.0 }], [1, { x: 1050, y: 545, z: 1.08 }, E.lin]],
  { tr: { type: 'zaman', dur: .45 }, ust: (ctx, st) => E_damga(ctx, 'Ocak 532', 300, 150, st.t, st.at + .45 + .22, st.at + .45 + 3.15) });

// P046 (188,18; 5,44 sn) ayrıntı: hüküm kâğıdı masada (belge zemini, okunmaz satırlar), altında yedi kısa eğik kâğıt kesiği; mum ışığı titriyor. Beden yok.
// `mahkûm`da altına mühür basılır; `Dördünün`de soldaki dört kesik tabanına yatar (iz kalır), `üçü`nde sağdaki üç (ölüm dili, Sabit 4)
const E_P46 = { x0: 700, y: 760, dx: 74, h: 150 };
const E_CENTIK = Array.from({ length: 7 }, (_, i) => { const x = E_P46.x0 + i * E_P46.dx + (i >= 4 ? 40 : 0), y = E_P46.y, h = E_P46.h, w = 20; return { P: E_P.poly([[x - w / 2, y], [x + w / 2, y], [x + w / 2 + h * .32, y - h], [x - w / 2 + h * .32, y - h]]), taban: [x, y] }; });
pf('P046', (R, st) => { const t = st.t, lt = t - st.at, mh = ey(st, 'mahkum', .35), d4 = ey(st, 'dordunun', .5, E.lin), u3 = ey(st, 'ucu', .5, E.lin), fl = 1 + .05 * Math.sin(t * 11) + .03 * Math.sin(t * 17.3);
  R.havuz(1500 + 14 * Math.sin(t * 7), 120, 1000 * fl, { kar: .6, isi: .26 * fl, renk: '255,206,140' });   /* mum kadraj dışında (sağ üst): yalnız titreyen ışığı */
  R.kat(0, .9, 0); R.ton(E_P.rect(-400, -400, 2800, 1900), .2, 1, { kenar: false }); { const r = rng(3); for (let i = 0; i < 26; i++) { const yy = -200 + i * 60 + r() * 20; R.cizgi(E_P.sp([[-400, yy], [600, yy + 8 + r() * 10], [1400, yy - 6], [2400, yy + 10]], false, .8), 2, .14, .5); } }   // ahşap masa damarı (yatay)
  // hüküm kâğıdı (belge zemini, okunmaz satırlar)
  R.kat(1, .95, .7); SAYFA.zemin(R, 470, 190, 980, 720, 1, { v: .86, tohum: 46 });
  // mum (köşede, kadrajın sağ üstü): gövde + yuvarlak dilli küçük alev (okre; vurgu değil)
  // yedi kesik (sol dört, sağ üç); yatma 0,5 sn, dördü ve üçü kendi sözcüğünde, küçük kademeyle
  E_CENTIK.forEach((c, i) => { const T0 = E_(st, i < 4 ? 'dordunun' : 'ucu'), v = clamp((t - T0) / .45), u = E.out3(v);   /* yatma 0,45 sn; ilk evresi hızlı (sözcükle görünür başlar) */
    if (v > 0) KAGIT.yat(R, [c.P], c.taban, 1, { izKat: 1, vIz: .93, izCizgi: 1.2 });
    if (v < 1) { const sy = 1 - u, m = new DOMMatrix([1, 0, 0, sy, 0, c.taban[1] - c.taban[1] * sy]); R.kat(3, 1, .7); R.koyu({ l: [yolMat(c.P, m)] }, { pay: 2, payA: .4 }); } });
  // mühür: düz koyu mum, kenarı düzensiz, ortasında merkezsiz basma izi (halka tarama yok)
  if (mh > 0) { R.kat(4, 1, .6); const sc = D_yap(mh), cx = 960, cy = 850, r = rng(46), q = Array.from({ length: 16 }, (_, j) => { const an = j / 16 * TAU, k = .86 + r() * .22; return [cx + Math.cos(an) * 46 * k * sc, cy + Math.sin(an) * 40 * k * sc]; });
    R.koyu(E_P.sp(q, true, .9), { pay: 3, payA: .5, renk: 'rgb(46,30,24)' }); D_ust(R, E_P.ell(cx - 8 * sc, cy - 6 * sc, 18 * sc, 13 * sc, .4), 'rgb(70,48,38)', clamp(mh * 2)); }
}, { mahkum: [880, 780, 160, 140], dordunun: [690, 600, 300, 170], ucu: [1026, 600, 250, 170] },
  [[0, { x: 950, y: 620, z: 1.14 }], [1, { x: 955, y: 650, z: 1.3 }, E.lin]]);

// P047 (193,62; 7,01 sn) geniş → orta: darağacı (Π) yakından; rüzgâr kalastaki ipleri sallıyor, ip uçları iskele eteğinin ardında.
// `çöküyor`da kalas ortadan kırılır, toz kalkar; `İki`de tozun içinde iki koyu gölge seçilir; `düşüyor`da kırık kalastan sarkan iki düz ip ucu boşta sallanır (beden çizilmez);
// `yaşıyor`da iki adam ayakta tozdan yürüyerek çıkar; kamera onları izleyip orta ölçeğe gelir; `Mavi`de soldakinin omzuna koyu şerit, `Yeşil`de sağdakine açık şerit yapıştırılır
const E_P47 = { x: 980, y: 800, s: 560 };
pf('P047', (R, st) => { const t = st.t, lt = t - st.at, ck = ey(st, 'cokuyor', .5, E.in2), ik = ey(st, 'iki', .22, E.out2), D = E_(st, 'dusuyor'), dd = t - D, duE = dd > 0 ? E.out3(clamp(dd / .15)) * Math.exp(-dd * .7) : 0, du = ey(st, 'dusuyor', .2, E.out3), ya = ey(st, 'yasiyor', .4), mv = ey(st, 'mavi', .2, E.out3), ye = ey(st, 'yesil', .2, E.out3), { x, y, s } = E_P47;
  const C = E_(st, 'cokuyor'), Y = E_(st, 'yasiyor'), tz = clamp((t - C) / 1.6), sars = ck > 0 && ck < 1 ? Math.sin(t * 60) * 6 * (1 - ck) : 0;
  R.havuz(900, 360, 1600, { kar: .26, isi: .08, renk: '255,240,220' }); R.kenarIsik({ katlar: [3, 4], d: 3, r: 1500, a: .5, x: 400, y: 0 });
  R.kat(0, .2, 0); R.tonGrad(E_P.rect(-1200, -600, 4000, 1600), .62, .84, -100, 760);
  R.kat(1, .45, 0); E_catilar(R, -1200, 2800, 560, 47, { v: .5, h: 70 }); R.sis(.4, '226,218,204');
  R.kat(2, .8, .3); R.ton(E_P.rect(-1200, y - 10, 4000, 900), .8, 1, { kenar: false }); { const r = rng(6); for (let i = 0; i < 40; i++) { const yy = y + 10 + r() * 300, xx = -900 + r() * 3100, l = 40 + r() * 140; R.cizgi(E_P.poly([[xx, yy], [xx + l, yy + 2]], false), 1.6, .68, .4); } }
  // toz (arka: figürlerin ardında açık perde)
  R.kat(3, 1, .6); E_daragaci(R, x + sars, y, s, t, { tk: t >= C ? t - C : -1, renk: (v => `rgb(${Math.round(lerp(30, 66, v))},${Math.round(lerp(24, 56, v))},${Math.round(lerp(19, 47, v))})`)(clamp((t - C - .5) / .6)), ipW: 5, ipAci: i => .06 * Math.sin(t * 1.6 + i * 1.3) });   /* `çöküyor`da kalas ve direkler kısa kalaslara kırılıp iskelenin üstüne yığılır (asimetrik, ~0,65 sn) */
  const ta = ck > 0 ? clamp(tz * 3) * (1 - .85 * clamp((t - Y) / 1.8)) : 0; E_toz(R, x - 200, y + 50, 1200, 460, ta, tz, t, 47, .8);
  // iki adam: tozun içinde; `İki`de koyu gölge olarak seçilir (ayakta, yarı eğik), `düşüyor`da yere çöker (biri oturur, öteki dizüstü eğik: yan yana aynı poz yok),
  // `yaşıyor`da doğrulur ve sola yürüyerek tozdan çıkar
  const dy_ = t - Y, dw_ = dy_ - .4, yol = dw_ > 0 ? 400 * Math.min(dw_, .35) + (dw_ > .35 ? 400 * .12 * E.out2(clamp((dw_ - .35) / .2)) : 0) : 0, go = dw_ > 0 ? E.out3(clamp(dw_ / .15)) * (1 - E.io2(clamp((dw_ - .35) / .2))) : 0, kalk = dy_ > 0 ? E.out3(clamp(dy_ / .4)) : 0,   /* yürüyüş `Mavi`den ~0,75 sn önce biter (ölçüm tabanı sakin kalsın) */   /* `düşüyor`da çöker, `yaşıyor`da yerden doğrulur (0,5 sn), sonra yürür; Mavi'den önce durur */ ga = clamp(ik * .9 + ya * .1) * (ck > 0 ? 1 : 0);
  R.kat(4, 1, .7 * ga); if (t >= C) { const ya2 = clamp((t - C - .25) / .5) * (1 - .4 * clamp((t - Y - 1.2) / 1.5)); E_toz(R, x + 40, y - s * .27, 640, 110, ya2 * .62, 1, t + 5, 470, .74); }   /* yığının önünde alçak toz perdesi (figürlerin katında, onların ardında): kalaslar tozun ardında kalır */
  if (ga > 0) { const diz = kalk < .5, k2 = diz ? 0 : (kalk - .5) * 2, k1 = diz ? kalk * 2 : 1, cok = t < Y ? du : 1 - k1;   /* Neon v6: dimdik belirip sonra çömeliyorlardı. Şimdi tozda belirdiklerinde tek dizde (ön diz kalkık, arka diz yerde);
       `düşüyor`da gövde öne çöker, öndeki yen yere dayanır; `yaşıyor`da doğrulup ayağa kalkarlar */
    const rk = ga < 1 ? `rgba(24,19,15,${ga.toFixed(3)})` : undefined, mm = { renk: rk, payA: ga * ga, pay: ga < 1 ? 1 : undefined };
    let kA, kB;
    if (diz) { kA = E_diz(R, { ...E_ER, yas: .6, x: x - 600, y: y + 60, boy: 280, f: -1, egim: lerp(.06, .58, cok), basEgim: .14 * cok }, mm, cok);
      kB = E_diz(R, { ...E_ER, yas: .26, x: x - 370, y: y + 40, boy: 320, f: -1, egim: lerp(.08, .16, cok), basEgim: lerp(-.05, -.28, cok), elX: .1 }, mm, cok); }   /* ikisi aynı yöne ama farklı: A öne çöker, eli önde yerde; B dik kalır, yen yanında yere iner, baş yukarı (sıra okunmasın) */   /* ikisi aynı yöne (ayna simetri yok), farklı eğim ve kol */
    else { const A = { ...E_ER, yas: .6, x: x - 590 - yol, y: y + 60, boy: 280, f: -1, poz: go > .05 ? 'yuru' : 'dur', faz: yol / 200, go, egim: lerp(.25, 0, k2) }, B = { ...E_ER, yas: .26, x: x - 410 - yol * 1.02, y: y + 66, boy: 330, f: -1, poz: go > .05 ? 'yuru' : 'dur', faz: yol / 230 + .5, go, egim: lerp(.2, 0, k2) };   /* iki ayrı siluet: Mavi yaşlıca, kısa; Yeşil genç, uzun */
      kA = E_kisiB(R, A, mm, lerp(.84, 1, k2)); kB = E_kisiB(R, B, mm, lerp(.86, 1, k2)); }
    if (t >= D && t < D + .8) { const dd2 = t - D; E_toz(R, x - 470, y + 74, 520, 110, .9 * clamp(dd2 / .06) * (1 - clamp(dd2 / .8)), .5 + dd2, t, 4747, .84); }   /* `düşüyor`da dizlerin dibinde kısa toz */
    const pl = w => { const d = t - E_(st, w); return d > 0 ? clamp(d / .1) * Math.exp(-d * 1.6) : 0; }; E_omuzSerit(R, kA, -1, 'koyu', mv, 1.6, pl('mavi')); E_omuzSerit(R, kB, -1, 'acik', ye, 1.3, pl('yesil'));   /* sözcükte kuşak belirir ve kısa bir an aydınlanır */ }
  // toz (ön: yerden ince, figürlerin dizine dek; `yaşıyor`dan sonra çekilir)
  R.kat(5, 1, 0); E_toz(R, x - 400, y + 120, 600, 50, ta * .5, tz, t + 3, 48, .76);   /* ön toz yalnız yerde (bacakları örtüp hayalet okutmasın) */
  R.kat(6, 1.1, 0); HIPO.kumTozu(R, t, y - 40, y + 260, .4);
}, { cokuyor: [820, 220, 340, 120], iki: [420, 560, 360, 320], dusuyor: [300, 690, 400, 200], yasiyor: [380, 560, 480, 320], mavi: [200, 590, 100, 90], yesil: [320, 555, 105, 95] },
  [[0, { x: 960, y: 540, z: 1.0 }], ['@yasiyor+0.1', { x: 930, y: 560, z: 1.08 }, E.lin], ['@mavi-0.95', { x: 290, y: 700, z: 1.86 }, E.io2], [1, { x: 280, y: 702, z: 1.9 }, E.lin]]);

// P048 (200,63; 3,2 sn) geniş: gündüz Haliç; su akıyor; sağda karşı kıyı (alçak rıhtım) ve bazilika (kubbesiz, haçsız) sis içinde. Kayıkta iki keşiş ve iki adam (omuz şeritleri).
// `kayıkla`da kayık soldaki kıyıdan ayrılıp karşıya kayar; `kıyısına`da burnu karşı kıyıya değer, bazilikanın kapısına ışık düşer
const E_P48 = { zy: 560, k0: 360, k1: 1520, sy: 870, kk: 1780 };   /* bazilika kıyının hemen üstünde */
pf('P048', (R, st) => { const t = st.t, lt = t - st.at, ka = clamp((t - E_(st, 'kayikla')) / 1.25), ky = ey(st, 'kiyisina', .5), { zy, k0, k1, sy, kk } = E_P48, kx = lerp(k0, k1, E.out2(ka)), sal = Math.sin(t * 1.8) * 4;
  R.havuz(1700, 380, 1500, { kar: .24, isi: .1, renk: '255,236,206' });
  R.kat(0, .2, 0); R.tonGrad(E_P.rect(-800, -600, 3600, 1300), .66, .84, -100, zy);
  R.kat(1, .45, 0); R.ton(E_P.P(q => { q.moveTo(-800, zy + 20); q.lineTo(-800, zy - 40); q.quadraticCurveTo(200, zy - 120, 700, zy - 60); q.quadraticCurveTo(1300, zy - 150, 2000, zy - 90); q.lineTo(2800, zy - 70); q.lineTo(2800, zy + 20); q.closePath(); }), .56, 1, { kw: 3 }); R.sis(.4, '220,212,196');
  // su: açık gri; akan kıpırtı çizgileri
  R.kat(2, .8, 0); R.tonGrad(E_P.rect(-800, zy, 3600, 900), .66, .52, zy, sy + 200); { const r = rng(48); for (let i = 0; i < 50; i++) { const yy = zy + 14 + r() * 520, l = 30 + r() * 90 * (1 + (yy - zy) / 300), xx = ((r() * 2800 + lt * (30 + r() * 30)) % 2800) - 500; R.cizgi(E_P.poly([[xx, yy], [xx + l, yy + 1]], false), 1.2 + (yy - zy) / 260, .76, .5); } }
  // karşı kıyı (sağ): taş rıhtım, üstünde bazilika (uzun gövde, alçak ahşap çatı; haç ve kubbe yok) ve kapı
  R.kat(3, 1, .5); R.ton(E_P.poly([[kk, sy - 20], [2900, sy - 20], [2900, 1400], [kk + 40, 1400]]), .4, 1, { kw: 4 }); R.ton(E_P.rect(kk, sy - 26, 1200, 14), .56, 1, { kenar: false });
  const bz = kk + 300; R.ton(E_P.P(q => { q.moveTo(bz - 300, sy - 20); q.lineTo(bz - 300, sy - 300); q.lineTo(bz - 220, sy - 360); q.lineTo(bz + 420, sy - 360); q.lineTo(bz + 480, sy - 300); q.lineTo(bz + 480, sy - 20); q.closePath(); }), .42, 1, { kw: 3 });
  for (let i = 0; i < 6; i++) R.ton(E_kemer(bz - 160 + i * 100, sy - 250, 36, sy - 320), .26, 1, { kenar: false });
  R.ton(E_kemer(bz - 260, sy - 22, 70, sy - 170), lerp(.2, .92, ky), 1, { kw: 2 }); if (ky > 0) R.isik(bz - 225, sy - 90, 200, .5 * ky); R.sis(.18, '220,212,196');
  // yakın kıyı (sol): koyu taş rıhtım
  R.kat(3, 1, .6); R.ton(E_P.poly([[-800, sy - 20], [k0 - 230, sy - 20], [k0 - 200, 1400], [-800, 1400]]), .28, 1, { kw: 4 });
  // kayık: alçak gövde, dört figür (iki keşiş alçak yuvarlak başlıklı; kürek kısa)
  R.kat(4, 1, .7); const by = sy + 10 + sal * .6, kv = E_P.sp([[kx - 230, by - 40], [kx - 200, by + 8], [kx + 180, by + 8], [kx + 250, by - 50], [kx + 200, by - 40], [kx - 220, by - 34]], true, .6);
  E_kesis(R, { x: kx - 150, y: by - 30, boy: 210, f: 1, basEgim: .06 * Math.sin(t * 2.2) });
  const a1 = D_kisi(R, { ...E_ER, x: kx - 40, y: by - 30, boy: 220, f: 1 }), a2 = D_kisi(R, { ...E_ER, yas: .48, x: kx + 55, y: by - 30, boy: 226, f: 1 });
  E_omuzSerit(R, a1, 1, 'koyu', 1); E_omuzSerit(R, a2, 1, 'acik', 1); E_kesis(R, { x: kx + 155, y: by - 30, boy: 204, f: -1 });
  R.koyu(kv, { pay: 3, payA: .5 }); { const ra = .6 + .25 * Math.sin(t * 3.4) * (ka > 0 && ka < 1 ? 1 : .3), ox = kx - 150, oy = by - 80; R.koyu(E_P.poly([[ox - 3, oy], [ox + 3, oy], [ox - Math.sin(ra) * 150 + 3, oy + Math.cos(ra) * 150], [ox - Math.sin(ra) * 150 - 3, oy + Math.cos(ra) * 150]]), { pay: 2, payA: .4 }); }   // kısa kürek
  R.kat(5, 1, 0); { const g = R.g(); R.ton(E_P.rect(0, 0, 1, 1), .5, 0); g.save(); g.globalAlpha = .5 * (ka > 0 ? 1 : 0); g.strokeStyle = R.renk(.84); g.lineWidth = 3; for (let i = 0; i < 4; i++) { const xx = kx - 240 - i * 70 - (lt * 20) % 70; g.beginPath(); g.moveTo(xx, by + 12 + i * 4); g.lineTo(xx - 60, by + 14 + i * 4); g.stroke(); } g.restore(); }   // iz suyu
}, { kayikla: [140, 700, 520, 260], kiyisina: [1800, 690, 110, 170] },
  [[0, { x: 860, y: 600, z: 1.0 }], ['@kayikla', { x: 872, y: 600, z: 1.0 }, E.lin], ['@kiyisina-0.5', { x: 1350, y: 600, z: 1.02 }, E.io2], ['@kiyisina', { x: 1384, y: 600, z: 1.022 }, E.lin], [1, { x: 1420, y: 600, z: 1.03 }, E.lin]]);

// P049 (203,83; 4,79 sn) orta: kilise avlusu (bazilika yan cephesi ve revak; haçsız). İki keşiş ve iki adam sağdan revağa yürür.
// `saklıyor`da dördü revağın kemerlerinin ardındaki gölgeye girip kaybolur (kapı motifi yok); `kuşatıyor`da avlu duvarının üstünde eğik mızrak uçları düzensiz bir yay hâlinde belirir
pf('P049', (R, st) => { const t = st.t, lt = t - st.at, S = E_(st, 'sakliyor'), sk = ey(st, 'sakliyor', .3, E.out3), ku = ey(st, 'kusatiyor', .3, E.out3), zy = 960;
  R.havuz(1300, 380, 1300, { kar: .36, isi: .12, renk: '255,232,196' }); R.kenarIsik({ katlar: [3], d: 3, r: 1300, a: .5, x: 1800, y: 100 });
  R.kat(0, .3, 0); R.tonGrad(E_P.rect(-800, -600, 3600, 1000), .64, .8, -200, 300);
  // avlu duvarı (arkada, üst kenarı y 300) + üstünde mızrak uçları
  R.kat(1, .55, .3); if (ku > 0) { const r = rng(49); for (let i = 0; i < 22; i++) { const xx = -300 + i * 120 + r() * 70, arc = Math.sin(clamp((xx + 300) / 2600) * Math.PI), L = (60 + 80 * arc + r() * 40) * clamp(ku * 1.6 - r() * .15), a = (r() - .5) * .7 + (xx - 960) / 3000; if (L > 4) E_mizrak(R, xx, 340, L + 40, a, { w: 4 }); } }
  R.ton(E_P.rect(-800, 300, 3600, 700), .54, 1, { kw: 3 }); R.ton(E_P.rect(-800, 292, 3600, 22), .62, 1, { kenar: false });
  // bazilika yan cephesi (sağda, yüksek pencereler)
  R.kat(2, .8, .5); R.ton(E_P.rect(1080, 120, 1600, zy - 120), .46, 1, { kw: 3 }); R.ton(E_P.poly([[1060, 130], [1300, 40], [2700, 40], [2700, 130]]), .32, 1, { kw: 3 }); for (let i = 0; i < 7; i++) R.ton(E_kemer(1160 + i * 170, 380, 70, 220), .24, 1, { kenar: false });
  // revak içi (koyu gölge): figürlerin ARKASINDA
  R.ton(E_P.rect(-500, 420, 1590, zy - 420), lerp(.34, .08, sk), 1, { kenar: false });   /* `saklıyor`da revak içi kararır */ R.ton(E_P.rect(-500, 380, 1590, 60), .42, 1, { kw: 3 });
  R.ton(E_P.rect(-800, zy, 3600, 600), .66, 1, { kenar: false }); for (let k = 0; k < 5; k++) R.cizgi(E_P.poly([[-800, zy + 20 + k * k * 12], [2800, zy + 20 + k * k * 12]], false), 1.6, .56, .5);
  // dört figür: sağdan sola revağa yürür; `saklıyor`da kemerlerin ardına girer ve gölgeye karışır (koyu üstüne koyu)
  R.kat(3, 1, .7); const yol = lt * 150 + (t > S ? (t - S) * 190 : 0), kar = 1 - .9 * sk;
  [[1180, 'k', .0], [1340, 'e', .3], [1500, 'k', .6], [1650, 'e', .9]].forEach(([x0, tip, ph], i) => { const o = { x: x0 - yol, y: zy + 4, boy: 420, f: -1, poz: 'yuru', faz: yol / 300 + ph, go: 1 };
    const ic = clamp((1090 - o.x) / 160), rk = `rgba(${Math.round(lerp(24, 30, ic))},${Math.round(lerp(19, 22, ic))},${Math.round(lerp(15, 18, ic))},1)`;
    const k = tip === 'k' ? E_kesis(R, { ...o, renk: rk, pay: lerp(6, 1, ic * sk) }) : D_kisi(R, { ...E_ER, yas: .42 + i * .03, ...o }, { renk: rk, payA: 1 - ic * sk }); if (tip === 'e') E_omuzSerit(R, k, -1, i === 1 ? 'koyu' : 'acik', 1 - ic * sk * .98); });
  // revak kemerleri (ön katman: figürler ayakların ardından geçer) + kemer içi gölge `saklıyor`da derinleşir (kemer açıklıklarına kırpılı)
  R.kat(4, 1, .5); for (let i = 0; i < 5; i++) { const cx = -400 + i * 300; R.ton(E_P.P(q => { q.moveTo(cx, zy); q.lineTo(cx, 520); q.arc(cx + 150, 520, 150, Math.PI, 0); q.lineTo(cx + 300, zy); q.lineTo(cx + 262, zy); q.lineTo(cx + 262, 520); q.arc(cx + 150, 520, 112, 0, Math.PI, true); q.lineTo(cx + 38, zy); q.closePath(); }), .5, 1, { kw: 2 }); }
  { const ac = E_P.P(q => { for (let i = 0; i < 5; i++) { const cx = -400 + i * 300 + 38; q.moveTo(cx, zy); q.lineTo(cx, 520); q.arc(cx + 112, 520, 112, Math.PI, 0); q.lineTo(cx + 224, zy); q.closePath(); } }); E_dol(R, ac, 'rgb(20,14,10)', .78 * sk); }
}, { sakliyor: [-100, 440, 1100, 500], kusatiyor: [200, 170, 1300, 150] },
  [[0, { x: 1120, y: 560, z: 1.12 }], [1, { x: 960, y: 538, z: 1.0 }, E.lin]]);

// P050 (208,62; 5,21 sn) yakın → geniş (P050+P051): sabah, Hipodrom girişinin kemeri; kemerin üstünde direksiz sarılı saçak (bayrak + direk yerine: darağacı ve bayrak okunmasın).
// `salı`da saçak rüzgârla açılır; `günü`nde kemerin altından iki arabanın tekerleği ve kum tozu geçer; 2,6 sn'de kemerden tribünlere vinç; `yüz`de iki tribün tepeye kadar dolar
const E_P50 = { ax: 960, ay: 940, aw: 300, au: 520 };
pf('P050', (R, st) => { const t = st.t, lt = t - st.at, sa = ey(st, 'sali', .6, E.out2), gu = clamp((t - E_(st, 'gunu')) / .75), yz = t - E_(st, 'yuz'), { ax, ay, aw, au } = E_P50;
  R.havuz(960, 200, 1700, { kar: .3, isi: .12, renk: '255,232,196' }); R.kenarIsik({ katlar: [3], d: 3, r: 1500, a: .5, x: 300, y: -300 });
  R.kat(0, .5, 0); R.tonGrad(E_P.rect(-1200, -1400, 4400, 1100), .66, .82, -1300, -500);
  // iki tribün (sol ve sağ blok), basamaklı; seyrek başlar, `yüz`de alttan tepeye sıra sıra dolar
  R.kat(1, .85, .4); R.ton(E_P.rect(-1600, -760, 5200, 2400), .44, 1, { kenar: false }); for (const [x0, x1] of [[-1200, 760], [1160, 3200]]) { R.ton(E_P.rect(x0, -760, x1 - x0, 1100), .46, 1, { kw: 3 }); for (let k = 0; k < 15; k++) R.ton(E_P.rect(x0, -740 + k * 72, x1 - x0, 7), .36, 1, { kenar: false }); }
  { const fig = [], fig2 = []; for (let k = 0; k < 14; k++) for (const [x0, x1, sd] of [[-1150, 720, 0], [1200, 3150, 1]]) { const yy = -690 + k * 72, ys = 1 - (k / 14);
    for (const F of figurSirasi([[x0, yy], [x1, yy]], 13, 500 + k * 3 + sd, { sik: 2.1, yj: .5, bas: true, bosluk: .78 })) fig.push(F);
    const u = clamp((yz - ys * .2) / .08); if (u > 0) for (const F of figurSirasi([[x0, yy], [x1, yy]], 13, 700 + k * 3 + sd, { sik: 1.9, yj: .6, bas: true, bosluk: .08 })) fig2.push(F); }
    R.koyu({ l: fig.map(F => F.P) }, { pay: 2, payA: .3 }); if (fig2.length) R.koyu({ l: fig2.map(F => F.P) }, { pay: 2, payA: .3 }); }
  R.sis(.2, '226,214,190');
  // giriş kulesi + kemer (dolu taş); kemerin içinden pist kumu ve karşı tribün
  R.kat(2, 1, .6); R.ton(E_P.rect(-1600, au - 200, 5200, 1400), .4, 1, { kw: 4 }); for (let k = 0; k < 9; k++) R.ton(E_kemer(-1400 + k * 500 + (k >= 5 ? 160 : 0), ay, 160, au + 60), .3, 1, { kenar: false }); R.ton(E_P.rect(-1600, ay, 5200, 600), .72, 1, { kenar: false }); R.ton(E_P.P(q => { q.rect(ax - 330, -800, 660, ay + 800); }), .5, 1, { kw: 4 });   /* alt duvar boyunca kemer dizisi (giriş kemeri ortada en büyüğü), önde pist kumu; kule tribünler arasında yukarı uzanır */ for (let k = 0; k < 6; k++) R.cizgi(E_P.poly([[ax - 330, au - 200 + k * 90], [ax + 330, au - 200 + k * 90]], false), 2, .42, .5);
  const ag = E_kemer(ax - aw / 2, ay, aw, au); R.ton(ag, .78, 1, { kw: 3 }); R.klipYol(ag); R.ton(E_P.rect(ax - aw, au - 20, aw * 2, 260), .58, 1, { kenar: false }); { const fig = []; for (let k = 0; k < 4; k++) for (const F of figurSirasi([[ax - aw, au + 20 + k * 40], [ax + aw, au + 20 + k * 40]], 8, 60 + k, { sik: 2, yj: .4, bas: true })) fig.push(F); for (const F of fig) R.ton(F.P, .44, 1, { kenar: false }); }
  R.ton(E_P.rect(ax - aw, au + 200, aw * 2, 400), .76, 1, { kenar: false });
  // iki araba geçer (tekerlek: düz disk + kenar çentiği, ≤ 2 dönüş/sn; tel yok)
  // iki araba geçer (Neon v6: kadrajın altında kesilen köşeli kasa koyu leke okunuyordu). Araba küçük ve kemerin içindeki kumda, tamamı kadrajda:
  // tekerlek (düz disk + kenar çentiği, ≤ 2 dönüş/sn; tel yok), yuvarlak önlü alçak kasa, içinde öne eğik arabacı. Ok çizilmez (top namlusu okunuyordu)
  if (gu > 0 && gu < 1) for (let i = 0; i < 2; i++) { const u = clamp(gu * 1.35 - i * .35), sc = .62, xx = lerp(ax - aw + 10, ax + aw + 60, u), yy = au + 336;   /* kamera geri çekilmeden kemeri geçer; tamamı kadrajda */ if (u <= 0 || u >= 1) continue;
    E_toz(R, xx - 150 * sc, yy, 380 * sc, 90, .6 * (1 - u * .3), .6, t, 50 + i, .82);
    D_kisi(R, { ...E_ER, x: xx - 18 * sc, y: yy - 92 * sc, boy: 210 * sc, f: 1, egim: .32 });   /* arabacı: kasanın içinde, öne eğik */
    R.koyu({ l: [E_P.ell(xx - 10 * sc, yy - 48 * sc, 48 * sc, 48 * sc), E_P.sp([[xx - 62 * sc, yy - 60 * sc], [xx - 60 * sc, yy - 112 * sc], [xx + 30 * sc, yy - 128 * sc], [xx + 78 * sc, yy - 96 * sc], [xx + 74 * sc, yy - 56 * sc]], true, .7)] }, { pay: 2, payA: .4 });
    const an = t * 2 * TAU, wx = xx - 10 * sc, wy = yy - 48 * sc; D_ust(R, E_P.ell(wx + Math.cos(an) * 26 * sc, wy + Math.sin(an) * 26 * sc, 5, 5), R.renk(.6)); }
  R.klipBitir(); R.cizgi(ag, 12, .34, 1);
  // saçak: kemerin üstünde, direksiz; sarılı rulo soldan sağa açılır, üç sarkma (yatay bant; dikey çıta yok)
  R.kat(3, 1, .6); { const x0 = ax - 260, x1 = ax + 260, yb = au - 70, xr = lerp(x0 + 30, x1, sa), sw = Math.sin(t * 2.4) * 6 * sa;
    if (sa > .01) { R.ton(E_P.rect(x0, yb - 14, xr - x0, 26), .6, 1, { kw: 2 }); for (let i = 0; i < 3; i++) { const a = x0 + i * (x1 - x0) / 3, b = a + (x1 - x0) / 3; if (xr <= a + 10) continue; const bb = Math.min(b, xr), d = 70 * clamp((xr - a) / (b - a)); R.ton(E_P.P(q => { q.moveTo(a, yb + 10); q.quadraticCurveTo((a + bb) / 2 + sw, yb + 10 + d * 2, bb, yb + 10); q.closePath(); }), .66, 1, { kw: 2 }); } }
    R.ton(E_P.ell(xr, yb - 2, 20, 26), .5, 1, { kw: 2 }); }
}, { sali: [700, 340, 560, 160], gunu: [800, 780, 360, 170], yuz: [-300, -650, 1000, 900] },
  [[0, { x: 960, y: 640, z: 2.1 }], ['@sali', { x: 960, y: 625, z: 2.14 }, E.lin], ['@gunu+0.15', { x: 960, y: 640, z: 2.18 }, E.lin], ['@gunu+0.7', { x: 960, y: 170, z: .75 }, E.io2], [1, { x: 960, y: 130, z: .72 }, E.lin]]);

// P052 (213,83; 4,54 sn) orta: iki tribün locaya dönük (loca F_locaGovde: kemerli, merdivenli, örtülü; Neon v5: üçgen alınlıklı ayrı loca kalktı); flamalar eğik direklerde, alçakta. `imparatora`da loca örtüsü açılır, Jüstinyen (diadem, koyu chlamys, yanda yamuk tablion) ışığa çıkar;
// `aynı`da iki tribünün flamaları aynı anda kalkar; `affet`te iki tribünde baş dalgası ayrı fazlarla locaya doğru geçer, açık yaylardan ses halkaları ilerler (eğilme yok)
const E_LOCA = { x: 960, y: 470 };
pf('P052', (R, st) => { const t = st.t, im = ey(st, 'imparatora', .6, E.io2), ay = ey(st, 'ayni', .45, E.out3), af = t - E_(st, 'affet'), lx = E_LOCA.x, ly = E_LOCA.y;
  R.havuz(960, 330, 1400, { kar: .36, isi: .14, renk: '255,226,180' }); R.kenarIsik({ katlar: [3, 4, 5], d: 3, r: 1400, a: .45, x: 960, y: 120 });
  R.kat(0, .3, 0); R.tonGrad(E_P.rect(-800, -600, 3600, 900), .64, .78, -400, 200);
  // karşı tribün (loca bu tribünün ortasında): soluk baş dokusu
  R.kat(1, .6, .3); R.ton(E_P.rect(-800, 120, 3600, 1400), .46, 1, { kenar: false }); for (let k = 0; k < 6; k++) R.ton(E_P.rect(-800, 150 + k * 60, 3600, 6), .38, 1, { kenar: false });
  { const fig = []; for (let k = 0; k < 6; k++) for (const F of figurSirasi([[-700, 190 + k * 60], [2700, 190 + k * 60]], 9 + k * .5, 520 + k, { sik: 2, yj: .4, bas: true, bosluk: .2 })) if (Math.abs(F.x - lx) > 250) fig.push(F); for (const F of fig) R.ton(F.P, .34, 1, { kenar: false }); } R.sis(.25, '220,206,180');
  // loca: TEK LOCA SETİ (F_locaGovde: kemerli üst, sol merdiven, taş blok; F/G/H'deki locayla aynı, ölçek 1,3). İçi `imparatora`da aydınlanır, örtü iki yana açılır;
  // Jüstinyen tahtın SOLUNDA, sağa dönük (F_H dünyasındaki yeri: P066, P068, P069 ile aynı taraf ve yön)
  const LS = 1.3; R.kat(2, .75, .5); F_locaGovde(R, { lx, lf: ly, s: LS, icV: lerp(.12, .42, im) }); F_taht(R, LS, lx + 40 * LS, ly);
  if (im > 0) D_just(R, { x: lx - 70 * LS, y: ly, boy: F_H.boy * LS, f: 1, basEgim: .03 * Math.sin(t * .9) }, { bant: lerp(.3, .62, im), tas: .14, isik: im });
  for (const sg of [-1, 1]) { const a2 = im * 150, x0 = lx + sg * (a2 + 2), x1 = lx + sg * 182; if (Math.abs(x1 - x0) > 4) R.ton(E_P.poly([[x0, ly - 278], [x1, ly - 278], [x1, ly - 50], [x0 + sg * 6 * Math.sin(t * 1.3), ly - 50]]), .54, 1, { kw: 2 }); }
  R.kat(3, .75, .5); F_parapet(R, t, { lx, lf: ly, s: LS, kat: false });   /* parapet ve asılı örtü figürün önünde (üst katman) */
  // iki tribün önde (sol Yeşiller, sağ Maviler): kümeler; flamalar `aynı`da kalkar; `affet`te baş dalgası dıştan locaya doğru (iki yanda ayrı faz)
  const env = af > 0 ? E.out3(clamp(af / .15)) * clamp(1 - (af - .9) / .7) : 0, dalSol = x => env * (.55 + .45 * Math.sin(x * .012 - af * 7)), dalSag = x => env * (.55 + .45 * Math.sin(-x * .012 - af * 7 + 2));   /* `affet`te baş dalgası ilk karede, iki tribünde ayrı fazla locaya doğru */
  [[640, 22, 4], [790, 30, 5], [970, 40, 6]].forEach(([y, sz, kk], j) => { R.kat(kk, .85 + j * .1, .6);
    E_serit(R, { y, x0: -300, x1: 860, s: sz, tohum: 520 + j, t, dagink: true, sopa: .15, dalga: 1.5, dalgaF: dalSol, kol: .4 * env }); E_serit(R, { y, x0: 1070, x1: 2250, s: sz, tohum: 530 + j, t, dagink: true, sopa: .15, dalga: 1.5, dalgaF: dalSag, kol: .4 * env });
    for (let i = 0; i < 2; i++) { const fx = -60 + i * 420 + j * 130, gx = 1220 + i * 420 + j * 110, L = 170 + j * 50, dy = lerp(120, 0, ay); const sal = .28 * env * Math.sin(af * 15 + i + j); E_flama(R, fx, y - sz * 3 + dy, L, lerp(1.0, .32, ay) + sal, 'acik', t, lerp(.5, 1, ay)); E_flama(R, gx, y - sz * 3 + dy, L, -lerp(1.0, .32, ay) - sal, 'koyu', t, lerp(.5, 1, ay)); } });
  /* ses yayı yok (merkez: Wi-Fi simgesi okunuyordu); bağırış kalkan kollar, baş dalgası ve flama sallanmasıyla */
}, { imparatora: [730, 140, 460, 330], ayni: [0, 300, 1920, 400], affet: [0, 480, 1920, 300] },
  [[0, { x: 960, y: 540, z: 1.0 }], [1, { x: 960, y: 515, z: 1.09 }, E.lin]]);

// P053 (218,37; 5,98 sn) yakın → ayrıntı (P053+P054): locanın dolu taş parapeti; hemen arkasında Jüstinyen'in koyu chlamys'i ve yanda yamuk tablionu (baş kadraj dışında, giysi kıpırtısız: bilinçli).
// Arabaların gölgesi parapetten geçer, her geçişte eğik çentikler kazınır: `birbiri`nde ilk 7, `geçiyor`da 14, `cevap`ta 21. 4,51'de çentiğe itme; `ikinci`de 22. çentik tek başına, büyük kazınır
pf('P053', (R, st) => { const t = st.t, lt = t - st.at, c1 = ey(st, 'birbiri', .25, E.lin), c2 = ey(st, 'geciyor', .25, E.lin), c3 = ey(st, 'cevap', .25, E.lin), c4 = ey(st, 'ikinci', .3, E.out3), py = 780;
  R.havuz(900, 200, 1500, { kar: .34, isi: .14, renk: '255,228,186' });
  R.kat(0, .5, 0); R.ton(E_P.rect(-600, -400, 3200, 1400), .5, 1, { kenar: false }); for (let i = 0; i < 4; i++) R.ton(E_P.rect(-600 + i * 700, -400, 40, 1400), .42, 1, { kenar: false });   /* loca içi duvar: açık (koyu baş ve profil seçilsin) */
  R.kat(1, 1, .6); D_just(R, { x: 1400, y: 1180, boy: 1050, f: -1, basEgim: .012 * Math.sin(t * .6) }, { bant: .42, tas: .14, isik: .4 });   /* Neon v1: baş ve profil kadrajda; arenaya bakar, kıpırdamaz (cevap vermiyor duruştan) */
  // parapet (dolu taş): üst kenar py; yüzünde çentik dizisi
  R.kat(2, 1, .7); R.ton(E_P.rect(-600, py, 3200, 900), .5, 1, { kw: 5 }); R.ton(E_P.rect(-600, py, 3200, 26), .64, 1, { kenar: false }); { const r = rng(53); for (let i = 0; i < 14; i++) if (i !== 6) R.cizgi(E_P.poly([[-500 + i * 230 + r() * 40, py + 40], [-480 + i * 230 + r() * 40, py + 300]], false), 1.4, .44, .35); }
  const n = Math.min(21, Math.floor(7 * c1 + 7 * c2 + 7 * c3 + 1e-6)); for (let i = 0; i < n; i++) { const xx = 300 + i * 22 + Math.floor(i / 7) * 26; R.cizgi(E_P.poly([[xx, 960], [xx + 20, 868]], false), 8, .14, .95); }   /* çentik (kalın, eğik; çaprazlayan yok) */
  if (c4 > 0) { const sc = lerp(1.3, 1, c4), x = 300 + 20 * 22 + 2 * 26 + 90, y = 960, h = 150 * sc; R.cizgi(E_P.poly([[x, y], [x + h * .26, y - h]], false), 9 * sc, .14, 1); }
  // arabaların gölgesi parapetten geçer (soldan sağa, ≤ 2 adım döngüsü/sn)
  R.kat(3, 1, 0); for (let i = 0; i < 4; i++) { const u = ((lt + i * 1.5) / 1.5) % 1, xx = lerp(-700, 2400, u); E_dol(R, { l: E_arabaYol(xx, 1190, 150, 1, t * 1.8 + i) }, 'rgb(20,12,6)', .24, 12);   /* gölge alt bantta: çentik bölgesine girmez */   /* yumuşak, kayan gölge */ }
}, { birbiri: [290, 860, 170, 110], geciyor: [470, 860, 170, 110], cevap: [650, 860, 170, 110], ikinci: [862, 840, 86, 130] },
  [[0, { x: 960, y: 540, z: 1.0 }], [.754, { x: 880, y: 630, z: 1.1 }, E.lin], ['@ikinci-0.15', { x: 900, y: 915, z: 2.2 }, E.io2], [1, { x: 900, y: 915, z: 2.26 }, E.lin]]);

// P055 (224,35; 3,21 sn) geniş: loca üstünden iki tribün aynı karede (tepeden değil), arada arena. `nefret`te iki tribünün flamaları birbirinden uzağa yatar;
// `tek`te bütün flamalar aynı açıya döner ve aynı fazla dalgalanır (bayrak kuralı: çizgili ya da örgü desen yok; birlik açı ve ritimle verilir)
pf('P055', (R, st) => { const t = st.t, nf = ey(st, 'nefret', .3, E.out3), tk = ey(st, 'tek', .3, E.out3);
  R.havuz(960, 380, 1500, { kar: .3, isi: .12, renk: '255,228,186' });
  R.kat(0, .3, 0); R.tonGrad(E_P.rect(-800, -600, 3600, 900), .66, .8, -300, 260); E_catilar(R, -800, 2800, 300, 55, { v: .5, h: 40 }); R.sis(.35, '226,214,190');
  // arena (kum) ortada daralan; spina alçak uzun set
  R.kat(1, .6, .3); R.ton(E_P.poly([[700, 330], [1220, 330], [1900, 900], [20, 900]]), .76, 1, { kenar: false }); R.ton(E_P.poly([[930, 380], [990, 380], [1010, 760], [910, 760]]), .56, 1, { kw: 2 }); R.ton(E_P.rect(938, 500, 44, 18), .34, 1, { kw: 2 }); R.ton(E_P.poly([[946, 500], [950, 410], [970, 410], [974, 500]]), .36, 1, { kw: 2 }); R.ton(E_P.poly([[949, 410], [960, 392], [971, 410]]), .42, 1, { kw: 2 });   /* dikilitaş (kalın gövde, küçük piramidyon) */
  // iki tribün: sol ve sağ eğik bloklar; sıra sıra küçük figürler
  R.kat(2, .75, .4); const sol = E_P.poly([[-800, 220], [700, 300], [20, 900], [-800, 900]]), sag = E_P.poly([[2700, 220], [1220, 300], [1900, 900], [2700, 900]]); R.ton(sol, .44, 1, { kw: 3 }); R.ton(sag, .44, 1, { kw: 3 });
  { const fig = []; for (let k = 0; k < 9; k++) { const u = k / 9; for (const F of figurSirasi([[lerp(640, -40, u), lerp(310, 880, u)], [-800, lerp(240, 880, u)]], 9 + k * 1.1, 550 + k, { sik: 2, yj: .5, bas: true, bosluk: .15 })) fig.push(F); for (const F of figurSirasi([[lerp(1280, 1960, u), lerp(310, 880, u)], [2700, lerp(240, 880, u)]], 9 + k * 1.1, 570 + k, { sik: 2, yj: .5, bas: true, bosluk: .15 })) fig.push(F); }
    R.koyu({ l: fig.map(F => F.P) }, { pay: 2, payA: .3 }); }
  // flamalar: tribünlerin ön kenarı boyunca
  R.kat(3, .8, .5); for (let i = 0; i < 6; i++) { const u = (i + .5) / 6, L = 130 + u * 120, faz = tk > .5 ? 0 : i * 1.7, a0 = .15 * Math.sin(i * 2.1);
    E_flama(R, lerp(660, 40, u) - 20, lerp(320, 860, u), L, lerp(lerp(a0, -.75, nf), .3, tk), 'acik', t, 1, { faz, yon: tk > .5 ? 1 : undefined });
    E_flama(R, lerp(1260, 1880, u) + 20, lerp(320, 860, u), L, lerp(lerp(-a0, .75, nf), .3, tk), 'koyu', t, 1, { faz: tk > .5 ? 0 : i * 1.3 + 4, yon: tk > .5 ? 1 : undefined }); }
  // loca parapeti (ön plan, dolu taş)
  R.kat(4, 1.2, .7); R.ton(E_P.rect(-800, 930, 3600, 400), .3, 1, { kw: 5 }); R.ton(E_P.rect(-800, 930, 3600, 22), .46, 1, { kenar: false });
}, { nefret: [0, 200, 700, 660], tek: [1220, 200, 700, 660] },
  [[0, { x: 960, y: 540, z: 1.0 }], [1, { x: 960, y: 518, z: 1.055 }, E.lin]]);

// P056 (227,56; 3,43 sn) orta: tribün kümeleri, iki tondan flamalar iç içe (birlik). `Nika`da kümeler bir kâğıt boyu öne fırlar, açık yaylardan ses halkaları dışa yayılır
// (dikey kalkış yok: kaldırma yalnız ölüm); ekran yazısı NİKA!. `yen`de ikinci ses halkası dalgası arka sıradan geçer
pf('P056', (R, st) => { const t = st.t, N = E_(st, 'nika'), nk = ey(st, 'nika', .3, E.out3), yn = t - E_(st, 'yen');
  R.havuz(960, 420, 1400, { kar: .34, isi: .14, renk: '255,224,180' }); R.kenarIsik({ katlar: [2, 3, 4], d: 3, r: 1400, a: .5, x: 960, y: 100 });
  R.kat(0, .4, 0); R.ton(E_P.rect(-800, -600, 3600, 2200), .44, 1, { kenar: false }); for (let k = 0; k < 9; k++) R.ton(E_P.rect(-800, 80 + k * 56, 3600, 6), .36, 1, { kenar: false });
  { const fig = []; for (let k = 0; k < 7; k++) for (const F of figurSirasi([[-700, 120 + k * 56], [2700, 120 + k * 56]], 10 + k * .6, 600 + k, { sik: 2, yj: .4, bas: true, bosluk: .15 })) fig.push(F); for (const F of fig) R.ton(F.P, .32, 1, { kenar: false }); } R.sis(.2, '220,206,180');
  const yj = yn > 0 ? E.out3(clamp(yn / .2)) * (1 - .4 * clamp((yn - .3) / .5)) : 0; [[580, 24, 2], [760, 32, 3], [960, 42, 4]].forEach(([y, sz, kk], j) => { R.kat(kk, .9 + j * .1, .6); const dy = nk * (30 + j * 22) + (j === 0 ? 60 * yj : 0);   /* `yen`de arka sıra ikinci kez öne */
    const nE = t > N ? Math.exp(-(t - N) * 1.5) : 0, sal = .3 * Math.max(nE, j === 0 ? yj * .8 : 0) * Math.sin((t - N) * 15 + j); for (let i2 = 0; i2 < 4; i2++) E_flama(R, 60 + i2 * 520 + j * 190, y - sz * 3 + dy, 190 + j * 40, ((i2 + j) % 2 ? .3 : -.3) + sal, (i2 + j) % 2 ? 'acik' : 'koyu', t, 1);
    E_serit(R, { y: y + dy, x0: -300, x1: 2250, s: sz * (1 + .05 * nk), tohum: 560 + j, t, dagink: true, sopa: .2, dalga: .6 * nk, kol: Math.max(.38 * nk * (.5 + .5 * nE), j === 0 ? .5 * yj : 0) }); });
  /* ses yayı yok (merkez): `Nika`da kollar kalkar, flamalar sallanır; `yen`de arka sıra yeniden öne ve kollar */
}, { nika: [0, 400, 1920, 640], yen: [0, 400, 1920, 220] },
  [[0, { x: 960, y: 560, z: 1.02 }], [1, { x: 960, y: 558, z: 1.08 }, E.lin]],
  { ust: (ctx, st) => { const N = E_(st, 'nika'); if (st.t < N) return; const u = clamp((st.t - N) / .18); ctx.save(); ctx.translate(960, 200); ctx.scale(lerp(1.25, 1, E.out2(u)), lerp(1.25, 1, E.out2(u))); etiket(ctx, 'Nika!', 0, 0, u, { px: 180, align: 'center', golge: 'rgba(0,0,0,.65)', ls: 10 }); ctx.restore(); } });

// P057 (230,99; 6,86 sn) geniş → orta (P057+P058): gece şehir; soldan sağa sarayın tunç kapısı, senato, ahşap çatılı eski bazilika (kubbesiz, haçsız). Ufuk ateş ışığı; önde kalabalık:
// orta kademe baştan saraya doğru eğik (sabit), meşaleler yatık. `kalabalık`ta taşlar yay çizerek kapıya uçar; `tunç`ta saray kapısının ardında yangın başlar, pencerelerden yalar;
// 2,72'de bazilika cephesine kayma; `binasını`nda senatonun ardında yangın yükselir; `eski`de etiket ESKİ AYASOFYA; 4,8 sn'de (Ayasofya'yı, seyreltildi) bazilikanın pencerelerinden alev taşar
const E_GECE = { zy: 760, sx0: 840, sx1: 1440, bx0: 1640, bx1: 2720 };
pf('P057', (R, st) => { const t = st.t, lt = t - st.at, K = E_(st, 'kalabalik'), tc = ey(st, 'tunc', .6, E.out3), bn = ey(st, 'binasini', .6, E.out3), ay = ey(st, 'ayasofya', .5, E.out3), { zy, sx0, sx1, bx0, bx1 } = E_GECE;
  R.palet('gece'); R.havuz(1300, 560, 2000, { kar: .3, isi: .16, renk: '255,170,90' });
  R.kat(0, .2, 0); R.tonGrad(E_P.rect(-1000, -700, 4800, 1600), .08, .22, -200, zy); R.ates(E_P.rect(-1000, zy - 330, 4800, 330), .25, { kutu: [-1000, zy - 330, 4800, 330], a: .22 });
  R.kat(1, .45, 0); E_catilar(R, -1000, 3800, zy - 120, 57, { koyu: true, h: 50 });
  // yangınlar binaların ARKASINDA
  R.kat(2, .75, 0); E_yangin(R, 40, 620, 330, 240 * (tc > 0 ? .45 + .55 * tc : 0), t, 571, clamp(tc * 4)); E_yangin(R, sx0 + 40, sx1 - 40, 400, 220 * bn, t, 572, bn); E_yangin(R, bx0 + 120, bx1 - 60, 330, 200 * ay, t, 574, ay); E_yangin(R, 2800, 3500, zy - 200, 130, t, 573, .8);   /* gece: iki sıcak tonlu yuvarlak dilli alev; bazilikada çatının ardından (pencerede tek tek alev mum sırası okunuyordu) */
  R.kat(3, .75, .5); const kutle = [];
  kutle.push(E_P.P(q => { q.rect(-40, 300, 700, zy - 300 + 40); q.rect(-60, 280, 740, 26); }));   // saray kapı yapısı (düz damlı, korkuluksuz)
  kutle.push(E_P.P(q => { q.rect(sx0, 400, sx1 - sx0, zy - 400 + 40); q.moveTo(sx0 - 30, 400); q.lineTo((sx0 + sx1) / 2, 320); q.lineTo(sx1 + 30, 400); q.closePath(); }));   // senato (alınlıklı, haçsız)
  kutle.push(E_P.P(q => { q.rect(bx0, 500, bx1 - bx0, zy - 500 + 40); q.moveTo(bx0 + 60, 500); q.lineTo(bx0 + 60, 360); q.lineTo(bx0 + 140, 300); q.lineTo(bx1 - 100, 300); q.lineTo(bx1 - 20, 360); q.lineTo(bx1 - 20, 500); q.closePath(); }));   // bazilika: yan neflerle alçak gövde + yüksek orta nef, ahşap beşik çatı (kubbe ve haç yok)
  R.koyu({ l: kutle }, { pay: 3, payA: .35 });
  R.ton(E_kemer(220, zy + 20, 200, 470), .2, 1, { kw: 3 }); D_ust(R, E_kemer(234, zy + 20, 172, 484), 'rgb(58,44,30)'); for (let i = 0; i < 3; i++) D_ust(R, E_P.ell(320, 560 + i * 60, 5, 5), 'rgb(110,86,56)');   // tunç kapı (tek kanat yüzü, kemerli)
  for (let i = 0; i < 4; i++) { const wx = 40 + i * 160; if (i !== 1 && i !== 2) okre(R, E_kemer(wx, 420, 40, 340), .3 + .7 * clamp(tc * 3) * (.7 + .3 * Math.sin(t * 5 + i))); }
  for (let i = 0; i < 5; i++) R.ton(E_P.rect(sx0 + 40 + i * 120, 420, 30, zy - 420), .18, 1, { kenar: false });   // senato sütunları (siluet içi kesik)
  for (let i = 0; i < 9; i++) okre(R, E_kemer(bx0 + 120 + i * 100, 470, 38, 360), .25 + .75 * ay * (.7 + .3 * Math.sin(t * 6 + i)));   // orta nef pencereleri
  for (let i = 0; i < 9; i++) R.cizgi(E_P.poly([[bx0 + 150 + i * 100, 300], [bx0 + 110 + i * 100, 360]], false), 3, .3, .6);   // ahşap çatı makasları (eğik, kesişmez)
  /* saray pencereleri yalnız ateş ışığıyla (okre) yanar */
  R.kat(3, .75, .5); R.ton(E_P.rect(-1000, zy + 30, 4800, 600), .14, 1, { kenar: false });
  // taşlar: kalabalıktan kapıya yay
  R.kat(4, .9, 0); for (let i = 0; i < 22; i++) { const u = clamp((t - K - (i % 4) * .03) / .7); if (u <= 0 || u >= 1) continue; const x0 = 400 + i * 26, y0 = 700, x1 = 280 + (i % 12) * 14, y1 = 560 + (i % 5) * 24; R.ton(E_P.ell(lerp(x0, x1, u), lerp(y0, y1, u) - Math.sin(u * Math.PI) * 220, 32, 27), .66, 1, { kw: 3 }); }   /* taşlar ateş ışığı almış açık kâğıt (gecede görünsün) */
  // kalabalık: orta kademe saraya doğru eğik (sabit), meşaleler yatık, başlar farklı yönlerde
  R.kat(5, .95, .6); E_serit(R, { y: 900, x0: -800, x1: 3400, s: 20, tohum: 574, t, mesale: .2, sopa: .2, egim: -.18, dagink: true });
  R.kat(6, 1.1, .7); E_serit(R, { y: 1060, x0: -800, x1: 3400, s: 34, tohum: 575, t, mesale: .12, sopa: .25, dagink: true });
}, { kalabalik: [380, 470, 600, 300], tunc: [0, 120, 700, 460], binasini: [860, 140, 560, 280], ayasofya: [[1720, 310, 960, 200], '4.8'] },
  [[0, { x: 900, y: 560, z: 1.0 }], ['@tunc+0.25', { x: 830, y: 540, z: 1.05 }, E.lin], ['@binasini-0.55', { x: 1786, y: 560, z: 1.325 }, E.io2], ['@binasini', { x: 1790, y: 560, z: 1.327 }, E.lin], [1, { x: 1890, y: 560, z: 1.38 }, E.lin]],
  { ust: (ctx, st) => { const a0 = clamp(1 - (st.t - st.at) / .7); if (a0 > 0) { ctx.save(); ctx.translate(960, 200); etiket(ctx, 'Nika!', 0, 0, a0, { px: 180, align: 'center', golge: 'rgba(0,0,0,.65)', ls: 10 }); ctx.restore(); }   /* merkez: NİKA! P057'ye 0,7 sn taşar, gece şehrin üstünde söner (P056 ile aynı konum ve biçim; çatıların üstünde) */
    const F = FILMI.P057, e0 = F.bas + F.capa.find(c => katla(c[0]) === 'eski')[1], a = clamp((st.t - e0) / .2) * clamp((e0 + 2.4 - st.t) / .25); etiket(ctx, 'Eski Ayasofya', 1280, 150, a, { px: 72, align: 'center', golge: 'rgba(0,0,0,.7)' }); } });

// P059 (237,85; 3,56 sn) ayrıntı: gündüz; açık kül-kâğıt zemin, koyu kömürleşmiş kirişler (yatık, birbirine paralel, dik açıyla kesişmez); ince duman yükseliyor.
// `kömürleşmiş`te son eğik kiriş kırılıp ötekilerin yanına paralel oturur, duman kalınlaşır; `yıkıntı`da kamera geri çekilir, yıkıntının tamamı görünür (kamera eylemi)
pf('P059', (R, st) => { const t = st.t, km = ey(st, 'komurlesmis', .45, E.out2), kd = clamp((t - E_(st, 'komurlesmis')) / 1.2);
  R.havuz(1000, 300, 1500, { kar: .26, isi: .1, renk: '255,236,210' });
  R.kat(0, .5, 0); R.tonGrad(E_P.rect(-1000, -800, 3800, 2600), .76, .68, -200, 1200); { const r = rng(59); for (let i = 0; i < 40; i++) R.ton(E_P.ell(-700 + r() * 3300, -200 + r() * 1500, 30 + r() * 90, 10 + r() * 24, -.2), .6 + r() * .1, .5, { kenar: false }); }   // kül lekeleri
  // alçak kırık duvar parçaları (eni boyundan geniş, tepesi kırık ve eğik)
  R.kat(1, .8, .5); for (const [x, y, w, h] of [[-500, 620, 620, 200], [1700, 560, 760, 170]]) R.ton(E_P.poly([[x, y + h], [x, y + h * .3], [x + w * .3, y + h * .1], [x + w * .55, y + h * .45], [x + w * .8, y], [x + w, y + h * .35], [x + w, y + h]]), .4, 1, { kw: 3 });
  // devrik yarım kemer (taş; derz çizgileri yalnız bandın içinde, ışınsal), külün içine gömülü
  R.kat(1, .8, .5); { const cx = 1520, cy = 1010, a0 = Math.PI * 1.02, a1 = Math.PI * 1.5, ro = 250, ri = 180; R.ton(E_P.P(q => { q.arc(cx, cy, ro, a0, a1); q.arc(cx, cy, ri, a1, a0, true); q.closePath(); }), .46, 1, { kw: 3 });
    for (let k = 1; k < 6; k++) { const an = lerp(a0, a1, k / 6); R.cizgi(E_P.poly([[cx + Math.cos(an) * ri, cy + Math.sin(an) * ri], [cx + Math.cos(an) * ro, cy + Math.sin(an) * ro]], false), 3, .3, .8); } }
  // kömürleşmiş kalaslar: hepsi aynı açıda (−0,22 rad), paralel; uçları kırık (yırtık), boyunca açık lif kesikleri (ahşap okunsun)
  R.kat(2, 1, .7); const ka = -.22, kal = (x, y, L, w, a = ka, tohum = 1) => { const r = rng(tohum), c = Math.cos(a), sn = Math.sin(a), Q = (u, v) => [x + c * u - sn * v, y + sn * u + c * v], j = () => (r() - .5) * w * .7;
      return E_P.poly([Q(j(), 0), Q(L * .4, -w * .04), Q(L + j(), 0), Q(L - w * .35 + j(), w * .3), Q(L + w * .25 + j(), w * .55), Q(L - w * .3, w * .8), Q(L + j() * .5, w), Q(L * .55, w * 1.04), Q(j(), w), Q(w * .35, w * .7), Q(-w * .3, w * .45), Q(w * .3, w * .2)]); },
    lif = (x, y, L, w, a = ka) => { const c = Math.cos(a), sn = Math.sin(a), Q = (u, v) => [x + c * u - sn * v, y + sn * u + c * v]; for (const [u0, u1, v] of [[.08, .55, .32], [.3, .9, .62], [.15, .4, .8]]) R.ic(E_P.poly([Q(L * u0, w * v), Q(L * u1, w * v)], false), 2.2); };
  const KS = [[200, 860, 900, 48], [380, 760, 760, 40], [560, 960, 980, 54], [-300, 1040, 700, 44], [1150, 860, 600, 42], [860, 1070, 760, 50]];
  const sa = lerp(-.95, ka, km), SK = [800, 690 - 60 * (1 - km), 620, 44, sa]; R.koyu({ l: [...KS.map(([x, y, L, w], i) => kal(x, y, L, w, ka, 590 + i)), kal(SK[0], SK[1], SK[2], SK[3], SK[4], 599)] }, { pay: 3, payA: .5 });
  KS.forEach(([x, y, L, w]) => lif(x, y, L, w)); lif(SK[0], SK[1], SK[2], SK[3], SK[4]);
  // kül yığınları (alçak, yumuşak)
  { const r = rng(593); for (let i = 0; i < 7; i++) { const x = -200 + r() * 2000, y = 900 + r() * 260, w = 120 + r() * 160; R.ton(E_P.P(q => { q.moveTo(x - w, y); q.quadraticCurveTo(x, y - w * .38, x + w, y); q.closePath(); }), .7 + r() * .08, .9, { kenar: false }); } }
  R.kat(3, 1, 0); E_toz(R, 1100, 760, 700, 200, km > 0 ? .7 * (1 - kd) : 0, kd, t, 59, .78);
  R.kat(4, .9, 0); E_duman(R, 700, 760, .9, t, .7 + .5 * km * (1 - kd * .5), 591); E_duman(R, 1400, 820, 1.1, t, .6 + .4 * km, 592);
}, { komurlesmis: [800, 520, 700, 360], yikinti: [[0, 0, 1920, 1080], '1.96'] },
  [[0, { x: 1060, y: 820, z: 1.7 }], ['@yikinti', { x: 1046, y: 795, z: 1.76 }, E.lin], ['@yikinti+0.5', { x: 980, y: 640, z: 1.08 }, E.out2], [1, { x: 970, y: 630, z: 1.04 }, E.lin]]);

// ── salon (P060, P062: aynı dünya): BİZANS oda; arka duvarda kemerli açık kapı (düz lentolu kasa yok), ardında aydınlık sokak ve kalabalık ──
const E_SALON = { kx: 1330, kw: 300, ku: 300, zy: 960, mx: [480, 820, 1160], boy: 420 };
function E_salon(R, t, o = {}) { const { kx, kw, ku, zy } = E_SALON;
  R.kat(0, .7, 0); BIZANS.oda(R, t, { zy, tohum: 60 });
  const kap = E_kemer(kx, zy, kw, ku); R.ton(E_kemer(kx - 26, zy, kw + 52, ku - 26), .34, 1, { kw: 3 }); R.ton(kap, .84, 1, { kw: 3 });   /* kemerli kasa (düz lento yok) */
  R.kat(1, .7, .4); R.klipYol(kap); R.ton(E_P.rect(kx - 200, zy - 120, kw + 400, 200), .7, 1, { kenar: false }); E_catilar(R, kx - 200, kx + kw + 200, zy - 260, 61, { v: .62, h: 40 });
  E_serit(R, { y: zy - 40 + (o.ileri || 0) * 30, x0: kx - 260, x1: kx + kw + 260, s: 18 + (o.ileri || 0) * 4, tohum: 610, t, sopa: .2, dagink: true, dalga: .3 });
  if ((o.sik || 0) > 0) E_serit(R, { y: zy - 10, x0: kx - 260, x1: kx + kw + 260, s: 24, tohum: 611, t, sopa: .25, dx: lerp(-500, 0, E.out2(o.sik)), dalga: .4 });
  R.klipBitir(); R.cizgi(kap, 10, .32, 1); }
// memur: koyu tunik ve chlamys; omuzdan inen geniş görev kuşağı (orta ton, çapraz; başka çizgiyle kesişmez). v kuşağın ışığı
function E_memur(R, o, v = .4) { const k = D_kisi(R, { cins: 'e', yas: .62, donem: '532', ...o }), S = k.boy, f = o.f || 1, [ox, oy] = k.omuz, w = S * (o.genis ? .03 : .02);
  const a0 = [ox - f * S * .07, oy + S * .01], a1 = [o.x + f * S * .07, o.y - S * .47], n = [-(a1[1] - a0[1]), a1[0] - a0[0]], nl = Math.hypot(...n), nx = n[0] / nl * w, ny = n[1] / nl * w;
  D_ust(R, E_P.poly([[a0[0] + nx, a0[1] + ny], [a1[0] + nx, a1[1] + ny], [a1[0] - nx, a1[1] - ny], [a0[0] - nx, a0[1] - ny]]), R.renk(v)); return k; }

// P060 (241,41; 5,49 sn) orta → yakın (P060+P061): salonda önde ayakta üç memur, açık kapının ardında kalabalık. `üç`te üç memur koyudan ışığa çıkar;
// 1,35 sn'de (gitmesini, seyreltildi) kapının dışındaki küme bir kâğıt boyu öne yürür; 2,58'de ortadakinin (vali) göğüs hizasına itme (baş kadraj dışında);
// `idamı`nda yen ağızları arasındaki hüküm kâğıdı (P046'nın) koyudan açığa çıkar, mühür okunur; `valisi`nde geniş görev kuşağı ışık alır
pf('P060', (R, st) => { const t = st.t, uc = ey(st, 'uc', .4, E.out3), ki = ey(st, 'kapi', .5, E.out3), id = ey(st, 'idami', .25, E.out3), va = ey(st, 'valisi', .25, E.out3), { mx, boy, zy } = E_SALON;
  R.havuz(960, 560, lerp(500, 1200, uc), { kar: lerp(.75, .42, uc), isi: .16, renk: '255,224,176' }); R.kenarIsik({ katlar: [3], d: 3, r: 1200, a: .2 + .6 * uc, x: 960, y: 300 });
  E_salon(R, t, { ileri: ki });
  R.kat(3, 1, .8); mx.forEach((x, i) => { const k = E_memur(R, { x, y: zy, boy: boy + (i === 1 ? 10 : 0), f: i === 0 ? 1 : i === 2 ? -1 : 1, basEgim: .02 * Math.sin(t * .8 + i), genis: i === 1 }, lerp(.22, .42, uc) + (i === 1 ? .52 * va : 0));
    if (i === 1) { const S = k.boy, cx = x + S * .02, cy = zy - S * .55; R.kat(4, 1, .6); const sc = 1; R.ton(E_P.rect(cx - S * .07, cy - S * .06, S * .14, S * .1), lerp(.22, .9, id), 1, { kw: 2 }); R.kat(4, 1, .6);
      BSET.belge(R, cx - S * .06, cy - S * .055, S * .12, S * .07, { a: .5 * id, lh: S * .018, tohum: 46 }); if (id > 0) { R.koyu(E_P.ell(cx + S * .02, cy + S * .02, S * .011, S * .01), { pay: 1, payA: .3, renk: 'rgb(46,30,24)' }); }
      R.koyu({ l: [E_P.ell(cx - S * .085, cy - S * .005, S * .022, S * .04, .3), E_P.ell(cx + S * .085, cy - S * .005, S * .022, S * .04, -.3)] }, { pay: 1.5, payA: .4 }); R.kat(3, 1, .8); } });   // yen ağızları arasında kâğıt (el yok)
}, { uc: [300, 500, 1050, 480], kapi: [[1300, 560, 360, 420], '1.6'], idami: [795, 700, 70, 50], valisi: [760, 600, 120, 170] },
  [[0, { x: 960, y: 600, z: 1.0 }], ['@kapi+0.1', { x: 960, y: 604, z: 1.03 }, E.lin], ['@idami-0.8', { x: 826, y: 772, z: 3.0 }, E.io2], ['@idami', { x: 826, y: 772, z: 3.01 }, E.lin], [1, { x: 826, y: 760, z: 3.12 }, E.lin]]);

// P062 (246,9; 3,74 sn) geniş: aynı salon geriden; `görevden`de üç memur yana kayarak kadrajdan çıkar (kâğıt kayar; ölüm değil, iz yok), salon boş kalır;
// `Yetmiyor`da kapının dışındaki kalabalık sıklaşır
pf('P062', (R, st) => { const t = st.t, gv = ey(st, 'gorevden', .7, E.lin), yt = ey(st, 'yetmiyor', .8, E.out2), { mx, boy, zy } = E_SALON;
  R.havuz(960, 560, 1200, { kar: .42, isi: .14, renk: '255,224,176' }); R.kenarIsik({ katlar: [3], d: 3, r: 1200, a: .6, x: 960, y: 300 });
  E_salon(R, t, { ileri: 1, sik: yt });
  R.kat(3, 1, .8); mx.forEach((x, i) => { const u = clamp(gv * 1.25 - i * .12); E_memur(R, { x: x - 1900 * E.out2(u), y: zy, boy: boy + (i === 1 ? 10 : 0), f: -1, basEgim: .02 * Math.sin(t * .8 + i), genis: i === 1 }, .42); });
}, { gorevden: [200, 500, 1200, 480], yetmiyor: [1240, 560, 480, 400] },
  [[0, { x: 960, y: 560, z: .9 }], [1, { x: 960, y: 552, z: .86 }, E.lin]]);

// P063 (250,64; 4,29 sn) orta: şehir içi yol (kent kapısı değil); iki yanda koyu ev cepheleri, sokak kemeri. Belisarius yürüyor (E_belisarius: tüylü miğfer, omuz askısı, kısa kabza); toz arkasında.
// `dönmüş`te kemerin altından geçer (kemerin gölgesi üstünden kayar); `general`de arkasında adamlarının eğik mızrak uçları kemerin altından çıkar;
// 2,8 sn'de (Belisarius, seyreltildi) güneşli şeride adım atar: siluet ve miğfer karanlıktan ışığa, sorguç rüzgârla açılır (ad anında imza; etiket yok)
const E_P63 = { x0: 360, v: 255, zy: 900, kx: 500, kw: 400 };
pf('P063', (R, st) => { const t = st.t, lt = t - st.at, ge = ey(st, 'general', .3, E.out3), im = ey(st, 'imza', .25, E.out3), dp = ey(st, 'donmus', .25, E.out3), Dd = t - E_(st, 'donmus'), { x0, v, zy, kx, kw } = E_P63, bx = x0 + v * lt;
  R.havuz(lerp(1500, 1500, 1), 420, 1100, { kar: .5, isi: .1 + .14 * im, renk: '255,226,180' }); R.kenarIsik({ katlar: [4], d: 3, r: 1100, a: .15 + .75 * im, x: 1900, y: 200 });
  R.kat(0, .3, 0); R.tonGrad(E_P.rect(-1200, -800, 4600, 2000), .6, .76, -300, 300);
  // ev cepheleri (koyu), pencereler
  R.kat(1, .7, .4); { const r = rng(63); let x = -700; while (x < 3000) { const w = 260 + r() * 200, h = 420 + r() * 200; R.ton(E_P.P(q => { q.rect(x, zy - h, w, h + 40); q.moveTo(x - 20, zy - h); q.lineTo(x + w / 2, zy - h - 70); q.lineTo(x + w + 20, zy - h); q.closePath(); }), .26 + r() * .06, 1, { kw: 3 }); for (let i = 0; i < 2; i++) R.ton(E_kemer(x + 50 + i * (w - 140), zy - h + 90, 40, zy - h + 60), .14, 1, { kenar: false }); x += w + 10; } }
  // güneşli şerit (kemerden sonra): zemin açık
  R.ton(E_P.rect(-800, zy, 3800, 500), .42, 1, { kenar: false }); E_dol(R, E_P.poly([[1060, zy], [3000, zy], [3000, zy + 400], [990, zy + 400]]), 'rgba(255,232,190,.35)', 1, 0);
  // kemerin içi: ötedeki güneşli sokak (bir ton açık; sorguç kemerle kaynaşmasın: Neon v1)
  R.ton(E_kemer(kx, zy + 20, kw, 390), .58, 1, { kenar: false }); R.sis(.1, '226,214,190');
  // sokak kemeri (kalın ayaklar + yuvarlak kemer; düz lentolu değil)
  R.kat(2, .9, .5); R.ton(E_P.P(q => { q.moveTo(kx - 90, zy + 20); q.lineTo(kx - 90, 300); q.lineTo(kx + kw + 90, 300); q.lineTo(kx + kw + 90, zy + 20); q.lineTo(kx + kw, zy + 20); q.lineTo(kx + kw, 300 + kw / 2 + 90); q.arc(kx + kw / 2, 300 + kw / 2 + 90, kw / 2, 0, Math.PI, true); q.lineTo(kx, zy + 20); q.closePath(); }), .34, 1, { kw: 4 });
  // adamları: kemerin altından eğik mızrak uçları çıkar
  R.kat(3, .95, .5); if (ge > 0) for (let i = 0; i < 6; i++) { const mx = kx + 30 + i * 50 + ge * 60, L = 380 + (i % 3) * 40; E_mizrak(R, mx, zy + 40, L * clamp(ge * 1.2 - i * .04), .38 + (i % 2) * .08, { w: 4.5 }); }
  // Belisarius
  R.kat(4, 1, .8); const go = 1, k = E_belisarius(R, { x: bx, y: zy + 30, boy: 560, f: 1, poz: 'yuru', faz: (bx - x0) / 380, go, isik: .25 + .75 * im, tuy: .3 + .7 * im, t });
  // kemerin gölgesi (kemer altından geçerken üstünden kayar)
  R.kat(5, 1, 0); E_dol(R, E_P.poly([[kx - 90, 300], [kx + kw + 90, 300], [kx + kw + 150, zy + 60], [kx - 30, zy + 60]]), 'rgb(18,12,8)', .3, 14);   /* kemerin gölgesi sokağa düşer (yalnız kemerin altı) */
  R.kat(6, 1.1, 0); HIPO.kumTozu(R, t * .6, zy - 60, zy + 80, .35); if (dp > 0) { const dx0 = x0 + v * (E_(st, 'donmus') - st.at); E_toz(R, dx0 - 140, zy + 40, 420, 180, .85 * (1 - clamp((Dd - .4) / 1.2)), dp, t, 631, .8); }   /* `dönmüş`te kemerin altında arkasından yol tozu kabarır */
}, { donmus: [470, 800, 260, 200], general: [480, 420, 330, 460], imza: [[990, 330, 170, 150], '2.8'] },
  [[0, { x: 460, y: 556, z: 1.0 }], [1, { x: 1554, y: 548, z: 1.06 }, E.lin]]);

// P064 (254,93; 3,35 sn) geniş: meydan; SAĞDA kalabalık kümesi, SOLDA Belisarius'un adamlarının şeridi (eğik mızrak kesikleri). Yön P063'le aynı (soldan sağa; Neon: terslenmişti).
// `saldırıyor`da iki küme çarpışır: şeritler üst üste kayar (beden düşmez); `Öfke`de kalabalık kümesi büyür, arkada ateş ışığı yükselir
pf('P064', (R, st) => { const t = st.t, sl = ey(st, 'saldiriyor', .35, E.out3), of = ey(st, 'ofke', .4, E.out3), zy = 820;
  R.havuz(1220, 400, 1600, { kar: .36, isi: .14 + .1 * of, renk: '255,190,120' });
  R.kat(0, .2, 0); R.tonGrad(E_P.rect(-800, -600, 3600, 1600), .34, .54, -200, zy); R.ates(E_P.rect(-800, zy - 420, 3600, 420), .3, { kutu: [-800, zy - 420, 3600, 420], a: .1 + .3 * of });
  R.kat(1, .4, 0); E_catilar(R, -800, 2800, zy - 140, 64, { koyu: true, h: 80 }); E_yangin(R, 1020, 1820, zy - 220, 200 * of, t, 641, of);
  R.kat(2, .6, .3); R.ton(E_P.rect(-800, zy - 10, 3600, 900), .5, 1, { kenar: false });
  R.kat(3, .85, .5); if (of > 0) E_serit(R, { y: zy + 10, x0: 1020, x1: 2420, s: 17, tohum: 642, t, sopa: .3, dagink: true, dx: lerp(300, 0, of), dalga: .5 });
  R.kat(4, .95, .6); E_serit(R, { y: zy + 80, x0: 1060, x1: 2420, s: 22, tohum: 643, t, sopa: .35, mesale: .1, dagink: true, dx: -160 * sl, dalga: .4 });
  // asker şeridi: soldan sağa kayar; mızraklar eğik, birbirine paralel (kesişmez)
  R.kat(5, 1, .6); { const dx = 260 * sl; E_serit(R, { y: zy + 100, x0: -380, x1: 860, s: 22, tohum: 644, t, dx, egim: -.12 }); for (let i = 0; i < 12; i++) E_mizrak(R, 840 - i * 100 + dx - (i % 2) * 30, zy + 40, 300, .42 + (i % 3) * .04, { w: 3 });
    R.kat(6, 1, .7); E_belisarius(R, { x: 890 + dx * 1.15, y: zy + 240, boy: 270, f: 1, poz: 'yuru', faz: t * 1.6, go: 1, isik: .85, tuy: 1, t }); }   /* Belisarius en önde, P063'teki gibi sağa yürür */
}, { saldiriyor: [740, 700, 400, 260], ofke: [1020, 350, 800, 300] },
  [[0, { x: 960, y: 540, z: 1.0 }], [1, { x: 1070, y: 530, z: 1.05 }, E.lin]]);

// P065 (258,28; 6,27 sn) orta → yakın: alacakaranlık sokak; kalabalık kümesi sağa yürüyor (baş dalgası, eğik sopalar, yatık meşaleler). `kendine`de başlar farklı yönlere döner;
// `arıyor`da küme bir evin önünde durur; kamera evin penceresine iter; `evini`de kapalı kepengin (tek kanat, dikey tahtalı) ardından iki tonlu yuvarlak alev dili dışarı yalar
const E_P65 = { zy: 900, hx: 1700, wx: 1820, wy: 420, ww: 120 };
pf('P065', (R, st) => { const t = st.t, lt = t - st.at, kd = ey(st, 'kendine', .15, E.lin), A = E_(st, 'ariyor') - st.at, ev = ey(st, 'evini', .4, E.out3), { zy, hx, wx, wy, ww } = E_P65;
  const yol = 260 * Math.min(lt, .45) + 260 * .15 * E.out2(clamp((lt - .45) / .3)) + 120 * E.out3(clamp((lt - A) / .3));   /* yürür, `kendine`den önce durur; `arıyor`da eve doğru bir adım atılır */
  R.havuz(wx + ww / 2, wy + 100, 1300, { kar: .48, isi: .12 + .2 * ev, renk: '255,180,110' }); R.kenarIsik({ katlar: [4, 5], d: 3, r: 1200, a: .5, x: 2400, y: 300 });
  R.kat(0, .2, 0); R.tonGrad(E_P.rect(-800, -600, 3800, 1600), .24, .44, -300, zy); R.ates(E_P.rect(-800, zy - 380, 3800, 380), .3, { kutu: [-800, zy - 380, 3800, 380], a: .14 });
  R.kat(1, .45, 0); E_catilar(R, -800, 3200, zy - 260, 65, { koyu: true, h: 70 });
  // ev cepheleri; sağdaki ev: kemerli pencere + kapalı kepenk
  R.kat(2, .9, .5); { const r = rng(65); let x = -800; while (x < hx - 10) { const w = 300 + r() * 160, h = 460 + r() * 140; R.ton(E_P.rect(x, zy - h, w, h + 40), .3 + r() * .05, 1, { kw: 3 }); R.ton(E_kemer(x + w / 2 - 25, zy - h + 170, 50, zy - h + 90), .16, 1, { kenar: false }); x += w - 6; } }
  R.ton(E_P.P(q => { q.rect(hx, zy - 640, 700, 680); q.moveTo(hx - 30, zy - 640); q.lineTo(hx + 350, zy - 720); q.lineTo(hx + 730, zy - 640); q.closePath(); }), .36, 1, { kw: 3 });
  const pen = E_kemer(wx, wy + 200, ww, wy); R.ton(pen, .12, 1, { kw: 2 }); if (ev > 0) { okre(R, E_P.rect(wx - 2, wy - 4, ww + 4, 12), ev); okre(R, E_P.rect(wx - 6, wy, 10, 200), ev * .8); okre(R, E_P.rect(wx + ww - 4, wy, 10, 200), ev * .8); }
  R.ton(E_P.rect(wx + 8, wy + ww / 2 - 10, ww - 16, 200 - ww / 2 + 6), .4, 1, { kw: 2 }); for (let i = 1; i < 4; i++) R.cizgi(E_P.poly([[wx + 8 + i * (ww - 16) / 4, wy + ww / 2], [wx + 8 + i * (ww - 16) / 4, wy + 196]], false), 2, .3, .7);   // kepenk: tek kanat, yalnız dikey tahta
  R.cizgi(pen, 8, .26, 1);
  if (ev > 0) { R.kat(3, .9, 0); E_yangin(R, wx - 20, wx + ww + 20, wy + 40, 190 * ev, t, 651, ev); }   /* kepengin üstünden ve kenarlarından yuvarlak dilli alev */
  R.ton(E_P.rect(-800, zy, 3800, 500), .3, 1, { kenar: false });
  // kalabalık: sağa yürür, `arıyor`da evin önünde durur; `kendine`de başlar farklı yönlere
  R.kat(4, .95, .6); const de = kd > 0 ? 1.4 * (1 - .6 * clamp((t - E_(st, 'kendine') - .4) / .8)) : 0; E_serit(R, { y: zy + 40, x0: -900, x1: 1000, s: 24, tohum: 651, t, sopa: .5, mesale: .35, dagink: true, dx: yol, dalga: .2 + de, don: kd });   /* `kendine`de başlar ve meşaleler öbür yana döner, başlar arayışla kalkar iner */
  R.kat(5, 1.05, .7); E_serit(R, { y: zy + 170, x0: -1100, x1: 800, s: 32, tohum: 652, t, sopa: .5, mesale: .3, dagink: true, dx: yol * 1.05, dalga: .2 + de, don: kd });
}, { kendine: [450, 760, 800, 260], ariyor: [1000, 760, 500, 260], evini: [1780, 240, 240, 300] },
  [[0, { x: 700, y: 700, z: 1.12 }], ['@kendine-0.9', { x: 930, y: 700, z: 1.12 }, E.io2], ['@ariyor', { x: 934, y: 700, z: 1.125 }, E.lin], ['@ariyor+0.15', { x: 936, y: 700, z: 1.126 }, E.lin], ['@evini-0.5', { x: 1880, y: 520, z: 2.4 }, E.io2], ['@evini', { x: 1880, y: 520, z: 2.41 }, E.lin], [1, { x: 1880, y: 516, z: 2.5 }, E.lin]]);
