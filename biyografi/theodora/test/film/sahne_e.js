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
  const yon = o.yon ?? (a >= 0 ? 1 : -1), d = [sx, -cx], p = [cx * yon, sx * yon], bl = L * .42, bw = L * .4 * u, fz = o.faz ?? x * .01, n = 8, dis = [], ic = [];
  for (let i = 0; i <= n; i++) { const v = i / n, dal = Math.sin(t * 3.2 + fz + v * 3) * bw * .1 * (.3 + v), ax = tx - d[0] * bl * v, ay = ty - d[1] * bl * v;
    ic.push([ax, ay]); const ww = bw * (1 - .25 * v); dis.push([ax + p[0] * ww + d[0] * bw * (.75 - .3 * v) + p[0] * dal, ay + p[1] * ww + d[1] * bw * (.75 - .3 * v) + p[1] * dal]); }
  const kenar = ton === 'acik' ? [dis[0], [lerp(dis[0][0], ic[n][0], .45) * .5 + lerp(dis[n][0], ic[0][0], .45) * .5, lerp(dis[0][1], ic[n][1], .45) * .5 + lerp(dis[n][1], ic[0][1], .45) * .5], ...dis.slice(1)] : dis;
  R.ton(E_P.sp([...ic, ...kenar.slice().reverse()], true, .5), ton === 'koyu' ? .22 : .82, 1, { kw: 3 });
}
// darağacı (Π: iki direk + kalas; kaynaklı, yalnız P045 ve P047). İp uçları düz, ilmik yok. Önde dolu tahta iskele eteği (asılı beden görünmez).
// o.kir 0..1 kalas ortadan kırılır (iki yarı direk başından aşağı döner); o.sal ip salınımı (radyan); o.v ton
function E_daragaci(R, x, y, s, t, o = {}) {
  const kir = o.kir || 0, dw = s * .05, px = s * .42, ty = y - s, kh = s * .07, ipL = s * .38, q = [];
  q.push(E_P.poly([[x - px - dw / 2, y], [x - px - dw / 2, ty], [x - px + dw / 2, ty], [x - px + dw / 2, y]])); q.push(E_P.poly([[x + px - dw / 2, y], [x + px - dw / 2, ty], [x + px + dw / 2, ty], [x + px + dw / 2, y]]));
  const ipler = [];
  for (const sg of [-1, 1]) { const ox = x + sg * px, oy = ty + kh * .5, an = -sg * kir * .95, rot = ([a, b]) => [ox + (a - ox) * Math.cos(an) - (b - oy) * Math.sin(an), oy + (a - ox) * Math.sin(an) + (b - oy) * Math.cos(an)];
    const ic = x - sg * s * .015 * kir, dis = x + sg * (px + s * .08), pts = kir > 0 ? [[dis, ty], [ic + sg * s * .02, ty], [ic, ty + kh * .3], [ic + sg * s * .03, ty + kh * .55], [ic, ty + kh], [dis, ty + kh]] : [[dis, ty], [x, ty], [x, ty + kh], [dis, ty + kh]];
    q.push(E_P.poly(pts.map(rot))); const ip = rot([x + sg * s * .16, ty + kh]); ipler.push(ip); }
  if (o.kir == null || kir <= 0) { q.pop(); q.pop(); q.push(E_P.rect(x - px - s * .08, ty, (px + s * .08) * 2, kh)); }
  R.koyu({ l: q }, { pay: o.pay ?? 3, payA: .5, renk: o.renk });
  const sal = o.sal || 0, ipW = Math.max(2.5, s * .009);
  ipler.forEach(([ix, iy], i) => { const L = ipL * (kir > 0 ? lerp(1, .55, clamp(kir * 1.5)) : 1), a = sal * Math.sin(t * 1.6 + i * 1.3) + (kir > 0 ? (i ? -1 : 1) * .1 * Math.sin(t * 4 + i) * (o.sarkan ?? 0) : 0), ex = ix + Math.sin(a) * L, ey2 = iy + Math.cos(a) * L;
    R.koyu(E_P.poly([[ix - ipW / 2, iy], [ix + ipW / 2, iy], [ex + ipW / 2, ey2], [ex - ipW / 2, ey2]]), { pay: 1.5, payA: .4, renk: o.renk }); });
  // iskele: düz üst + dolu etek (dikey çıta yok)
  R.koyu({ l: [E_P.rect(x - s * .62, y - s * .3, s * 1.24, s * .3)] }, { pay: 3, payA: .5, renk: o.iskeleRenk || o.renk });
  R.ton(E_P.rect(x - s * .64, y - s * .31, s * 1.28, s * .025), o.v ?? .5, 1, { kw: 2 });
}
// toz bulutu: düzensiz açık yamalar; a görünürlük, u yayılma; tohumlu
function E_toz(R, cx, cy, w, h, a, u, t, tohum = 1, v = .76) { if (a <= .01) return; const r = rng(tohum);
  for (let i = 0; i < 16; i++) { const ox = (r() - .5) * w * (.4 + .6 * u), oy = -r() * h * (.3 + .7 * u), rr = (40 + r() * 70) * (.5 + .7 * u) * w / 900, dr = Math.sin(t * .7 + i) * 8;
    const pts = Array.from({ length: 12 }, (_, j) => { const an = j / 12 * TAU, k = .7 + r() * .45; return [cx + ox + dr + Math.cos(an) * rr * 1.4 * k, cy + oy + Math.sin(an) * rr * k]; });
    R.ton(E_P.sp(pts, true, .9), v + (r() - .5) * .08, a * (.55 + r() * .35), { kenar: false }); } }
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
  // miğfer: alçak kubbe başı örter (alın hattında kenar), kısa ense siperi; sorguç kubbenin tepesinde önden arkaya
  const mig = E_P.P(q => { q.moveTo(bx + f * r * 1.02, by - r * .12); q.ellipse(bx, by - r * .18, r * 1.06, r * .98, 0, f > 0 ? 0 : Math.PI, f > 0 ? -Math.PI : 0, f > 0); q.lineTo(bx - f * r * 1.08, by + r * .42); q.lineTo(bx - f * r * .62, by + r * .3); q.closePath(); });
  R.koyu({ l: [...k.koyu.l, mig] }, { renk: o.renk, payA: o.payA });
  D_ust(R, E_P.P(q => { q.moveTo(bx + f * r * 1.02, by - r * .1); q.quadraticCurveTo(bx, by - r * .32, bx - f * r * 1.04, by - r * .02); q.lineTo(bx - f * r * 1.02, by + r * .1); q.quadraticCurveTo(bx, by - r * .18, bx + f * r * 1.0, by + r * .04); q.closePath(); }), R.renk(lerp(.3, .6, isik)));   // miğfer kenar bandı (alın hattı; başın içinde)
  // sorguç: tepeden arkaya uzanan dolgun tüy; rüzgârla açılınca arkaya savrulur ve kabarır (hale değil: başın üstünde dar, başın arkasına yay çizmez)
  const sw = Math.sin((o.t || 0) * 2.3) * r * .06 * tuy, tb = [[.55, -.98], [.25, -1.18], [-.2, -1.16], [-.6, -1.0]].map(([a, b]) => [bx + f * a * r, by + b * r]);
  const ust = [[.6, -1.05], [.42, -1.58 - .12 * tuy], [.05, -1.72 - .18 * tuy], [-.42 - .5 * tuy, -1.62 - .14 * tuy], [-.95 - 1.05 * tuy, -1.3 - .1 * tuy], [-1.2 - 1.3 * tuy, -1.06 + .06 * tuy], [-.9 - .9 * tuy, -1.02], [-.62, -.96]].map(([a, b], i) => [bx + f * a * r + (i > 2 ? -f * sw : 0), by + b * r + (i > 2 ? sw * .6 : 0)]);
  const sor = E_P.sp([...tb, ...ust.slice().reverse()].reverse(), true, .7); D_ust(R, sor, R.renk(lerp(.28, .62, isik)));
  for (let i = 0; i < 4; i++) { const u = (i + 1) / 5; R.ic(E_P.sp([[bx + f * lerp(.4, -.5, u) * r, by - lerp(1.05, 1.0, u) * r], [bx + f * (lerp(.3, -1.0 - 1.1 * tuy, u)) * r, by - lerp(1.5, 1.25, u) * r - .14 * tuy * r]], false, .8), Math.max(1.2, S * .0025)); }
  // askı: sağ omuzdan karşı kalçaya tek çapraz şerit (açık deri)
  const [ox, oy] = k.omuz, a0 = [ox + f * S * .07, oy + S * .012], a1 = [o.x - f * S * .075, o.y - S * .5], aw = S * .013, n = [-(a1[1] - a0[1]), a1[0] - a0[0]], nl = Math.hypot(...n), nx = n[0] / nl * aw, ny = n[1] / nl * aw;
  D_ust(R, E_P.poly([[a0[0] + nx, a0[1] + ny], [a1[0] + nx, a1[1] + ny], [a1[0] - nx, a1[1] - ny], [a0[0] - nx, a0[1] - ny]]), R.renk(lerp(.32, .58, isik)));
  // kabza: askının ucunda, pelerin kenarından kısa (kabza + topuz; balçak yok: çapraz okunmasın)
  const kl = o.kilic || 0, ka = lerp(.55, -.95, kl) * f, kx = a1[0] - f * S * .006, ky = a1[1] + S * .01, kL = S * lerp(.07, .5, kl);
  const ke = [kx + Math.cos(ka) * kL * f * -1 * -1 * (f > 0 ? 1 : -1) * f, ky - Math.abs(Math.sin(ka)) * kL];
  D_ust(R, E_P.poly([[kx - S * .006, ky], [kx + S * .006, ky + S * .004], [ke[0] + S * .005, ke[1]], [ke[0] - S * .005, ke[1] - S * .003]]), R.renk(lerp(.26, .5, isik)));
  D_ust(R, E_P.ell(ke[0], ke[1], S * .009, S * .009), R.renk(lerp(.3, .62, isik)));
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
  R.havuz(900, 360, 1500, { kar: .26, isi: .08, renk: '255,240,220' }); R.kenarIsik({ katlar: [3, 4], d: 3, r: 1500, a: .5, x: 400, y: 0 });
  R.kat(0, .2, 0); R.tonGrad(E_P.rect(-800, -600, 3600, 1600), .62, .84, -100, 760);
  R.kat(1, .45, 0); E_catilar(R, -800, 2800, 560, 47, { v: .5, h: 70 }); R.sis(.4, '226,218,204');
  R.kat(2, .8, .3); R.ton(E_P.rect(-800, y - 10, 3600, 900), .8, 1, { kenar: false }); { const r = rng(6); for (let i = 0; i < 30; i++) { const yy = y + 10 + r() * 300, xx = -300 + r() * 2500, l = 40 + r() * 140; R.cizgi(E_P.poly([[xx, yy], [xx + l, yy + 2]], false), 1.6, .68, .4); } }
  R.kat(3, 1, .6); E_daragaci(R, x + sars, y, s, t, { kir: ck, sal: .06 * (1 - ck), sarkan: du });
  // iki adam: kalas kırılınca iskelenin önünde (tozun içinde) durur; `İki`de seçilir, `yaşıyor`da sola yürür
  const yu = clamp((t - Y) / 2.2), yol = Y > 0 && t > Y ? 380 * E.io2(yu) * (lt < 99 ? 1 : 0) + Math.max(0, t - Y - 2.2) * 30 : 0, go = t > Y ? clamp(1 - Math.max(0, (t - Y - 1.8) / .6)) : 0;
  const A = { ...E_ER, yas: .42, x: x - 90 - yol, y: y + 60, boy: 300, f: -1, poz: go > .05 ? 'yuru' : 'dur', faz: yol / 210, go }, B = { ...E_ER, yas: .48, x: x + 40 - yol * 1.02, y: y + 66, boy: 310, f: -1, poz: go > .05 ? 'yuru' : 'dur', faz: yol / 210 + .5, go };
  if (ck > 0) { R.kat(4, 1, .7); const kA = D_kisi(R, A), kB = D_kisi(R, B); E_omuzSerit(R, kA, -1, 'koyu', mv); E_omuzSerit(R, kB, -1, 'acik', ye); }
  // toz: `çöküyor`da kalkar; figürlerin önünde yoğun, `İki`de incelir, `yaşıyor`dan sonra çekilir
  R.kat(5, 1, 0); const ta = ck > 0 ? clamp(tz * 3) * (1 - .45 * ik) * (1 - .9 * clamp((t - Y) / 1.6)) : 0; E_toz(R, x - 40, y + 40, 1000, 420, ta, tz, t, 47, .8); E_toz(R, x - 40, y + 70, 700, 200, ta * .8, tz, t + 3, 48, .74);
  R.kat(6, 1.1, 0); HIPO.kumTozu(R, t, y - 40, y + 260, .4);
}, { cokuyor: [820, 220, 340, 120], iki: [800, 600, 360, 280], dusuyor: [860, 300, 260, 240], yasiyor: [700, 560, 480, 320], mavi: [540, 520, 180, 120], yesil: [680, 520, 180, 120] },
  [[0, { x: 960, y: 540, z: 1.0 }], ['@cokuyor-0.35', { x: 965, y: 535, z: 1.03 }], ['@cokuyor', { x: 966, y: 535, z: 1.032 }, E.out3], ['@iki-0.35', { x: 960, y: 560, z: 1.06 }], ['@iki', { x: 958, y: 562, z: 1.062 }, E.out3], ['@dusuyor', { x: 955, y: 556, z: 1.08 }],
    ['@yasiyor-0.35', { x: 940, y: 590, z: 1.1 }], ['@yasiyor', { x: 938, y: 592, z: 1.102 }, E.out3], ['@mavi-0.35', { x: 690, y: 700, z: 1.85 }, E.io2], ['@mavi', { x: 686, y: 702, z: 1.86 }, E.out3], ['@yesil', { x: 676, y: 704, z: 1.9 }], [1, { x: 664, y: 706, z: 1.94 }]]);

// P048 (200,63; 3,2 sn) geniş: gündüz Haliç; su akıyor; karşı kıyıda bazilika silueti (kubbesiz, haçsız) sis içinde. Kayıkta iki keşiş ve iki adam (omuz şeritleri).
// `kayıkla`da kayık kıyıdan ayrılıp karşıya kayar; `kıyısına`da burnu karşı kıyıya değer, bazilikanın kapısına ışık düşer
const E_P48 = { zy: 600, k0: 420, k1: 1420 };
pf('P048', (R, st) => { const t = st.t, lt = t - st.at, ka = clamp((t - E_(st, 'kayikla')) / 1.2), ky = ey(st, 'kiyisina', .5), { zy, k0, k1 } = E_P48, kx = lerp(k0, k1, E.io2(ka)), sal = Math.sin(t * 1.8) * 4;
  R.havuz(1500, 380, 1400, { kar: .24, isi: .1, renk: '255,236,206' });
  R.kat(0, .2, 0); R.tonGrad(E_P.rect(-800, -600, 3600, 1300), .66, .84, -100, zy);
  // karşı kıyı: alçak tepeler, bazilika (uzun gövde, alçak ahşap çatı; haç ve kubbe yok), kapı
  R.kat(1, .5, 0); R.ton(E_P.P(q => { q.moveTo(-800, zy + 20); q.lineTo(-800, zy - 40); q.quadraticCurveTo(200, zy - 120, 700, zy - 60); q.quadraticCurveTo(1300, zy - 150, 2000, zy - 90); q.lineTo(2800, zy - 70); q.lineTo(2800, zy + 20); q.closePath(); }), .5, 1, { kw: 3 });
  const bz = 1500; R.ton(E_P.P(q => { q.moveTo(bz - 260, zy); q.lineTo(bz - 260, zy - 150); q.lineTo(bz - 180, zy - 200); q.lineTo(bz + 260, zy - 200); q.lineTo(bz + 300, zy - 150); q.lineTo(bz + 300, zy); q.closePath(); }), .38, 1, { kw: 3 });
  R.ton(E_P.P(q => { q.moveTo(bz - 300, zy); q.lineTo(bz - 300, zy - 100); q.lineTo(bz - 240, zy - 100); q.lineTo(bz - 240, zy); q.closePath(); }), .34, 1, { kw: 2 });
  for (let i = 0; i < 6; i++) R.ton(E_kemer(bz - 160 + i * 70, zy - 150, 26, zy - 185), .28, 1, { kenar: false });
  R.ton(E_kemer(bz - 290, zy - 4, 38, zy - 80), lerp(.2, .9, ky), 1, { kenar: false }); if (ky > 0) R.isik(bz - 271, zy - 40, 120, .5 * ky);
  R.sis(.42, '220,212,196');
  // su: koyu değil, açık gri-yeşil; akan kıpırtı çizgileri
  R.kat(2, .7, 0); R.tonGrad(E_P.rect(-800, zy, 3600, 900), .62, .5, zy, zy + 500); { const r = rng(48); for (let i = 0; i < 46; i++) { const yy = zy + 14 + r() * 470, l = 30 + r() * 90 * (1 + (yy - zy) / 300), xx = ((r() * 2800 + lt * (30 + r() * 30)) % 2800) - 500; R.cizgi(E_P.poly([[xx, yy], [xx + l, yy + 1]], false), 1.2 + (yy - zy) / 260, .74, .5); } }
  // yakın kıyı (sol alt): koyu taş rıhtım
  R.kat(3, 1, .6); R.ton(E_P.poly([[-800, 760], [k0 - 60, 760], [k0 - 20, 1300], [-800, 1300]]), .26, 1, { kw: 4 });
  // kayık: alçak gövde, dört figür (iki keşiş alçak yuvarlak başlıklı; kürek kısa)
  R.kat(4, 1, .7); const by = 860 + sal * .6, kv = E_P.sp([[kx - 230, by - 40], [kx - 200, by + 8], [kx + 180, by + 8], [kx + 250, by - 50], [kx + 200, by - 40], [kx - 220, by - 34]], true, .6);
  const kes1 = E_kesis(R, { x: kx - 150, y: by - 30, boy: 200, f: 1, basEgim: .06 * Math.sin(t * 2.2) });
  const a1 = D_kisi(R, { ...E_ER, x: kx - 40, y: by - 30, boy: 210, f: 1 }), a2 = D_kisi(R, { ...E_ER, yas: .48, x: kx + 50, y: by - 30, boy: 214, f: 1 });
  E_omuzSerit(R, a1, 1, 'koyu', 1); E_omuzSerit(R, a2, 1, 'acik', 1);
  const kes2 = E_kesis(R, { x: kx + 150, y: by - 30, boy: 196, f: -1 });
  R.koyu(kv, { pay: 3, payA: .5 }); { const ra = .55 + .25 * Math.sin(t * 3.4) * (ka > 0 && ka < 1 ? 1 : .3), ox = kx - 140, oy = by - 70; E_mizrak(R, ox, oy, 0, 0); R.koyu(E_P.poly([[ox - 3, oy], [ox + 3, oy], [ox - Math.sin(ra) * 170 + 3, oy + Math.cos(ra) * 170], [ox - Math.sin(ra) * 170 - 3, oy + Math.cos(ra) * 170]]), { pay: 2, payA: .4 }); }   // kısa kürek (suda kısa görünür)
  R.kat(5, 1, 0); { const g = R.g(); R.ton(E_P.rect(0, 0, 1, 1), .5, 0); g.save(); g.globalAlpha = .5; g.strokeStyle = R.renk(.82); g.lineWidth = 3; for (let i = 0; i < 4; i++) { const xx = kx - 240 - i * 70 - (lt * 20) % 70; g.beginPath(); g.moveTo(xx, by + 12 + i * 4); g.lineTo(xx - 60, by + 14 + i * 4); g.stroke(); } g.restore(); }   // iz suyu
}, { kayikla: [300, 760, 700, 200], kiyisina: [1160, 440, 420, 300] },
  [[0, { x: 820, y: 560, z: 1.0 }], ['@kayikla-0.35', { x: 830, y: 560, z: 1.0 }], ['@kayikla', { x: 832, y: 560, z: 1.0 }, E.out3], ['@kiyisina-0.35', { x: 1150, y: 560, z: 1.02 }, E.io2], ['@kiyisina', { x: 1154, y: 560, z: 1.022 }, E.out3], [1, { x: 1170, y: 560, z: 1.03 }]]);

// P049 (203,83; 4,79 sn) orta: kilise avlusu (bazilika yan cephesi, revak; haçsız). İki keşiş ve iki adam revağa yürür.
// `saklıyor`da dördü revağın gölgesine girip kaybolur (kapı motifi yok); `kuşatıyor`da avlu duvarının üstünde eğik mızrak uçları düzensiz bir yay hâlinde belirir
pf('P049', (R, st) => { const t = st.t, lt = t - st.at, S = E_(st, 'sakliyor'), sk = ey(st, 'sakliyor', .6, E.io2), ku = ey(st, 'kusatiyor', .5, E.out3), zy = 960;
  R.havuz(1200, 380, 1300, { kar: .36, isi: .12, renk: '255,232,196' }); R.kenarIsik({ katlar: [3], d: 3, r: 1300, a: .5, x: 1700, y: 100 });
  R.kat(0, .3, 0); R.tonGrad(E_P.rect(-800, -600, 3600, 1000), .64, .8, -200, 300);
  // avlu duvarı (arkada, üst kenarı y 300) + üstünde mızrak uçları
  R.kat(1, .55, .3); R.ton(E_P.rect(-800, 300, 3600, 700), .54, 1, { kw: 3 }); R.ton(E_P.rect(-800, 292, 3600, 22), .62, 1, { kenar: false });
  if (ku > 0) { const r = rng(49); for (let i = 0; i < 26; i++) { const xx = -300 + i * 100 + r() * 50, yb = 300 + 4, arc = Math.sin(clamp((xx + 300) / 2600) * Math.PI), L = (60 + 70 * arc + r() * 30) * clamp(ku * 1.4 - r() * .4), a = -.35 + r() * .5 + (xx - 960) / 4000; if (L > 4) E_mizrak(R, xx, yb + 40, L + 40, a, { w: 2.5 }); } R.kat(1, .55, .3); R.ton(E_P.rect(-800, 300, 3600, 60), .54, 1, { kenar: false }); }
  // bazilika yan cephesi (sağda, yüksek pencereler) + revak (kemer sırası, sol-orta)
  R.kat(2, .8, .5); R.ton(E_P.rect(1080, 120, 1600, zy - 120), .46, 1, { kw: 3 }); R.ton(E_P.poly([[1060, 130], [1300, 40], [2700, 40], [2700, 130]]), .32, 1, { kw: 3 }); for (let i = 0; i < 7; i++) R.ton(E_kemer(1160 + i * 170, 380, 70, 220), .24, 1, { kenar: false });
  R.ton(E_P.rect(-500, 420, 1600, zy - 420), .16, 1, { kenar: false }); R.ton(E_P.rect(-500, 380, 1600, 60), .42, 1, { kw: 3 });   // revak içi (gölge)
  for (let i = 0; i < 6; i++) { const cx = -400 + i * 260; R.ton(E_P.P(q => { q.moveTo(cx, zy); q.lineTo(cx, 520); q.arc(cx + 130, 520, 130, Math.PI, 0); q.lineTo(cx + 260, zy); q.lineTo(cx + 236, zy); q.lineTo(cx + 236, 520); q.arc(cx + 130, 520, 106, 0, Math.PI, true); q.lineTo(cx + 24, zy); q.closePath(); }), .5, 1, { kw: 2 }); }
  R.ton(E_P.rect(-800, zy, 3600, 600), .66, 1, { kenar: false }); for (let k = 0; k < 5; k++) R.cizgi(E_P.poly([[-800, zy + 20 + k * k * 12], [2800, zy + 20 + k * k * 12]], false), 1.6, .56, .5);
  // dört figür: sağdan sola revağa yürür; `saklıyor`da revağın gölgesine girer (gölge figürleri örter)
  R.kat(3, 1, .7); const yol = lt * 150 + (t > S ? (t - S) * 170 : 0), ks = [];
  [[1320, 'k', .0], [1480, 'e', .3], [1640, 'k', .6], [1790, 'e', .9]].forEach(([x0, tip, ph], i) => { const o = { x: x0 - yol, y: zy + 4, boy: 420, f: -1, poz: 'yuru', faz: yol / 300 + ph, go: 1 };
    const k = tip === 'k' ? E_kesis(R, o) : D_kisi(R, { ...E_ER, yas: .42 + i * .03, ...o }); if (tip === 'e') E_omuzSerit(R, k, -1, i === 1 ? 'koyu' : 'acik', 1); ks.push(o.x); });
  // revak gölgesi (figürlerin önünde): `saklıyor`da kararır
  R.kat(4, 1, 0); E_dol(R, E_P.rect(-800, 380, 1840, zy - 380 + 40), 'rgb(22,16,12)', lerp(.0, .86, sk), 8);
}, { sakliyor: [600, 420, 700, 560], kusatiyor: [0, 160, 1920, 200] },
  [[0, { x: 1100, y: 560, z: 1.12 }], ['@sakliyor-0.35', { x: 1020, y: 560, z: 1.09 }], ['@sakliyor', { x: 1018, y: 560, z: 1.088 }, E.out3], ['@kusatiyor-0.35', { x: 980, y: 540, z: 1.03 }], ['@kusatiyor', { x: 978, y: 539, z: 1.028 }, E.out3], [1, { x: 970, y: 536, z: 1.0 }]]);

// P050 (208,62; 5,21 sn) yakın → geniş (P050+P051): sabah, Hipodrom girişinin kemeri; kemerin üstünde direksiz sarılı saçak (bayrak + direk yerine: darağacı ve bayrak okunmasın).
// `salı`da saçak rüzgârla açılır; `günü`nde kemerin altından iki arabanın tekerleği ve kum tozu geçer; 2,6 sn'de kemerden tribünlere vinç; `yüz`de iki tribün tepeye kadar dolar
const E_P50 = { ax: 960, ay: 940, aw: 300, au: 520 };
pf('P050', (R, st) => { const t = st.t, lt = t - st.at, sa = ey(st, 'sali', .6, E.io2), gu = clamp((t - E_(st, 'gunu')) / 1.3), yz = t - E_(st, 'yuz'), { ax, ay, aw, au } = E_P50;
  R.havuz(960, 200, 1700, { kar: .3, isi: .12, renk: '255,232,196' }); R.kenarIsik({ katlar: [3], d: 3, r: 1500, a: .5, x: 300, y: -300 });
  R.kat(0, .5, 0); R.tonGrad(E_P.rect(-1200, -1400, 4400, 1100), .66, .82, -1300, -500);
  // iki tribün (sol ve sağ blok), basamaklı; seyrek başlar, `yüz`de alttan tepeye sıra sıra dolar
  R.kat(1, .85, .4); for (const [x0, x1] of [[-1200, 760], [1160, 3200]]) { R.ton(E_P.rect(x0, -760, x1 - x0, 1100), .46, 1, { kw: 3 }); for (let k = 0; k < 15; k++) R.ton(E_P.rect(x0, -740 + k * 72, x1 - x0, 7), .36, 1, { kenar: false }); }
  { const fig = [], fig2 = []; for (let k = 0; k < 14; k++) for (const [x0, x1, sd] of [[-1150, 720, 0], [1200, 3150, 1]]) { const yy = -690 + k * 72, ys = 1 - (k / 14);
    for (const F of figurSirasi([[x0, yy], [x1, yy]], 13, 500 + k * 3 + sd, { sik: 2.1, yj: .5, bas: true, bosluk: .78 })) fig.push(F);
    const u = clamp((yz - ys * .55) / .12); if (u > 0) for (const F of figurSirasi([[x0, yy], [x1, yy]], 13, 700 + k * 3 + sd, { sik: 1.9, yj: .6, bas: true, bosluk: .08 })) fig2.push(F); }
    R.koyu({ l: fig.map(F => F.P) }, { pay: 2, payA: .3 }); if (fig2.length) R.koyu({ l: fig2.map(F => F.P) }, { pay: 2, payA: .3 }); }
  R.sis(.2, '226,214,190');
  // giriş kulesi + kemer (dolu taş); kemerin içinden pist kumu ve karşı tribün
  R.kat(2, 1, .6); R.ton(E_P.P(q => { q.rect(ax - 330, au - 240, 660, ay - au + 260); }), .5, 1, { kw: 4 }); for (let k = 0; k < 6; k++) R.cizgi(E_P.poly([[ax - 330, au - 200 + k * 90], [ax + 330, au - 200 + k * 90]], false), 2, .42, .5);
  const ag = E_kemer(ax - aw / 2, ay, aw, au); R.ton(ag, .78, 1, { kw: 3 }); R.klipYol(ag); R.ton(E_P.rect(ax - aw, au - 20, aw * 2, 260), .58, 1, { kenar: false }); { const fig = []; for (let k = 0; k < 4; k++) for (const F of figurSirasi([[ax - aw, au + 20 + k * 40], [ax + aw, au + 20 + k * 40]], 8, 60 + k, { sik: 2, yj: .4, bas: true })) fig.push(F); for (const F of fig) R.ton(F.P, .44, 1, { kenar: false }); }
  R.ton(E_P.rect(ax - aw, au + 200, aw * 2, 400), .76, 1, { kenar: false });
  // iki araba geçer (tekerlek: düz disk + kenar çentiği, ≤ 2 dönüş/sn; tel yok)
  if (gu > 0 && gu < 1) for (let i = 0; i < 2; i++) { const u = clamp(gu * 1.25 - i * .25), xx = lerp(ax - aw - 340, ax + aw + 340, u), yy = ay - 6; if (u <= 0 || u >= 1) continue;
    R.koyu({ l: [E_P.ell(xx, yy - 64, 64, 64), E_P.rect(xx - 120, yy - 170, 190, 80), ...[0, 1].map(j => E_P.poly([[xx + 90 + j * 60, yy - 180], [xx + 110 + j * 60, yy - 180], [xx + 100 + j * 60 + Math.sin(t * 12 + j) * 20, yy - 30], [xx + 86 + j * 60 + Math.sin(t * 12 + j) * 20, yy - 30]]))] }, { pay: 2, payA: .4 });
    const an = t * 2 * TAU; D_ust(R, E_P.ell(xx + Math.cos(an) * 46, yy - 64 + Math.sin(an) * 46, 8, 8), R.renk(.6)); E_toz(R, xx - 160, yy, 420, 120, .7 * (1 - u * .3), .6, t, 50 + i, .82); }
  R.klipBitir(); R.cizgi(ag, 12, .34, 1);
  // saçak: kemerin üstünde, direksiz; sarılı rulo soldan sağa açılır, üç sarkma (yatay bant; dikey çıta yok)
  R.kat(3, 1, .6); { const x0 = ax - 260, x1 = ax + 260, yb = au - 150, xr = lerp(x0 + 30, x1, sa), sw = Math.sin(t * 2.4) * 6 * sa;
    if (sa > .01) { R.ton(E_P.rect(x0, yb - 14, xr - x0, 26), .6, 1, { kw: 2 }); for (let i = 0; i < 3; i++) { const a = x0 + i * (x1 - x0) / 3, b = a + (x1 - x0) / 3; if (xr <= a + 10) continue; const bb = Math.min(b, xr), d = 70 * clamp((xr - a) / (b - a)); R.ton(E_P.P(q => { q.moveTo(a, yb + 10); q.quadraticCurveTo((a + bb) / 2 + sw, yb + 10 + d * 2, bb, yb + 10); q.closePath(); }), .66, 1, { kw: 2 }); } }
    R.ton(E_P.ell(xr, yb - 2, 20, 26), .5, 1, { kw: 2 }); }
}, { sali: [700, 300, 560, 140], gunu: [800, 560, 360, 380], yuz: [-200, -600, 2400, 800] },
  [[0, { x: 960, y: 660, z: 2.1 }], ['@sali-0.35', { x: 960, y: 640, z: 2.16 }], ['@sali', { x: 960, y: 639, z: 2.162 }, E.out3], ['@gunu-0.35', { x: 960, y: 690, z: 2.2 }], ['@gunu', { x: 960, y: 691, z: 2.202 }, E.out3], [.497, { x: 960, y: 700, z: 2.21 }], ['@yuz-0.1', { x: 960, y: 160, z: .74 }, E.io2], ['@yuz', { x: 960, y: 150, z: .735 }, E.out3], [1, { x: 960, y: 130, z: .72 }]]);
