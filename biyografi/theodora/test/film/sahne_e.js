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
  const r = rng(o.tohum || 1), rd = rng((o.tohum || 1) + 4441), s = o.s || 18, x1 = o.x1 ?? 2120, t = o.t || 0, dx = o.dx || 0, parcalar = [], mesaleler = [];
  let x = o.x0 ?? -200, egm = 0, yaB = 0; const yol = { addPath: p => { if (!egm) { parcalar.push(p); return; } const q = new Path2D(); q.addPath(p, new DOMMatrix([1, 0, -egm, 1, egm * yaB, 0])); parcalar.push(q); } };
  const r2 = rng((o.tohum || 1) + 977); let gk = 2 + Math.floor(r2() * 4); const yjK = o.yj ?? (o.dagink ? 1.6 : 0);
  while (x < x1) {
    const h = s * (5.2 + r() * 1.6), w = s * (1.6 + r() * .5), ph = r() * 9, hz = 5 + r() * 3, gF = o.dalgaF ? o.dalgaF(x + dx) : 1, dal = (o.dalga || 0) * gF * s * .9 * Math.max(0, Math.sin(t * hz + ph)), yb = o.y - dal;
    const yj = yjK * s * (r() - .5), bx = x + dx + (r() - .5) * s * .4, by = yb - h + yj; let f = r() < .5 ? -1 : 1; if (o.don && rd() < o.don * .6) f = -f;
    const ya = o.y + s * (o.alt || 1); egm = o.egim ? o.egim * (.6 + r() * .7) : 0; yaB = o.y + s;
    yol.addPath(E_P.sp([[bx - w, ya], [bx - w * .95, by + s * 2.6], [bx - w * .55, by + s * 1.7], [bx - s * .35, by + s * 1.45], [bx + s * .35, by + s * 1.45], [bx + w * .55, by + s * 1.7], [bx + w * .95, by + s * 2.6], [bx + w, ya]], true, .8));
    yol.addPath(E_P.ell(bx + f * s * .12, by + s * .6, s * .78, s * .92));
    if (r() < .45 || o.don) { const nx = bx + f * s * .82, ny = by + s * .62; yol.addPath(E_P.poly([[nx - f * s * .1, ny - s * .2], [nx + f * s * .18, ny + s * .05], [nx - f * s * .1, ny + s * .18]])); }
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
// darağacı (Π: iki direk + kalas; kaynaklı, yalnız P045 ve P047). İp uçları düz, ilmik yok. Önde dolu tahta iskele eteği (asılı beden görünmez).
// o.kir 0..1 kalas ortadan kırılır (iki yarı direk başından aşağı döner); o.sal ip salınımı (radyan); o.v ton
function E_daragaci(R, x, y, s, t, o = {}) {
  const kir = o.kir || 0, dw = s * .05, px = s * .42, ty = y - s, kh = s * .07, ipL = s * .38, q = [];
  q.push(E_P.poly([[x - px - dw / 2, y], [x - px - dw / 2, ty], [x - px + dw / 2, ty], [x - px + dw / 2, y]])); q.push(E_P.poly([[x + px - dw / 2, y], [x + px - dw / 2, ty], [x + px + dw / 2, ty], [x + px + dw / 2, y]]));
  const ipler = [];
  for (const sg of [-1, 1]) { const ox = x + sg * px, oy = ty + kh * .5, an = -sg * kir * .5, rot = ([a, b]) => [ox + (a - ox) * Math.cos(an) - (b - oy) * Math.sin(an), oy + (a - ox) * Math.sin(an) + (b - oy) * Math.cos(an)];
    const ic = x - sg * s * .015 * kir, dis = x + sg * (px + s * .08), pts = kir > 0 ? [[dis, ty], [ic + sg * s * .02, ty], [ic, ty + kh * .3], [ic + sg * s * .03, ty + kh * .55], [ic, ty + kh], [dis, ty + kh]] : [[dis, ty], [x, ty], [x, ty + kh], [dis, ty + kh]];
    q.push(E_P.poly(pts.map(rot))); const ip = rot([x + sg * s * .16, ty + kh]); ipler.push(ip); }
  if (o.kir == null || kir <= 0) { q.pop(); q.pop(); q.push(E_P.rect(x - px - s * .08, ty, (px + s * .08) * 2, kh)); }
  R.koyu({ l: q }, { pay: o.pay ?? 3, payA: .5, renk: o.renk });
  const sal = o.sal || 0, ipW = Math.max(2.5, s * .009);
  ipler.forEach(([ix, iy], i) => { const L = ipL * (kir > 0 ? lerp(1, .55, clamp(kir * 1.5)) : 1), a = sal * Math.sin(t * 1.6 + i * 1.3) + (kir > 0 ? (i ? -1 : 1) * .1 * Math.sin(t * 4 + i) * (o.sarkan ?? 0) : 0), ex = ix + Math.sin(a) * L, ey2 = iy + Math.cos(a) * L;
    R.koyu(E_P.poly([[ix - ipW / 2, iy], [ix + ipW / 2, iy], [ex + ipW / 2, ey2], [ex - ipW / 2, ey2]]), { pay: 1.5, payA: .4, renk: o.renk }); });
  // iskele: düz üst + dolu etek (dikey çıta yok)
  R.ton(E_P.rect(x - s * .62, y - s * .3, s * 1.24, s * .3), o.iskeleV ?? .36, 1, { kw: 4 }); for (let k = 1; k < 3; k++) R.cizgi(E_P.poly([[x - s * .6, y - s * .3 + k * s * .1], [x + s * .6, y - s * .3 + k * s * .1]], false), 2, (o.iskeleV ?? .36) - .1, .6);   /* iskele eteği: orta ton tahta (koyu figür önünde okunsun), yatay tahta çizgisi, dikey çıta yok */
  R.ton(E_P.rect(x - s * .64, y - s * .31, s * 1.28, s * .025), o.v ?? .5, 1, { kw: 2 });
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
// omuz şeridi (takım işareti; Sabit 8 tonu, çizgisiz): Mavi koyu, Yeşil açık; u yapışma (büyükten oturur)
function E_omuzSerit(R, k, f, ton, u) { if (u <= 0) return; const [ox, oy] = k.omuz, S = k.boy, sc = D_yap(u), c = [ox - f * S * .045, oy + S * .02], Q = [[-.05, -.012], [.035, -.026], [.045, .012], [-.04, .03]].map(([a, b]) => [c[0] + a * S * f * sc, c[1] + b * S * sc]);
  D_ust(R, E_P.poly(Q), ton === 'koyu' ? R.renk(.36) : R.renk(.86), clamp(u * 3)); R.ic(E_P.poly(Q), Math.max(1.5, S * .004)); }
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
pf('P045', (R, st) => { const t = st.t, lt = t - st.at, yz = clamp((t - E_(st, 'yuz')) / 1.2), id = ey(st, 'idam', .6, E.io2), { x, y, s } = E_P45;
  R.havuz(1100, 380, 1500, { kar: .22, isi: .08, renk: '255,240,220' }); R.kenarIsik({ katlar: [3], d: 3, r: 1400, a: .5, x: 500, y: 100 });
  R.kat(0, .2, 0); R.tonGrad(E_P.rect(-800, -600, 3600, 1500), .64, .86, -100, 700); R.resim('gok', null, E_P.rect(-800, -600, 3600, 1400), [-800, -400, 3600, 1300], { mod: 'multiply', a: .22 });
  R.kat(1, .4, 0); E_catilar(R, -800, 2800, 640, 45, { v: .52, h: 50 }); R.sis(.45, '226,218,204');
  // rüzgârla sürüklenen duman şeridi (soldan sağa, yatık)
  R.kat(2, .5, 0); for (let i = 0; i < 3; i++) { const xx = ((lt * 70 + i * 700) % 2600) - 700, yy = 300 + i * 60 + Math.sin(lt + i) * 10, r = rng(90 + i); R.ton(E_P.sp(Array.from({ length: 12 }, (_, j) => { const an = j / 12 * TAU, q = .7 + r() * .4; return [xx + Math.cos(an) * 520 * q, yy + Math.sin(an) * 34 * q]; }), true, .9), .56, .45, { kenar: false }); }
  R.kat(2, .8, .3); R.ton(E_P.rect(-800, 690, 3600, 900), .8, 1, { kenar: false }); { const r = rng(5); for (let i = 0; i < 30; i++) { const yy = 700 + r() * 360, xx = -300 + r() * 2500, l = 40 + r() * 120; R.cizgi(E_P.poly([[xx, yy], [xx + l, yy + 2]], false), 1.4, .68, .4); } }
  R.kat(3, .8, .6); E_daragaci(R, x, y, s, t, { sal: .03 + .22 * yz * (1 - yz * .4) });
  // küme: önce seyrek; `idam`da iki yandan yürüyüp darağacının önünde düzensiz sıklaşır (başlar farklı yönlerde, sıra yok)
  R.kat(4, .9, .6); E_serit(R, { y: 800, x0: 520, x1: 1800, s: 13, tohum: 451, t, dagink: true, yj: 1.8 });
  E_serit(R, { y: 815, x0: -400, x1: 300, s: 14, tohum: 452, t, dagink: true, yj: 1.6, dx: lerp(0, 760, id) });
  E_serit(R, { y: 825, x0: 2000, x1: 2600, s: 14, tohum: 453, t, dagink: true, yj: 1.6, dx: lerp(0, -760, id) });
  R.kat(5, 1.1, 0); HIPO.kumTozu(R, t, 760, 1060, .35);
}, { yuz: [1080, 440, 200, 150], idam: [800, 700, 900, 160] },
  [[0, { x: 960, y: 540, z: 1.0 }], ['@yuz-0.35', { x: 990, y: 530, z: 1.03 }], ['@yuz', { x: 994, y: 530, z: 1.032 }, E.out3], ['@idam-0.35', { x: 1030, y: 540, z: 1.06 }], ['@idam', { x: 1034, y: 540, z: 1.062 }, E.out3], [1, { x: 1050, y: 545, z: 1.08 }]],
  { tr: { type: 'zaman', dur: .45 }, ust: (ctx, st) => E_damga(ctx, 'Ocak 532', 300, 150, st.t, st.at + .45 + .22, st.at + .45 + 3.15) });

// P046 (188,18; 5,44 sn) ayrıntı: hüküm kâğıdı masada (belge zemini, okunmaz satırlar), altında yedi kısa eğik kâğıt kesiği; mum ışığı titriyor. Beden yok.
// `mahkûm`da altına mühür basılır; `Dördünün`de soldaki dört kesik tabanına yatar (iz kalır), `üçü`nde sağdaki üç (ölüm dili, Sabit 4)
const E_P46 = { x0: 700, y: 760, dx: 74, h: 96 };
const E_CENTIK = Array.from({ length: 7 }, (_, i) => { const x = E_P46.x0 + i * E_P46.dx + (i >= 4 ? 40 : 0), y = E_P46.y, h = E_P46.h, w = 13; return { P: E_P.poly([[x - w / 2, y], [x + w / 2, y], [x + w / 2 + h * .32, y - h], [x - w / 2 + h * .32, y - h]]), taban: [x, y] }; });
pf('P046', (R, st) => { const t = st.t, lt = t - st.at, mh = ey(st, 'mahkum', .35), d4 = ey(st, 'dordunun', .5, E.lin), u3 = ey(st, 'ucu', .5, E.lin), fl = 1 + .05 * Math.sin(t * 11) + .03 * Math.sin(t * 17.3);
  R.havuz(1500 + 14 * Math.sin(t * 7), 120, 1000 * fl, { kar: .6, isi: .26 * fl, renk: '255,206,140' });   /* mum kadraj dışında (sağ üst): yalnız titreyen ışığı */
  R.kat(0, .9, 0); R.ton(E_P.rect(-400, -400, 2800, 1900), .2, 1, { kenar: false }); { const r = rng(3); for (let i = 0; i < 26; i++) { const yy = -200 + i * 60 + r() * 20; R.cizgi(E_P.sp([[-400, yy], [600, yy + 8 + r() * 10], [1400, yy - 6], [2400, yy + 10]], false, .8), 2, .14, .5); } }   // ahşap masa damarı (yatay)
  // hüküm kâğıdı (belge zemini, okunmaz satırlar)
  R.kat(1, .95, .7); SAYFA.zemin(R, 470, 190, 980, 720, 1, { v: .86, tohum: 46 });
  // mum (köşede, kadrajın sağ üstü): gövde + yuvarlak dilli küçük alev (okre; vurgu değil)
  // yedi kesik (sol dört, sağ üç); yatma 0,5 sn, dördü ve üçü kendi sözcüğünde, küçük kademeyle
  E_CENTIK.forEach((c, i) => { const u = i < 4 ? clamp((d4 * .5 - i * .03) / .44) : clamp((u3 * .5 - (i - 4) * .03) / .44); KAGIT.yat(R, [c.P], c.taban, i < 4 ? d4 >= 1 ? 1 : clamp(d4 * 1.1 - i * .03) : u3 >= 1 ? 1 : clamp(u3 * 1.1 - (i - 4) * .03), { izKat: 1, ustKat: 3, vIz: .93, izCizgi: 1.2 }); });
  // mühür: düz koyu mum, kenarı düzensiz, ortasında merkezsiz basma izi (halka tarama yok)
  if (mh > 0) { R.kat(4, 1, .6); const sc = D_yap(mh), cx = 960, cy = 850, r = rng(46), q = Array.from({ length: 16 }, (_, j) => { const an = j / 16 * TAU, k = .86 + r() * .22; return [cx + Math.cos(an) * 46 * k * sc, cy + Math.sin(an) * 40 * k * sc]; });
    R.koyu(E_P.sp(q, true, .9), { pay: 3, payA: .5, renk: 'rgb(46,30,24)' }); D_ust(R, E_P.ell(cx - 8 * sc, cy - 6 * sc, 18 * sc, 13 * sc, .4), 'rgb(70,48,38)', clamp(mh * 2)); }
}, { mahkum: [880, 780, 160, 140], dordunun: [680, 640, 320, 140], ucu: [990, 640, 260, 140] },
  [[0, { x: 960, y: 560, z: 1.12 }], ['@mahkum-0.35', { x: 950, y: 600, z: 1.16 }], ['@mahkum', { x: 948, y: 602, z: 1.162 }, E.out3], ['@dordunun-0.35', { x: 920, y: 640, z: 1.22 }], ['@dordunun', { x: 918, y: 642, z: 1.222 }, E.out3], ['@ucu-0.35', { x: 950, y: 650, z: 1.27 }], ['@ucu', { x: 952, y: 651, z: 1.272 }, E.out3], [1, { x: 960, y: 655, z: 1.32 }]]);

// P047 (193,62; 7,01 sn) geniş → orta: darağacı (Π) yakından; rüzgâr kalastaki ipleri sallıyor, ip uçları iskele eteğinin ardında.
// `çöküyor`da kalas ortadan kırılır, toz kalkar; `İki`de tozun içinde iki koyu gölge seçilir; `düşüyor`da kırık kalastan sarkan iki düz ip ucu boşta sallanır (beden çizilmez);
// `yaşıyor`da iki adam ayakta tozdan yürüyerek çıkar; kamera onları izleyip orta ölçeğe gelir; `Mavi`de soldakinin omzuna koyu şerit, `Yeşil`de sağdakine açık şerit yapıştırılır
const E_P47 = { x: 980, y: 800, s: 560 };
pf('P047', (R, st) => { const t = st.t, lt = t - st.at, ck = ey(st, 'cokuyor', .5, E.in2), ik = ey(st, 'iki', .5), du = ey(st, 'dusuyor', .4), ya = ey(st, 'yasiyor', .4), mv = ey(st, 'mavi', .35), ye = ey(st, 'yesil', .35), { x, y, s } = E_P47;
  const C = E_(st, 'cokuyor'), Y = E_(st, 'yasiyor'), tz = clamp((t - C) / 1.6), sars = ck > 0 && ck < 1 ? Math.sin(t * 60) * 6 * (1 - ck) : 0;
  R.havuz(900, 360, 1600, { kar: .26, isi: .08, renk: '255,240,220' }); R.kenarIsik({ katlar: [3, 4], d: 3, r: 1500, a: .5, x: 400, y: 0 });
  R.kat(0, .2, 0); R.tonGrad(E_P.rect(-1200, -600, 4000, 1600), .62, .84, -100, 760);
  R.kat(1, .45, 0); E_catilar(R, -1200, 2800, 560, 47, { v: .5, h: 70 }); R.sis(.4, '226,218,204');
  R.kat(2, .8, .3); R.ton(E_P.rect(-1200, y - 10, 4000, 900), .8, 1, { kenar: false }); { const r = rng(6); for (let i = 0; i < 40; i++) { const yy = y + 10 + r() * 300, xx = -900 + r() * 3100, l = 40 + r() * 140; R.cizgi(E_P.poly([[xx, yy], [xx + l, yy + 2]], false), 1.6, .68, .4); } }
  // toz (arka: figürlerin ardında açık perde)
  R.kat(3, 1, .6); E_daragaci(R, x + sars, y, s, t, { kir: ck, sal: .06 * (1 - ck), sarkan: du });
  const ta = ck > 0 ? clamp(tz * 3) * (1 - .85 * clamp((t - Y) / 1.8)) : 0; E_toz(R, x - 200, y + 50, 1200, 460, ta, tz, t, 47, .8);
  // iki adam: kalas kırılınca iskelenin önünde (tozun içinde); `İki`de koyu gölge olarak seçilir, `yaşıyor`da sola yürüyerek tozdan çıkar (iskele ve darağacı kadrajdan çıkar)
  const yol = t > Y ? 240 * Math.max(0, t - Y - .15 * E.out2(clamp((t - Y) / .6))) : 0, go = t > Y ? clamp((t - Y) / .4) : 0, ga = clamp(ik * .9 + ya * .1) * (ck > 0 ? 1 : 0);
  if (ga > 0) { R.kat(4, 1, .7 * ga); const A = { ...E_ER, yas: .42, x: x - 500 - yol, y: y + 60, boy: 300, f: -1, poz: go > .05 ? 'yuru' : 'dur', faz: yol / 210, go }, B = { ...E_ER, yas: .48, x: x - 370 - yol * 1.02, y: y + 66, boy: 310, f: -1, poz: go > .05 ? 'yuru' : 'dur', faz: yol / 210 + .5, go };
    const rk = ga < 1 ? `rgba(24,19,15,${ga.toFixed(3)})` : undefined, kA = D_kisi(R, A, { renk: rk, payA: ga * ga, pay: ga < 1 ? 1 : undefined }), kB = D_kisi(R, B, { renk: rk, payA: ga * ga, pay: ga < 1 ? 1 : undefined }); E_omuzSerit(R, kA, -1, 'koyu', mv); E_omuzSerit(R, kB, -1, 'acik', ye); }
  // toz (ön: yerden ince, figürlerin dizine dek; `yaşıyor`dan sonra çekilir)
  R.kat(5, 1, 0); E_toz(R, x - 400, y + 120, 600, 50, ta * .5, tz, t + 3, 48, .76);   /* ön toz yalnız yerde (bacakları örtüp hayalet okutmasın) */
  R.kat(6, 1.1, 0); HIPO.kumTozu(R, t, y - 40, y + 260, .4);
}, { cokuyor: [820, 220, 340, 120], iki: [420, 560, 360, 320], dusuyor: [860, 300, 260, 240], yasiyor: [380, 560, 480, 320], mavi: [160, 520, 260, 140], yesil: [300, 520, 260, 140] },
  [[0, { x: 960, y: 540, z: 1.0 }], ['@cokuyor-0.35', { x: 965, y: 535, z: 1.03 }], ['@cokuyor', { x: 966, y: 535, z: 1.032 }, E.out3], ['@iki-0.35', { x: 900, y: 560, z: 1.06 }], ['@iki', { x: 898, y: 562, z: 1.062 }, E.out3], ['@dusuyor', { x: 890, y: 556, z: 1.08 }],
    ['@yasiyor-0.35', { x: 860, y: 590, z: 1.1 }], ['@yasiyor', { x: 858, y: 592, z: 1.102 }, E.out3], ['@mavi-0.35', { x: 260, y: 690, z: 1.8 }, E.io2], ['@mavi', { x: 250, y: 692, z: 1.81 }, E.out3], ['@yesil-0.35', { x: 80, y: 700, z: 1.86 }], ['@yesil', { x: 70, y: 700, z: 1.862 }, E.out3], [1, { x: -110, y: 704, z: 1.9 }]]);

// P048 (200,63; 3,2 sn) geniş: gündüz Haliç; su akıyor; sağda karşı kıyı (alçak rıhtım) ve bazilika (kubbesiz, haçsız) sis içinde. Kayıkta iki keşiş ve iki adam (omuz şeritleri).
// `kayıkla`da kayık soldaki kıyıdan ayrılıp karşıya kayar; `kıyısına`da burnu karşı kıyıya değer, bazilikanın kapısına ışık düşer
const E_P48 = { zy: 560, k0: 360, k1: 1520, sy: 870, kk: 1780 };   /* bazilika kıyının hemen üstünde */
pf('P048', (R, st) => { const t = st.t, lt = t - st.at, ka = clamp((t - E_(st, 'kayikla')) / 1.25), ky = ey(st, 'kiyisina', .5), { zy, k0, k1, sy, kk } = E_P48, kx = lerp(k0, k1, E.io2(ka)), sal = Math.sin(t * 1.8) * 4;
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
}, { kayikla: [140, 700, 520, 260], kiyisina: [1500, 540, 600, 360] },
  [[0, { x: 860, y: 600, z: 1.0 }], ['@kayikla-0.35', { x: 870, y: 600, z: 1.0 }], ['@kayikla', { x: 872, y: 600, z: 1.0 }, E.out3], ['@kiyisina-0.35', { x: 1380, y: 600, z: 1.02 }, E.io2], ['@kiyisina', { x: 1384, y: 600, z: 1.022 }, E.out3], [1, { x: 1420, y: 600, z: 1.03 }]]);

// P049 (203,83; 4,79 sn) orta: kilise avlusu (bazilika yan cephesi ve revak; haçsız). İki keşiş ve iki adam sağdan revağa yürür.
// `saklıyor`da dördü revağın kemerlerinin ardındaki gölgeye girip kaybolur (kapı motifi yok); `kuşatıyor`da avlu duvarının üstünde eğik mızrak uçları düzensiz bir yay hâlinde belirir
pf('P049', (R, st) => { const t = st.t, lt = t - st.at, S = E_(st, 'sakliyor'), sk = ey(st, 'sakliyor', .7, E.io2), ku = ey(st, 'kusatiyor', .5, E.out3), zy = 960;
  R.havuz(1300, 380, 1300, { kar: .36, isi: .12, renk: '255,232,196' }); R.kenarIsik({ katlar: [3], d: 3, r: 1300, a: .5, x: 1800, y: 100 });
  R.kat(0, .3, 0); R.tonGrad(E_P.rect(-800, -600, 3600, 1000), .64, .8, -200, 300);
  // avlu duvarı (arkada, üst kenarı y 300) + üstünde mızrak uçları
  R.kat(1, .55, .3); if (ku > 0) { const r = rng(49); for (let i = 0; i < 22; i++) { const xx = -300 + i * 120 + r() * 70, arc = Math.sin(clamp((xx + 300) / 2600) * Math.PI), L = (50 + 80 * arc + r() * 40) * clamp(ku * 1.5 - r() * .5), a = (r() - .5) * .7 + (xx - 960) / 3000; if (L > 4) E_mizrak(R, xx, 340, L + 40, a, { w: 2.5 }); } }
  R.ton(E_P.rect(-800, 300, 3600, 700), .54, 1, { kw: 3 }); R.ton(E_P.rect(-800, 292, 3600, 22), .62, 1, { kenar: false });
  // bazilika yan cephesi (sağda, yüksek pencereler)
  R.kat(2, .8, .5); R.ton(E_P.rect(1080, 120, 1600, zy - 120), .46, 1, { kw: 3 }); R.ton(E_P.poly([[1060, 130], [1300, 40], [2700, 40], [2700, 130]]), .32, 1, { kw: 3 }); for (let i = 0; i < 7; i++) R.ton(E_kemer(1160 + i * 170, 380, 70, 220), .24, 1, { kenar: false });
  // revak içi (koyu gölge): figürlerin ARKASINDA
  R.ton(E_P.rect(-500, 420, 1590, zy - 420), .12, 1, { kenar: false }); R.ton(E_P.rect(-500, 380, 1590, 60), .42, 1, { kw: 3 });
  R.ton(E_P.rect(-800, zy, 3600, 600), .66, 1, { kenar: false }); for (let k = 0; k < 5; k++) R.cizgi(E_P.poly([[-800, zy + 20 + k * k * 12], [2800, zy + 20 + k * k * 12]], false), 1.6, .56, .5);
  // dört figür: sağdan sola revağa yürür; `saklıyor`da kemerlerin ardına girer ve gölgeye karışır (koyu üstüne koyu)
  R.kat(3, 1, .7); const yol = lt * 150 + (t > S ? (t - S) * 190 : 0), kar = 1 - .9 * sk;
  [[1320, 'k', .0], [1480, 'e', .3], [1640, 'k', .6], [1790, 'e', .9]].forEach(([x0, tip, ph], i) => { const o = { x: x0 - yol, y: zy + 4, boy: 420, f: -1, poz: 'yuru', faz: yol / 300 + ph, go: 1 };
    const ic = clamp((1090 - o.x) / 160), rk = `rgba(${Math.round(lerp(24, 30, ic))},${Math.round(lerp(19, 22, ic))},${Math.round(lerp(15, 18, ic))},1)`;
    const k = tip === 'k' ? E_kesis(R, { ...o, renk: rk, pay: lerp(6, 1, ic * sk) }) : D_kisi(R, { ...E_ER, yas: .42 + i * .03, ...o }, { renk: rk, payA: 1 - ic * sk }); if (tip === 'e') E_omuzSerit(R, k, -1, i === 1 ? 'koyu' : 'acik', 1 - ic * sk * .98); });
  // revak kemerleri (ön katman: figürler ayakların ardından geçer) + kemer içi gölge `saklıyor`da derinleşir (kemer açıklıklarına kırpılı)
  R.kat(4, 1, .5); for (let i = 0; i < 5; i++) { const cx = -400 + i * 300; R.ton(E_P.P(q => { q.moveTo(cx, zy); q.lineTo(cx, 520); q.arc(cx + 150, 520, 150, Math.PI, 0); q.lineTo(cx + 300, zy); q.lineTo(cx + 262, zy); q.lineTo(cx + 262, 520); q.arc(cx + 150, 520, 112, 0, Math.PI, true); q.lineTo(cx + 38, zy); q.closePath(); }), .5, 1, { kw: 2 }); }
  { const ac = E_P.P(q => { for (let i = 0; i < 5; i++) { const cx = -400 + i * 300 + 38; q.moveTo(cx, zy); q.lineTo(cx, 520); q.arc(cx + 112, 520, 112, Math.PI, 0); q.lineTo(cx + 224, zy); q.closePath(); } }); E_dol(R, ac, 'rgb(20,14,10)', .78 * sk); }
}, { sakliyor: [500, 420, 800, 560], kusatiyor: [0, 160, 1920, 200] },
  [[0, { x: 1120, y: 560, z: 1.12 }], ['@sakliyor-0.35', { x: 1000, y: 560, z: 1.09 }], ['@sakliyor', { x: 998, y: 560, z: 1.088 }, E.out3], ['@kusatiyor-0.35', { x: 960, y: 540, z: 1.03 }], ['@kusatiyor', { x: 958, y: 539, z: 1.028 }, E.out3], [1, { x: 950, y: 536, z: 1.0 }]]);

// P050 (208,62; 5,21 sn) yakın → geniş (P050+P051): sabah, Hipodrom girişinin kemeri; kemerin üstünde direksiz sarılı saçak (bayrak + direk yerine: darağacı ve bayrak okunmasın).
// `salı`da saçak rüzgârla açılır; `günü`nde kemerin altından iki arabanın tekerleği ve kum tozu geçer; 2,6 sn'de kemerden tribünlere vinç; `yüz`de iki tribün tepeye kadar dolar
const E_P50 = { ax: 960, ay: 940, aw: 300, au: 520 };
pf('P050', (R, st) => { const t = st.t, lt = t - st.at, sa = ey(st, 'sali', .6, E.io2), gu = clamp((t - E_(st, 'gunu')) / 1.3), yz = t - E_(st, 'yuz'), { ax, ay, aw, au } = E_P50;
  R.havuz(960, 200, 1700, { kar: .3, isi: .12, renk: '255,232,196' }); R.kenarIsik({ katlar: [3], d: 3, r: 1500, a: .5, x: 300, y: -300 });
  R.kat(0, .5, 0); R.tonGrad(E_P.rect(-1200, -1400, 4400, 1100), .66, .82, -1300, -500);
  // iki tribün (sol ve sağ blok), basamaklı; seyrek başlar, `yüz`de alttan tepeye sıra sıra dolar
  R.kat(1, .85, .4); R.ton(E_P.rect(-1600, -760, 5200, 2400), .44, 1, { kenar: false }); for (const [x0, x1] of [[-1200, 760], [1160, 3200]]) { R.ton(E_P.rect(x0, -760, x1 - x0, 1100), .46, 1, { kw: 3 }); for (let k = 0; k < 15; k++) R.ton(E_P.rect(x0, -740 + k * 72, x1 - x0, 7), .36, 1, { kenar: false }); }
  { const fig = [], fig2 = []; for (let k = 0; k < 14; k++) for (const [x0, x1, sd] of [[-1150, 720, 0], [1200, 3150, 1]]) { const yy = -690 + k * 72, ys = 1 - (k / 14);
    for (const F of figurSirasi([[x0, yy], [x1, yy]], 13, 500 + k * 3 + sd, { sik: 2.1, yj: .5, bas: true, bosluk: .78 })) fig.push(F);
    const u = clamp((yz - ys * .55) / .12); if (u > 0) for (const F of figurSirasi([[x0, yy], [x1, yy]], 13, 700 + k * 3 + sd, { sik: 1.9, yj: .6, bas: true, bosluk: .08 })) fig2.push(F); }
    R.koyu({ l: fig.map(F => F.P) }, { pay: 2, payA: .3 }); if (fig2.length) R.koyu({ l: fig2.map(F => F.P) }, { pay: 2, payA: .3 }); }
  R.sis(.2, '226,214,190');
  // giriş kulesi + kemer (dolu taş); kemerin içinden pist kumu ve karşı tribün
  R.kat(2, 1, .6); R.ton(E_P.rect(-1600, au - 200, 5200, 1400), .4, 1, { kw: 4 }); for (let k = 0; k < 9; k++) R.ton(E_kemer(-1400 + k * 500 + (k >= 5 ? 160 : 0), ay, 160, au + 60), .3, 1, { kenar: false }); R.ton(E_P.rect(-1600, ay, 5200, 600), .72, 1, { kenar: false }); R.ton(E_P.P(q => { q.rect(ax - 330, -800, 660, ay + 800); }), .5, 1, { kw: 4 });   /* alt duvar boyunca kemer dizisi (giriş kemeri ortada en büyüğü), önde pist kumu; kule tribünler arasında yukarı uzanır */ for (let k = 0; k < 6; k++) R.cizgi(E_P.poly([[ax - 330, au - 200 + k * 90], [ax + 330, au - 200 + k * 90]], false), 2, .42, .5);
  const ag = E_kemer(ax - aw / 2, ay, aw, au); R.ton(ag, .78, 1, { kw: 3 }); R.klipYol(ag); R.ton(E_P.rect(ax - aw, au - 20, aw * 2, 260), .58, 1, { kenar: false }); { const fig = []; for (let k = 0; k < 4; k++) for (const F of figurSirasi([[ax - aw, au + 20 + k * 40], [ax + aw, au + 20 + k * 40]], 8, 60 + k, { sik: 2, yj: .4, bas: true })) fig.push(F); for (const F of fig) R.ton(F.P, .44, 1, { kenar: false }); }
  R.ton(E_P.rect(ax - aw, au + 200, aw * 2, 400), .76, 1, { kenar: false });
  // iki araba geçer (tekerlek: düz disk + kenar çentiği, ≤ 2 dönüş/sn; tel yok)
  if (gu > 0 && gu < 1) for (let i = 0; i < 2; i++) { const u = clamp(gu * 1.25 - i * .25), xx = lerp(ax - aw - 340, ax + aw + 340, u), yy = ay - 6; if (u <= 0 || u >= 1) continue;
    R.koyu({ l: [E_P.ell(xx, yy - 62, 62, 62), E_P.poly([[xx - 70, yy - 150], [xx + 90, yy - 150], [xx + 120, yy - 92], [xx - 60, yy - 88]])] }, { pay: 2, payA: .4 });   /* araba kasası + tekerlek (atlar kemerin ötesinde geçmiş; ok çizilmez: top namlusu okunuyordu) */
    const an = t * 2 * TAU, wx = xx, wy = yy - 62; D_ust(R, E_P.ell(wx + Math.cos(an) * 30, wy + Math.sin(an) * 30, 6, 6), R.renk(.6));   /* tekerlek kenar çentiği: ≤ 2 dönüş/sn */ E_toz(R, xx - 160, yy, 420, 120, .7 * (1 - u * .3), .6, t, 50 + i, .82); }
  R.klipBitir(); R.cizgi(ag, 12, .34, 1);
  // saçak: kemerin üstünde, direksiz; sarılı rulo soldan sağa açılır, üç sarkma (yatay bant; dikey çıta yok)
  R.kat(3, 1, .6); { const x0 = ax - 260, x1 = ax + 260, yb = au - 70, xr = lerp(x0 + 30, x1, sa), sw = Math.sin(t * 2.4) * 6 * sa;
    if (sa > .01) { R.ton(E_P.rect(x0, yb - 14, xr - x0, 26), .6, 1, { kw: 2 }); for (let i = 0; i < 3; i++) { const a = x0 + i * (x1 - x0) / 3, b = a + (x1 - x0) / 3; if (xr <= a + 10) continue; const bb = Math.min(b, xr), d = 70 * clamp((xr - a) / (b - a)); R.ton(E_P.P(q => { q.moveTo(a, yb + 10); q.quadraticCurveTo((a + bb) / 2 + sw, yb + 10 + d * 2, bb, yb + 10); q.closePath(); }), .66, 1, { kw: 2 }); } }
    R.ton(E_P.ell(xr, yb - 2, 20, 26), .5, 1, { kw: 2 }); }
}, { sali: [700, 300, 560, 140], gunu: [800, 560, 360, 380], yuz: [-200, -600, 2400, 800] },
  [[0, { x: 960, y: 640, z: 2.1 }], ['@sali-0.35', { x: 960, y: 620, z: 2.16 }], ['@sali', { x: 960, y: 619, z: 2.162 }, E.out3], ['@gunu-0.35', { x: 960, y: 690, z: 2.2 }], ['@gunu', { x: 960, y: 691, z: 2.202 }, E.out3], [.497, { x: 960, y: 700, z: 2.21 }], ['@yuz-0.1', { x: 960, y: 160, z: .74 }, E.io2], ['@yuz', { x: 960, y: 150, z: .735 }, E.out3], [1, { x: 960, y: 130, z: .72 }]]);

// P052 (213,83; 4,54 sn) orta: iki tribün locaya dönük; flamalar eğik direklerde, alçakta. `imparatora`da loca örtüsü açılır, Jüstinyen (diadem, koyu chlamys, yanda yamuk tablion) ışığa çıkar;
// `aynı`da iki tribünün flamaları aynı anda kalkar; `affet`te iki tribünde baş dalgası ayrı fazlarla locaya doğru geçer, açık yaylardan ses halkaları ilerler (eğilme yok)
const E_LOCA = { x: 960, y: 470 };
pf('P052', (R, st) => { const t = st.t, im = ey(st, 'imparatora', .6, E.io2), ay = ey(st, 'ayni', .45, E.out3), af = t - E_(st, 'affet'), lx = E_LOCA.x, ly = E_LOCA.y;
  R.havuz(960, 330, 1400, { kar: .36, isi: .14, renk: '255,226,180' }); R.kenarIsik({ katlar: [3, 4, 5], d: 3, r: 1400, a: .45, x: 960, y: 120 });
  R.kat(0, .3, 0); R.tonGrad(E_P.rect(-800, -600, 3600, 900), .64, .78, -400, 200);
  // karşı tribün (loca bu tribünün ortasında): soluk baş dokusu
  R.kat(1, .6, .3); R.ton(E_P.rect(-800, 120, 3600, 1400), .46, 1, { kenar: false }); for (let k = 0; k < 6; k++) R.ton(E_P.rect(-800, 150 + k * 60, 3600, 6), .38, 1, { kenar: false });
  { const fig = []; for (let k = 0; k < 6; k++) for (const F of figurSirasi([[-700, 190 + k * 60], [2700, 190 + k * 60]], 9 + k * .5, 520 + k, { sik: 2, yj: .4, bas: true, bosluk: .2 })) if (Math.abs(F.x - lx) > 250) fig.push(F); for (const F of fig) R.ton(F.P, .34, 1, { kenar: false }); } R.sis(.25, '220,206,180');
  // loca: dolu taş blok + alçak alınlık; içi koyu; örtü iki yana açılır; parapet dolu taş
  R.kat(2, .75, .5); R.ton(E_P.rect(lx - 230, ly - 330, 460, 330), .32, 1, { kw: 4 }); R.ton(E_P.poly([[lx - 260, ly - 330], [lx, ly - 390], [lx + 260, ly - 330]]), .36, 1, { kw: 3 }); R.ton(E_P.rect(lx - 180, ly - 280, 360, 230), lerp(.12, .42, im), 1, { kenar: false });
  if (im > 0) D_just(R, { x: lx + 10, y: ly + 20, boy: 300, f: 1, basEgim: .03 * Math.sin(t * .9) }, { bant: lerp(.3, .62, im), tas: .14, isik: im });
  for (const sg of [-1, 1]) { const a2 = im * 150, x0 = lx + sg * (a2 + 2), x1 = lx + sg * 182; if (Math.abs(x1 - x0) > 4) R.ton(E_P.poly([[x0, ly - 278], [x1, ly - 278], [x1, ly - 50], [x0 + sg * 6 * Math.sin(t * 1.3), ly - 50]]), .54, 1, { kw: 2 }); }
  R.kat(3, .75, .5); R.ton(E_P.rect(lx - 250, ly - 70, 500, 100), .46, 1, { kw: 4 }); R.ton(E_P.rect(lx - 250, ly - 70, 500, 14), .6, 1, { kenar: false });   /* parapet figürün önünde (üst katman) */
  // iki tribün önde (sol Yeşiller, sağ Maviler): kümeler; flamalar `aynı`da kalkar; `affet`te baş dalgası dıştan locaya doğru (iki yanda ayrı faz)
  const dalSol = x => clamp(1 - Math.abs(x - lerp(-300, 900, clamp(af / 1.3))) / 320) * (af > 0 && af < 1.8 ? 1 : 0), dalSag = x => clamp(1 - Math.abs(x - lerp(2250, 1020, clamp((af - .3) / 1.3))) / 320) * (af > .3 && af < 2.1 ? 1 : 0);
  [[640, 22, 4], [790, 30, 5], [970, 40, 6]].forEach(([y, sz, kk], j) => { R.kat(kk, .85 + j * .1, .6);
    E_serit(R, { y, x0: -300, x1: 860, s: sz, tohum: 520 + j, t, dagink: true, sopa: .15, dalga: 1.2, dalgaF: dalSol }); E_serit(R, { y, x0: 1070, x1: 2250, s: sz, tohum: 530 + j, t, dagink: true, sopa: .15, dalga: 1.2, dalgaF: dalSag });
    for (let i = 0; i < 2; i++) { const fx = -60 + i * 420 + j * 130, gx = 1220 + i * 420 + j * 110, L = 170 + j * 50, dy = lerp(120, 0, ay); E_flama(R, fx, y - sz * 3 + dy, L, lerp(1.0, .32, ay), 'acik', t, lerp(.5, 1, ay)); E_flama(R, gx, y - sz * 3 + dy, L, -lerp(1.0, .32, ay), 'koyu', t, lerp(.5, 1, ay)); } });
  R.kat(7, 1, 0); D_halka(R, 420, 560, clamp(af / 1.4), 1.1); D_halka(R, 1520, 560, clamp((af - .3) / 1.4), 1.1);
}, { imparatora: [730, 140, 460, 330], ayni: [0, 300, 1920, 400], affet: [0, 480, 1920, 520] },
  [[0, { x: 960, y: 540, z: 1.0 }], ['@imparatora-0.35', { x: 960, y: 520, z: 1.03 }], ['@imparatora', { x: 960, y: 518, z: 1.032 }, E.out3], ['@ayni', { x: 960, y: 530, z: 1.04 }], ['@affet-0.35', { x: 960, y: 520, z: 1.07 }], ['@affet', { x: 960, y: 519, z: 1.072 }, E.out3], [1, { x: 960, y: 515, z: 1.09 }]]);

// P053 (218,37; 5,98 sn) yakın → ayrıntı (P053+P054): locanın dolu taş parapeti; hemen arkasında Jüstinyen'in koyu chlamys'i ve yanda yamuk tablionu (baş kadraj dışında, giysi kıpırtısız: bilinçli).
// Arabaların gölgesi parapetten geçer, her geçişte eğik çentikler kazınır: `birbiri`nde ilk 7, `geçiyor`da 14, `cevap`ta 21. 4,51'de çentiğe itme; `ikinci`de 22. çentik tek başına, büyük kazınır
pf('P053', (R, st) => { const t = st.t, lt = t - st.at, c1 = ey(st, 'birbiri', .5, E.lin), c2 = ey(st, 'geciyor', .5, E.lin), c3 = ey(st, 'cevap', .5, E.lin), c4 = ey(st, 'ikinci', .3, E.out3), py = 780;
  R.havuz(900, 200, 1500, { kar: .34, isi: .14, renk: '255,228,186' });
  R.kat(0, .5, 0); R.ton(E_P.rect(-600, -400, 3200, 1400), .26, 1, { kenar: false }); for (let i = 0; i < 4; i++) R.ton(E_P.rect(-600 + i * 700, -400, 40, 1400), .2, 1, { kenar: false });   // loca içi duvar
  R.kat(1, 1, .6); D_just(R, { x: 1460, y: 1400, boy: 1700, f: -1 }, { bant: .3, tas: .14, isik: .4 });
  // parapet (dolu taş): üst kenar py; yüzünde çentik dizisi
  R.kat(2, 1, .7); R.ton(E_P.rect(-600, py, 3200, 900), .5, 1, { kw: 5 }); R.ton(E_P.rect(-600, py, 3200, 26), .64, 1, { kenar: false }); { const r = rng(53); for (let i = 0; i < 14; i++) R.cizgi(E_P.poly([[-500 + i * 230 + r() * 40, py + 40], [-480 + i * 230 + r() * 40, py + 300]], false), 1.4, .44, .35); }
  const n = Math.min(21, Math.floor(7 * c1 + 7 * c2 + 7 * c3 + 1e-6)); if (n > 0) HIPO.centik(R, 300, 990, n, 92);
  if (c4 > 0) { const sc = lerp(1.3, 1, c4), x = 300 + 20 * 22 + 2 * 26 + 90, y = 1000, h = 150 * sc; R.cizgi(E_P.poly([[x, y], [x + h * .26, y - h]], false), 9 * sc, .14, 1); }
  // arabaların gölgesi parapetten geçer (soldan sağa, ≤ 2 adım döngüsü/sn)
  R.kat(3, 1, 0); for (let i = 0; i < 4; i++) { const u = ((lt + i * 1.5) / 1.5) % 1, xx = lerp(-700, 2400, u); E_dol(R, { l: E_arabaYol(xx, 1080, 260, 1, t * 1.8 + i) }, 'rgb(20,12,6)', .24, 16);   /* yumuşak, kayan gölge */ }
}, { birbiri: [280, 880, 200, 140], geciyor: [440, 880, 200, 140], cevap: [600, 880, 200, 140], ikinci: [800, 840, 160, 180] },
  [[0, { x: 960, y: 540, z: 1.0 }], ['@birbiri-0.35', { x: 950, y: 560, z: 1.02 }], ['@birbiri', { x: 949, y: 562, z: 1.022 }, E.out3], ['@geciyor', { x: 930, y: 580, z: 1.05 }], ['@cevap-0.35', { x: 900, y: 610, z: 1.08 }], ['@cevap', { x: 898, y: 612, z: 1.082 }, E.out3], [.754, { x: 880, y: 630, z: 1.1 }], ['@ikinci-0.35', { x: 790, y: 930, z: 2.2 }, E.io2], ['@ikinci', { x: 788, y: 931, z: 2.21 }, E.out3], [1, { x: 784, y: 934, z: 2.26 }]]);

// P055 (224,35; 3,21 sn) geniş: loca üstünden iki tribün aynı karede (tepeden değil), arada arena. `nefret`te iki tribünün flamaları birbirinden uzağa yatar;
// `tek`te bütün flamalar aynı açıya döner ve aynı fazla dalgalanır (bayrak kuralı: çizgili ya da örgü desen yok; birlik açı ve ritimle verilir)
pf('P055', (R, st) => { const t = st.t, nf = ey(st, 'nefret', .5, E.io2), tk = ey(st, 'tek', .45, E.io2);
  R.havuz(960, 380, 1500, { kar: .3, isi: .12, renk: '255,228,186' });
  R.kat(0, .3, 0); R.tonGrad(E_P.rect(-800, -600, 3600, 900), .66, .8, -300, 260); E_catilar(R, -800, 2800, 300, 55, { v: .5, h: 40 }); R.sis(.35, '226,214,190');
  // arena (kum) ortada daralan; spina alçak uzun set
  R.kat(1, .6, .3); R.ton(E_P.poly([[700, 330], [1220, 330], [1900, 900], [20, 900]]), .76, 1, { kenar: false }); R.ton(E_P.poly([[930, 380], [990, 380], [1010, 760], [910, 760]]), .56, 1, { kw: 2 }); R.ton(E_P.rect(938, 500, 44, 18), .34, 1, { kw: 2 }); R.ton(E_P.poly([[946, 500], [950, 410], [970, 410], [974, 500]]), .36, 1, { kw: 2 }); R.ton(E_P.poly([[949, 410], [960, 392], [971, 410]]), .42, 1, { kw: 2 });   /* dikilitaş (kalın gövde, küçük piramidyon) */
  // iki tribün: sol ve sağ eğik bloklar; sıra sıra küçük figürler
  R.kat(2, .75, .4); const sol = E_P.poly([[-800, 220], [700, 300], [20, 900], [-800, 900]]), sag = E_P.poly([[2700, 220], [1220, 300], [1900, 900], [2700, 900]]); R.ton(sol, .44, 1, { kw: 3 }); R.ton(sag, .44, 1, { kw: 3 });
  { const fig = []; for (let k = 0; k < 9; k++) { const u = k / 9; for (const F of figurSirasi([[lerp(640, -40, u), lerp(310, 880, u)], [-800, lerp(240, 880, u)]], 9 + k * 1.1, 550 + k, { sik: 2, yj: .5, bas: true, bosluk: .15 })) fig.push(F); for (const F of figurSirasi([[lerp(1280, 1960, u), lerp(310, 880, u)], [2700, lerp(240, 880, u)]], 9 + k * 1.1, 570 + k, { sik: 2, yj: .5, bas: true, bosluk: .15 })) fig.push(F); }
    R.koyu({ l: fig.map(F => F.P) }, { pay: 2, payA: .3 }); }
  // flamalar: tribünlerin ön kenarı boyunca
  R.kat(3, .8, .5); for (let i = 0; i < 6; i++) { const u = (i + .5) / 6, L = 80 + u * 90, faz = tk > .5 ? 0 : i * 1.7, a0 = .15 * Math.sin(i * 2.1);
    E_flama(R, lerp(660, 40, u) - 20, lerp(320, 860, u), L, lerp(lerp(a0, -.75, nf), .3, tk), 'acik', t, 1, { faz, yon: tk > .5 ? 1 : undefined });
    E_flama(R, lerp(1260, 1880, u) + 20, lerp(320, 860, u), L, lerp(lerp(-a0, .75, nf), .3, tk), 'koyu', t, 1, { faz: tk > .5 ? 0 : i * 1.3 + 4, yon: tk > .5 ? 1 : undefined }); }
  // loca parapeti (ön plan, dolu taş)
  R.kat(4, 1.2, .7); R.ton(E_P.rect(-800, 930, 3600, 400), .3, 1, { kw: 5 }); R.ton(E_P.rect(-800, 930, 3600, 22), .46, 1, { kenar: false });
}, { nefret: [0, 260, 1920, 500], tek: [0, 260, 1920, 500] },
  [[0, { x: 960, y: 540, z: 1.0 }], ['@nefret-0.35', { x: 960, y: 535, z: 1.025 }], ['@nefret', { x: 960, y: 534, z: 1.027 }, E.out3], ['@tek-0.35', { x: 960, y: 520, z: 1.05 }], ['@tek', { x: 960, y: 519, z: 1.051 }, E.out3], [1, { x: 960, y: 518, z: 1.055 }]]);

// P056 (227,56; 3,43 sn) orta: tribün kümeleri, iki tondan flamalar iç içe (birlik). `Nika`da kümeler bir kâğıt boyu öne fırlar, açık yaylardan ses halkaları dışa yayılır
// (dikey kalkış yok: kaldırma yalnız ölüm); ekran yazısı NİKA!. `yen`de ikinci ses halkası dalgası arka sıradan geçer
pf('P056', (R, st) => { const t = st.t, N = E_(st, 'nika'), nk = ey(st, 'nika', .3, E.out3), yn = t - E_(st, 'yen');
  R.havuz(960, 420, 1400, { kar: .34, isi: .14, renk: '255,224,180' }); R.kenarIsik({ katlar: [2, 3, 4], d: 3, r: 1400, a: .5, x: 960, y: 100 });
  R.kat(0, .4, 0); R.ton(E_P.rect(-800, -600, 3600, 2200), .44, 1, { kenar: false }); for (let k = 0; k < 9; k++) R.ton(E_P.rect(-800, 80 + k * 56, 3600, 6), .36, 1, { kenar: false });
  { const fig = []; for (let k = 0; k < 7; k++) for (const F of figurSirasi([[-700, 120 + k * 56], [2700, 120 + k * 56]], 10 + k * .6, 600 + k, { sik: 2, yj: .4, bas: true, bosluk: .15 })) fig.push(F); for (const F of fig) R.ton(F.P, .32, 1, { kenar: false }); } R.sis(.2, '220,206,180');
  [[580, 24, 2], [760, 32, 3], [960, 42, 4]].forEach(([y, sz, kk], j) => { R.kat(kk, .9 + j * .1, .6); const dy = nk * (30 + j * 22);
    for (let i = 0; i < 4; i++) E_flama(R, 60 + i * 520 + j * 190, y - sz * 3 + dy, 190 + j * 40, (i + j) % 2 ? .3 : -.3, (i + j) % 2 ? 'acik' : 'koyu', t, 1);
    E_serit(R, { y: y + dy, x0: -300, x1: 2250, s: sz * (1 + .05 * nk), tohum: 560 + j, t, dagink: true, sopa: .2, dalga: .6 * nk }); });
  R.kat(6, 1, 0); for (const [x, y] of [[420, 640], [1000, 700], [1560, 620]]) D_halka(R, x, y, clamp((t - N) / 1.2), 1.2); for (const x of [260, 960, 1660]) D_halka(R, x, 420, clamp(yn / 1.1), .9);
}, { nika: [0, 400, 1920, 640], yen: [0, 200, 1920, 360] },
  [[0, { x: 960, y: 560, z: 1.02 }], ['@nika-0.35', { x: 960, y: 560, z: 1.05 }], ['@nika', { x: 960, y: 562, z: 1.052 }, E.out3], ['@yen-0.35', { x: 960, y: 560, z: 1.07 }], ['@yen', { x: 960, y: 560, z: 1.072 }, E.out3], [1, { x: 960, y: 558, z: 1.08 }]],
  { ust: (ctx, st) => { const N = E_(st, 'nika'); if (st.t < N) return; const u = clamp((st.t - N) / .18); ctx.save(); ctx.translate(960, 230); ctx.scale(lerp(1.25, 1, E.out2(u)), lerp(1.25, 1, E.out2(u))); etiket(ctx, 'Nika!', 0, 0, u, { px: 180, align: 'center', golge: 'rgba(0,0,0,.65)', ls: 10 }); ctx.restore(); } });

// P057 (230,99; 6,86 sn) geniş → orta (P057+P058): gece şehir; soldan sağa sarayın tunç kapısı, senato, ahşap çatılı eski bazilika (kubbesiz, haçsız). Ufuk ateş ışığı; önde kalabalık:
// orta kademe baştan saraya doğru eğik (sabit), meşaleler yatık. `kalabalık`ta taşlar yay çizerek kapıya uçar; `tunç`ta saray kapısının ardında yangın başlar, pencerelerden yalar;
// 2,72'de bazilika cephesine kayma; `binasını`nda senatonun ardında yangın yükselir; `eski`de etiket ESKİ AYASOFYA; 4,8 sn'de (Ayasofya'yı, seyreltildi) bazilikanın pencerelerinden alev taşar
const E_GECE = { zy: 760, sx0: 840, sx1: 1440, bx0: 1640, bx1: 2720 };
pf('P057', (R, st) => { const t = st.t, lt = t - st.at, K = E_(st, 'kalabalik'), tc = ey(st, 'tunc', 1.0, E.out2), bn = ey(st, 'binasini', 1.0, E.out2), ay = ey(st, 'ayasofya', .8, E.out2), { zy, sx0, sx1, bx0, bx1 } = E_GECE;
  R.palet('gece'); R.havuz(1300, 560, 2000, { kar: .3, isi: .16, renk: '255,170,90' });
  R.kat(0, .2, 0); R.tonGrad(E_P.rect(-1000, -700, 4800, 1600), .08, .22, -200, zy); R.ates(E_P.rect(-1000, zy - 330, 4800, 330), .25, { kutu: [-1000, zy - 330, 4800, 330], a: .22 });
  R.kat(1, .45, 0); E_catilar(R, -1000, 3800, zy - 120, 57, { koyu: true, h: 50 });
  // yangınlar binaların ARKASINDA
  R.kat(2, .75, 0); E_yangin(R, 40, 620, 330, 240 * tc, t, 571, tc); E_yangin(R, sx0 + 40, sx1 - 40, 400, 220 * bn, t, 572, bn); E_yangin(R, bx0 + 120, bx1 - 60, 330, 200 * ay, t, 574, ay); E_yangin(R, 2800, 3500, zy - 200, 130, t, 573, .8);   /* gece: iki sıcak tonlu yuvarlak dilli alev; bazilikada çatının ardından (pencerede tek tek alev mum sırası okunuyordu) */
  R.kat(3, .75, .5); const kutle = [];
  kutle.push(E_P.P(q => { q.rect(-40, 300, 700, zy - 300 + 40); q.rect(-60, 280, 740, 26); }));   // saray kapı yapısı (düz damlı, korkuluksuz)
  kutle.push(E_P.P(q => { q.rect(sx0, 400, sx1 - sx0, zy - 400 + 40); q.moveTo(sx0 - 30, 400); q.lineTo((sx0 + sx1) / 2, 320); q.lineTo(sx1 + 30, 400); q.closePath(); }));   // senato (alınlıklı, haçsız)
  kutle.push(E_P.P(q => { q.rect(bx0, 500, bx1 - bx0, zy - 500 + 40); q.moveTo(bx0 + 60, 500); q.lineTo(bx0 + 60, 360); q.lineTo(bx0 + 140, 300); q.lineTo(bx1 - 100, 300); q.lineTo(bx1 - 20, 360); q.lineTo(bx1 - 20, 500); q.closePath(); }));   // bazilika: yan neflerle alçak gövde + yüksek orta nef, ahşap beşik çatı (kubbe ve haç yok)
  R.koyu({ l: kutle }, { pay: 3, payA: .35 });
  R.ton(E_kemer(220, zy + 20, 200, 470), .2, 1, { kw: 3 }); D_ust(R, E_kemer(234, zy + 20, 172, 484), 'rgb(58,44,30)'); for (let i = 0; i < 3; i++) D_ust(R, E_P.ell(320, 560 + i * 60, 5, 5), 'rgb(110,86,56)');   // tunç kapı (tek kanat yüzü, kemerli)
  for (let i = 0; i < 4; i++) { const wx = 40 + i * 160; if (i !== 1 && i !== 2) okre(R, E_kemer(wx, 420, 40, 340), .3 + .7 * tc * (.7 + .3 * Math.sin(t * 5 + i))); }
  for (let i = 0; i < 5; i++) R.ton(E_P.rect(sx0 + 40 + i * 120, 420, 30, zy - 420), .18, 1, { kenar: false });   // senato sütunları (siluet içi kesik)
  for (let i = 0; i < 9; i++) okre(R, E_kemer(bx0 + 120 + i * 100, 470, 38, 360), .25 + .75 * ay * (.7 + .3 * Math.sin(t * 6 + i)));   // orta nef pencereleri
  for (let i = 0; i < 9; i++) R.cizgi(E_P.poly([[bx0 + 150 + i * 100, 300], [bx0 + 110 + i * 100, 360]], false), 3, .3, .6);   // ahşap çatı makasları (eğik, kesişmez)
  /* saray pencereleri yalnız ateş ışığıyla (okre) yanar */
  R.kat(3, .75, .5); R.ton(E_P.rect(-1000, zy + 30, 4800, 600), .14, 1, { kenar: false });
  // taşlar: kalabalıktan kapıya yay
  R.kat(4, .9, 0); for (let i = 0; i < 7; i++) { const u = clamp((t - K - i * .08) / .7); if (u <= 0 || u >= 1) continue; const x0 = 500 + i * 60, y0 = 860, x1 = 300 + i * 12, y1 = 560 + i * 20; R.koyu(E_P.ell(lerp(x0, x1, u), lerp(y0, y1, u) - Math.sin(u * Math.PI) * 220, 9, 8), { pay: 2, payA: .4 }); }
  // kalabalık: orta kademe saraya doğru eğik (sabit), meşaleler yatık, başlar farklı yönlerde
  R.kat(5, .95, .6); E_serit(R, { y: 900, x0: -800, x1: 3400, s: 20, tohum: 574, t, mesale: .2, sopa: .2, egim: -.18, dagink: true });
  R.kat(6, 1.1, .7); E_serit(R, { y: 1060, x0: -800, x1: 3400, s: 34, tohum: 575, t, mesale: .12, sopa: .25, dagink: true });
}, { kalabalik: [200, 520, 600, 360], tunc: [0, 120, 700, 460], binasini: [840, 160, 600, 300], ayasofya: [[1700, 330, 1000, 200], '4.8'] },
  [[0, { x: 900, y: 560, z: 1.0 }], ['@kalabalik-0.35', { x: 860, y: 560, z: 1.02 }], ['@kalabalik', { x: 858, y: 560, z: 1.022 }, E.out3], ['@tunc-0.35', { x: 820, y: 540, z: 1.04 }], ['@tunc', { x: 818, y: 540, z: 1.042 }, E.out3], [.4, { x: 840, y: 540, z: 1.05 }],
    ['@binasini-0.3', { x: 1780, y: 560, z: 1.32 }, E.io2], ['@binasini', { x: 1786, y: 560, z: 1.325 }, E.out3], ['@ayasofya-0.35', { x: 1860, y: 560, z: 1.36 }], ['@ayasofya', { x: 1864, y: 560, z: 1.362 }, E.out3], [1, { x: 1890, y: 560, z: 1.38 }]],
  { ust: (ctx, st) => { const F = FILMI.P057, e0 = F.bas + F.capa.find(c => katla(c[0]) === 'eski')[1], a = clamp((st.t - e0) / .2) * clamp((e0 + 2.4 - st.t) / .25); etiket(ctx, 'Eski Ayasofya', 1280, 150, a, { px: 72, align: 'center', golge: 'rgba(0,0,0,.7)' }); } });

// P059 (237,85; 3,56 sn) ayrıntı: gündüz; açık kül-kâğıt zemin, koyu kömürleşmiş kirişler (yatık, birbirine paralel, dik açıyla kesişmez); ince duman yükseliyor.
// `kömürleşmiş`te son eğik kiriş kırılıp ötekilerin yanına paralel oturur, duman kalınlaşır; `yıkıntı`da kamera geri çekilir, yıkıntının tamamı görünür (kamera eylemi)
pf('P059', (R, st) => { const t = st.t, km = ey(st, 'komurlesmis', .55, E.in2), kd = clamp((t - E_(st, 'komurlesmis')) / 1.2);
  R.havuz(1000, 300, 1500, { kar: .26, isi: .1, renk: '255,236,210' });
  R.kat(0, .5, 0); R.tonGrad(E_P.rect(-1000, -800, 3800, 2600), .76, .68, -200, 1200); { const r = rng(59); for (let i = 0; i < 40; i++) R.ton(E_P.ell(-700 + r() * 3300, -200 + r() * 1500, 30 + r() * 90, 10 + r() * 24, -.2), .6 + r() * .1, .5, { kenar: false }); }   // kül lekeleri
  // alçak kırık duvar parçaları (eni boyundan geniş, tepesi kırık ve eğik)
  R.kat(1, .8, .5); for (const [x, y, w, h] of [[-500, 620, 620, 200], [1700, 560, 760, 170]]) R.ton(E_P.poly([[x, y + h], [x, y + h * .3], [x + w * .3, y + h * .1], [x + w * .55, y + h * .45], [x + w * .8, y], [x + w, y + h * .35], [x + w, y + h]]), .4, 1, { kw: 3 });
  // kömürleşmiş kirişler: hepsi aynı açıda (−0,22 rad), paralel
  R.kat(2, 1, .7); const ka = -.22, kir = (x, y, L, w, a = ka) => E_P.poly([[x, y], [x + Math.cos(a) * L, y + Math.sin(a) * L], [x + Math.cos(a) * L - Math.sin(a) * w, y + Math.sin(a) * L + Math.cos(a) * w], [x - Math.sin(a) * w, y + Math.cos(a) * w]]);
  const ks = [[200, 860, 900, 40], [380, 760, 760, 34], [560, 960, 980, 46], [-300, 1040, 700, 38], [1200, 880, 700, 36], [900, 1060, 820, 42]].map(([x, y, L, w]) => kir(x, y, L, w));
  const sa = lerp(-.95, ka, km), sk = kir(820, 700 - 60 * (1 - km), 620, 36, sa); R.koyu({ l: [...ks, sk] }, { pay: 3, payA: .5 });
  for (let i = 0; i < 6; i++) { const r = rng(590 + i); R.cizgi(E_P.poly([[300 + i * 140, 830 + i * 30], [500 + i * 140, 790 + i * 30]], false), 2, .3, .4); }   // kömür çatlakları (kirişle aynı yönde)
  R.kat(3, 1, 0); E_toz(R, 1100, 760, 700, 200, km > 0 ? .7 * (1 - kd) : 0, kd, t, 59, .78);
  R.kat(4, .9, 0); E_duman(R, 700, 760, .9, t, .7 + .5 * km * (1 - kd * .5), 591); E_duman(R, 1400, 820, 1.1, t, .6 + .4 * km, 592);
}, { komurlesmis: [800, 520, 700, 360], yikinti: [[0, 0, 1920, 1080], '1.96'] },
  [[0, { x: 1060, y: 820, z: 1.7 }], ['@komurlesmis-0.35', { x: 1050, y: 800, z: 1.75 }], ['@komurlesmis', { x: 1049, y: 799, z: 1.752 }, E.out3], ['@yikinti-0.35', { x: 1040, y: 790, z: 1.76 }], ['@yikinti+0.4', { x: 980, y: 640, z: 1.08 }, E.io2], [1, { x: 970, y: 630, z: 1.04 }]]);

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
pf('P060', (R, st) => { const t = st.t, uc = ey(st, 'uc', .6, E.io2), ki = ey(st, 'kapi', .6, E.io2), id = ey(st, 'idami', .5, E.out2), va = ey(st, 'valisi', .5, E.out2), { mx, boy, zy } = E_SALON;
  R.havuz(960, 560, lerp(500, 1200, uc), { kar: lerp(.75, .42, uc), isi: .16, renk: '255,224,176' }); R.kenarIsik({ katlar: [3], d: 3, r: 1200, a: .2 + .6 * uc, x: 960, y: 300 });
  E_salon(R, t, { ileri: ki });
  R.kat(3, 1, .8); mx.forEach((x, i) => { const k = E_memur(R, { x, y: zy, boy: boy + (i === 1 ? 10 : 0), f: i === 0 ? 1 : i === 2 ? -1 : 1, basEgim: .02 * Math.sin(t * .8 + i), genis: i === 1 }, lerp(.22, .42, uc) + (i === 1 ? .4 * va : 0));
    if (i === 1) { const S = k.boy, cx = x + S * .02, cy = zy - S * .55; R.kat(4, 1, .6); const sc = 1; R.ton(E_P.rect(cx - S * .07, cy - S * .06, S * .14, S * .1), lerp(.22, .9, id), 1, { kw: 2 }); R.kat(4, 1, .6);
      BSET.belge(R, cx - S * .06, cy - S * .055, S * .12, S * .07, { a: .5 * id, lh: S * .018, tohum: 46 }); if (id > 0) { R.koyu(E_P.ell(cx + S * .02, cy + S * .02, S * .011, S * .01), { pay: 1, payA: .3, renk: 'rgb(46,30,24)' }); }
      R.koyu({ l: [E_P.ell(cx - S * .085, cy - S * .005, S * .022, S * .04, .3), E_P.ell(cx + S * .085, cy - S * .005, S * .022, S * .04, -.3)] }, { pay: 1.5, payA: .4 }); R.kat(3, 1, .8); } });   // yen ağızları arasında kâğıt (el yok)
}, { uc: [260, 500, 1160, 480], kapi: [[1240, 560, 480, 400], '1.35'], idami: [740, 660, 160, 120], valisi: [720, 500, 200, 260] },
  [[0, { x: 960, y: 600, z: 1.0 }], ['@uc-0.35', { x: 960, y: 600, z: 1.03 }], ['@uc', { x: 960, y: 600, z: 1.032 }, E.out3], [.47, { x: 960, y: 610, z: 1.07 }], ['@idami-0.4', { x: 826, y: 772, z: 3.0 }, E.io2], ['@idami', { x: 826, y: 772, z: 3.02 }, E.out3], ['@valisi-0.35', { x: 826, y: 760, z: 3.1 }], ['@valisi', { x: 826, y: 759, z: 3.105 }, E.out3], [1, { x: 826, y: 756, z: 3.15 }]]);

// P062 (246,9; 3,74 sn) geniş: aynı salon geriden; `görevden`de üç memur yana kayarak kadrajdan çıkar (kâğıt kayar; ölüm değil, iz yok), salon boş kalır;
// `Yetmiyor`da kapının dışındaki kalabalık sıklaşır
pf('P062', (R, st) => { const t = st.t, gv = ey(st, 'gorevden', .9, E.in2), yt = ey(st, 'yetmiyor', .8, E.out2), { mx, boy, zy } = E_SALON;
  R.havuz(960, 560, 1200, { kar: .42, isi: .14, renk: '255,224,176' }); R.kenarIsik({ katlar: [3], d: 3, r: 1200, a: .6, x: 960, y: 300 });
  E_salon(R, t, { ileri: 1, sik: yt });
  R.kat(3, 1, .8); mx.forEach((x, i) => { const u = clamp(gv * 1.25 - i * .12); E_memur(R, { x: x - 1900 * E.in2(u), y: zy, boy: boy + (i === 1 ? 10 : 0), f: -1, basEgim: .02 * Math.sin(t * .8 + i), genis: i === 1 }, .42); });
}, { gorevden: [200, 500, 1200, 480], yetmiyor: [1240, 560, 480, 400] },
  [[0, { x: 960, y: 560, z: .9 }], ['@gorevden-0.35', { x: 960, y: 560, z: .885 }], ['@gorevden', { x: 960, y: 560, z: .884 }, E.out3], ['@yetmiyor-0.35', { x: 960, y: 555, z: .87 }], ['@yetmiyor', { x: 960, y: 555, z: .869 }, E.out3], [1, { x: 960, y: 552, z: .86 }]]);

// P063 (250,64; 4,29 sn) orta: şehir içi yol (kent kapısı değil); iki yanda koyu ev cepheleri, sokak kemeri. Belisarius yürüyor (E_belisarius: tüylü miğfer, omuz askısı, kısa kabza); toz arkasında.
// `dönmüş`te kemerin altından geçer (kemerin gölgesi üstünden kayar); `general`de arkasında adamlarının eğik mızrak uçları kemerin altından çıkar;
// 2,8 sn'de (Belisarius, seyreltildi) güneşli şeride adım atar: siluet ve miğfer karanlıktan ışığa, sorguç rüzgârla açılır (ad anında imza; etiket yok)
const E_P63 = { x0: 360, v: 255, zy: 900, kx: 500, kw: 400 };
pf('P063', (R, st) => { const t = st.t, lt = t - st.at, ge = ey(st, 'general', .6, E.out2), im = ey(st, 'imza', .5, E.io2), { x0, v, zy, kx, kw } = E_P63, bx = x0 + v * lt;
  R.havuz(lerp(1500, 1500, 1), 420, 1100, { kar: .5, isi: .1 + .14 * im, renk: '255,226,180' }); R.kenarIsik({ katlar: [4], d: 3, r: 1100, a: .15 + .75 * im, x: 1900, y: 200 });
  R.kat(0, .3, 0); R.tonGrad(E_P.rect(-1200, -800, 4600, 2000), .6, .76, -300, 300);
  // ev cepheleri (koyu), pencereler
  R.kat(1, .7, .4); { const r = rng(63); let x = -700; while (x < 3000) { const w = 260 + r() * 200, h = 420 + r() * 200; R.ton(E_P.P(q => { q.rect(x, zy - h, w, h + 40); q.moveTo(x - 20, zy - h); q.lineTo(x + w / 2, zy - h - 70); q.lineTo(x + w + 20, zy - h); q.closePath(); }), .26 + r() * .06, 1, { kw: 3 }); for (let i = 0; i < 2; i++) R.ton(E_kemer(x + 50 + i * (w - 140), zy - h + 90, 40, zy - h + 60), .14, 1, { kenar: false }); x += w + 10; } }
  // güneşli şerit (kemerden sonra): zemin açık
  R.ton(E_P.rect(-800, zy, 3800, 500), .42, 1, { kenar: false }); E_dol(R, E_P.poly([[1060, zy], [3000, zy], [3000, zy + 400], [990, zy + 400]]), 'rgba(255,232,190,.35)', 1, 0);
  // sokak kemeri (kalın ayaklar + yuvarlak kemer; düz lentolu değil)
  R.kat(2, .9, .5); R.ton(E_P.P(q => { q.moveTo(kx - 90, zy + 20); q.lineTo(kx - 90, 300); q.lineTo(kx + kw + 90, 300); q.lineTo(kx + kw + 90, zy + 20); q.lineTo(kx + kw, zy + 20); q.lineTo(kx + kw, 300 + kw / 2 + 90); q.arc(kx + kw / 2, 300 + kw / 2 + 90, kw / 2, 0, Math.PI, true); q.lineTo(kx, zy + 20); q.closePath(); }), .34, 1, { kw: 4 });
  // adamları: kemerin altından eğik mızrak uçları çıkar
  R.kat(3, .95, .5); if (ge > 0) for (let i = 0; i < 6; i++) { const mx = kx + 30 + i * 50 + ge * 60, L = 380 + (i % 3) * 40; E_mizrak(R, mx, zy + 40, L * clamp(ge * 1.3 - i * .08), .38 + (i % 2) * .08, { w: 3 }); }
  // Belisarius
  R.kat(4, 1, .8); const go = 1, k = E_belisarius(R, { x: bx, y: zy + 30, boy: 560, f: 1, poz: 'yuru', faz: (bx - x0) / 380, go, isik: .25 + .75 * im, tuy: .3 + .7 * im, t });
  // kemerin gölgesi (kemer altından geçerken üstünden kayar)
  R.kat(5, 1, 0); E_dol(R, E_P.poly([[kx - 90, 300], [kx + kw + 90, 300], [kx + kw + 150, zy + 60], [kx - 30, zy + 60]]), 'rgb(18,12,8)', .3, 14);   /* kemerin gölgesi sokağa düşer (yalnız kemerin altı) */
  R.kat(6, 1.1, 0); HIPO.kumTozu(R, t * .6, zy - 60, zy + 80, .35);
}, { donmus: [520, 300, 520, 640], general: [480, 200, 420, 700], imza: [[1000, 180, 400, 760], '2.8'] },
  [[0, { x: 560, y: 560, z: 1.0 }], ['@donmus-0.35', { x: 960, y: 560, z: 1.0 }], ['@donmus', { x: 965, y: 560, z: 1.0 }, E.out3], ['@general-0.35', { x: 1170, y: 556, z: 1.02 }], ['@general', { x: 1176, y: 556, z: 1.022 }, E.out3], ['@imza-0.35', { x: 1320, y: 550, z: 1.06 }], ['@imza', { x: 1326, y: 550, z: 1.062 }, E.out3], [1, { x: 1520, y: 548, z: 1.08 }]]);

// P064 (254,93; 3,35 sn) geniş: meydan; solda kalabalık kümesi, sağda Belisarius'un adamlarının şeridi (eğik mızrak kesikleri). `saldırıyor`da iki küme çarpışır:
// şeritler üst üste kayar (beden düşmez); `Öfke`de kalabalık kümesi büyür, arkada ateş ışığı yükselir
pf('P064', (R, st) => { const t = st.t, sl = ey(st, 'saldiriyor', .5, E.io2), of = ey(st, 'ofke', .7, E.out2), zy = 820;
  R.havuz(700, 400, 1600, { kar: .36, isi: .14 + .1 * of, renk: '255,190,120' });
  R.kat(0, .2, 0); R.tonGrad(E_P.rect(-800, -600, 3600, 1600), .34, .54, -200, zy); R.ates(E_P.rect(-800, zy - 420, 3600, 420), .3, { kutu: [-800, zy - 420, 3600, 420], a: .1 + .3 * of });
  R.kat(1, .4, 0); E_catilar(R, -800, 2800, zy - 140, 64, { koyu: true, h: 80 }); E_yangin(R, 100, 900, zy - 220, 200 * of, t, 641, of);
  R.kat(2, .6, .3); R.ton(E_P.rect(-800, zy - 10, 3600, 900), .5, 1, { kenar: false });
  R.kat(3, .85, .5); if (of > 0) E_serit(R, { y: zy + 10, x0: -500, x1: 900, s: 17, tohum: 642, t, sopa: .3, dagink: true, dx: lerp(-300, 0, of), dalga: .5 });
  R.kat(4, .95, .6); E_serit(R, { y: zy + 80, x0: -500, x1: 860, s: 22, tohum: 643, t, sopa: .35, mesale: .1, dagink: true, dx: 160 * sl, dalga: .4 });
  // asker şeridi: sağdan sola kayar; mızraklar eğik, birbirine paralel (kesişmez)
  R.kat(5, 1, .6); { const dx = -260 * sl; E_serit(R, { y: zy + 100, x0: 1060, x1: 2300, s: 22, tohum: 644, t, dx, egim: .12 }); for (let i = 0; i < 12; i++) E_mizrak(R, 1080 + i * 100 + dx + (i % 2) * 30, zy + 40, 300, -.42 - (i % 3) * .04, { w: 3 }); }
}, { saldiriyor: [700, 560, 600, 400], ofke: [0, 300, 1000, 500] },
  [[0, { x: 960, y: 540, z: 1.0 }], ['@saldiriyor-0.35', { x: 930, y: 540, z: 1.02 }], ['@saldiriyor', { x: 928, y: 540, z: 1.022 }, E.out3], ['@ofke-0.35', { x: 880, y: 535, z: 1.04 }], ['@ofke', { x: 878, y: 535, z: 1.042 }, E.out3], [1, { x: 850, y: 530, z: 1.05 }]]);

// P065 (258,28; 6,27 sn) orta → yakın: alacakaranlık sokak; kalabalık kümesi sağa yürüyor (baş dalgası, eğik sopalar, yatık meşaleler). `kendine`de başlar farklı yönlere döner;
// `arıyor`da küme bir evin önünde durur; kamera evin penceresine iter; `evini`de kapalı kepengin (tek kanat, dikey tahtalı) ardından iki tonlu yuvarlak alev dili dışarı yalar
const E_P65 = { zy: 900, hx: 1700, wx: 1820, wy: 420, ww: 120 };
pf('P065', (R, st) => { const t = st.t, lt = t - st.at, kd = ey(st, 'kendine', .4, E.out2), A = E_(st, 'ariyor') - st.at, ev = ey(st, 'evini', .8, E.out2), { zy, hx, wx, wy, ww } = E_P65;
  const yol = lt < A ? 230 * lt : 230 * A + 230 * .5 * (1 - Math.pow(1 - clamp((lt - A) / .5), 2)) * .5;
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
  R.kat(4, .95, .6); E_serit(R, { y: zy + 40, x0: -900, x1: 1000, s: 24, tohum: 651, t, sopa: .3, mesale: .15, dagink: true, dx: yol, dalga: .3, don: kd });
  R.kat(5, 1.05, .7); E_serit(R, { y: zy + 170, x0: -1100, x1: 800, s: 32, tohum: 652, t, sopa: .3, mesale: .12, dagink: true, dx: yol * 1.05, dalga: .3, don: kd });
}, { kendine: [400, 640, 900, 300], ariyor: [1000, 640, 800, 400], evini: [1780, 360, 220, 300] },
  [[0, { x: 700, y: 700, z: 1.12 }], ['@kendine-0.35', { x: 980, y: 700, z: 1.12 }], ['@kendine', { x: 986, y: 700, z: 1.12 }, E.out3], ['@ariyor-0.35', { x: 1240, y: 690, z: 1.13 }], ['@ariyor', { x: 1244, y: 690, z: 1.132 }, E.out3], ['@evini-0.35', { x: 1880, y: 520, z: 2.4 }, E.io2], ['@evini', { x: 1880, y: 520, z: 2.41 }, E.out3], [1, { x: 1880, y: 516, z: 2.5 }]]);
