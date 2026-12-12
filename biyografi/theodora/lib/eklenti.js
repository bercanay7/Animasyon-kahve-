// eklenti.js: Theodora bölüm eklentisi (ortak kitaplık biyografi/gorsel/lib/ değiştirilmedi; yeni motor değil, ressam sözleşmesinin üstünde set ve kâğıt dili).
// HIPO: Hipodrom setleri (TEPE yüksek eğik bakış, TRİBÜN loca arkasından, KUM düzeyi). KAGIT: ölüm dili (kaldırma + iz) ve noktalı boşluk.
// SAYFA: belge zemini + kodeks kenarı + kalem ucu + gölge kâğıdı. Hassasiyet: kanal/HASSASIYET.md + cekim.md Sabit 7 (kısa notlar satırlarda).
'use strict';
// ── küçük figür (kalabalık birimi): baş + omuz + gövde tek kesik; f yön; profil burnu bazen. s: baş yarıçapı (px)
function kucukFigur(x, y, s, r, o = {}) {
  const P = YOL, q = new Path2D(), h = s * (o.bas ? 2.5 + r() * .3 : o.oturan ? 3.4 : 5.2 + r() * 1.4), w = s * (1.45 + r() * .45), f = r() < .5 ? -1 : 1, by = y - h;
  q.addPath(P.sp([[x - w, y], [x - w * .95, by + s * 2.6], [x - w * .55, by + s * 1.7], [x - s * .35, by + s * 1.45], [x + s * .35, by + s * 1.45], [x + w * .55, by + s * 1.7], [x + w * .95, by + s * 2.6], [x + w, y]], true, .8));
  q.addPath(P.ell(x + f * s * .12, by + s * .6, s * .78, s * .92));
  if (r() < .45) { const nx = x + f * s * .82, ny = by + s * .62; q.addPath(P.poly([[nx - f * s * .1, ny - s * .2], [nx + f * s * .18, ny + s * .05], [nx - f * s * .1, ny + s * .18]])); }
  return { P: q, x, y, h, w };
}
// yol boyunca figür sırası (eğik tribün sıraları, kavis): pts dünya polyline; aralık düzensiz (eş aralıklı özdeş dizi yok: köle pazarı okuması)
function figurSirasi(pts, s, tohum = 1, o = {}) {
  const r = rng(tohum), out = []; let seg = 0, u = 0; const L = []; let top = 0;
  for (let i = 1; i < pts.length; i++) { const d = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); L.push(d); top += d; }
  let d = r() * s * 2;
  while (d < top) { let k = 0, a = d; while (k < L.length - 1 && a > L[k]) { a -= L[k]; k++; } const t = L[k] ? a / L[k] : 0, x = lerp(pts[k][0], pts[k + 1][0], t), y = lerp(pts[k][1], pts[k + 1][1], t);
    if (!o.bosluk || r() > o.bosluk) out.push(kucukFigur(x + (r() - .5) * s * .4, y + (r() - .5) * s * (o.yj ?? .5), s * (.9 + r() * .2), r, o)); else r();
    d += s * (o.sik ?? 2.4) * (.75 + r() * .6); }
  return out;
}
const yolMat = (P, m) => { const q = new Path2D(); q.addPath(P, m); return q; };

// ── KAGIT: ölüm dili (Sabit 4): kâğıt dikey kaldırılır, büyür, gölgesi uzar, yukarı çekilip çıkar; altında solmamış açık iz kalır ──
const KAGIT = (() => {
  // u: 0..1 kaldırma ilerlemesi (~1,0-1,2 sn). paths: Path2D listesi; taban [bx, by]: kâğıdın masaya değdiği yer (büyüme merkezi)
  // izKat: iz hangi katmana (zemin), ustKat: kalkan kâğıt hangi katmana. vIz: izin tonu (zemin + bir ton). Kaldırma bitince yalnız iz kalır.
  function kaldir(R, paths, taban, u, o = {}) {
    const [bx, by] = taban, vIz = o.vIz ?? .82;
    if (u > 0 && o.iz !== false) { R.kat(o.izKat ?? 1, o.izP ?? 1, 0); R.ton(paths[0], vIz, 0, { kenar: false }); const g = R.g(); g.save(); g.filter = `blur(${o.izBlur ?? 3}px)`; g.fillStyle = R.renk(vIz, o.izA ?? .7);
      if (o.izKlip) { g.beginPath(); g.rect(...o.izKlip); g.clip(); } for (const p of (o.izYol || paths)) g.fill(p); g.restore(); }
    if (u >= 1) return;
    const a = E.out2(clamp(u / .35)), b = E.in2(clamp((u - .3) / .7)), sc = 1 + .28 * a + .5 * b, ty = -b * (o.cik ?? 1100), gx = (o.golgeX ?? 34) * (a + b * 2), gy = (o.golgeY ?? 48) * (a + b * 2);
    const m = new DOMMatrix([sc, 0, 0, sc, bx - bx * sc, by - by * sc + ty]);
    R.kat(o.golgeKat ?? (o.izKat ?? 1), o.izP ?? 1, 0); const g = R.g(); g.save(); g.globalAlpha = .38 * (1 - b * .8); g.fillStyle = 'rgb(18,11,6)'; g.filter = `blur(${4 + 14 * (a + b)}px)`;
    for (const p of paths) g.fill(yolMat(p, new DOMMatrix([sc, 0, 0, sc, bx - bx * sc + gx, by - by * sc + ty * .35 + gy]))); g.restore();
    R.kat(o.ustKat ?? 6, 1, .6); const sol = o.solar ? 1 - E.in2(clamp((u - .45) / .55)) : 1; if (sol <= .01) return; const g2 = R.g(); R.koyu({ l: paths.map(p => yolMat(p, m)) }, { pay: o.pay ?? 4, payA: .45 * sol, renk: sol < 1 ? `rgba(24,19,15,${sol})` : undefined });
  }
  // noktalı kenarlı boşluk (P115: kesin olmayan ölüm): kum tonunda, beyaz değil
  function bosluk(R, P, v, a = 1) { R.ton(P, v, a, { kenar: false }); const g = R.g(); g.save(); g.globalAlpha = a; g.setLineDash([6, 9]); g.lineWidth = 3; g.strokeStyle = 'rgba(70,52,34,.7)'; g.stroke(P); g.restore(); }
  return { kaldir, bosluk };
})();

// ── HIPO: Hipodrom ──
const HIPO = (() => {
  const P = YOL;
  // TEPE: yüksek eğik bakış (oyun tahtası gibi masaya yatık sayfa). Arena U'su: sol uçta düz başlangıç (carceres), sağda yuvarlak uç (sphendone).
  // Geometri ekran-dünya: merkez (cx, cy), yarı uzunluk a, yarı derinlik b (eğik: b < a). o.tribun: 'dolu'|'soluk'; o.kum: kum tonu.
  const G = { cx: 900, cy: 600, a: 640, b: 175, tw: 150 };
  function uYol(dx = 0, dy = 0, g = G) { const { cx, cy, a, b } = g, x0 = cx - a - dx, xe = cx + a - b * 1.2; return P.P(q => { q.moveTo(x0, cy - b - dy); q.lineTo(xe, cy - b - dy); q.ellipse(xe, cy, b * 1.25 + dx * .7, b + dy, 0, -Math.PI / 2, Math.PI / 2); q.lineTo(x0, cy + b + dy); q.closePath(); }); }
  // tribün sırası yolu (polyline), k: kaçıncı sıra dışarı. yan: 'arka' (üst uzun kenar) | 'on' (alt) | 'kavis'
  function siraPts(k, yan, g = G) { const { cx, cy, a, b, tw } = g, d = 18 + k * 22, dy = 12 + k * 15, xe = cx + a - b * 1.2, x0 = cx - a + 30;
    if (yan === 'arka') return [[x0, cy - b - dy], [xe, cy - b - dy]];
    if (yan === 'on') return [[x0, cy + b + dy + k * 8], [xe, cy + b + dy + k * 8]];
    const pts = []; for (let i = 0; i <= 18; i++) { const an = -Math.PI / 2 + i / 18 * Math.PI; pts.push([xe + Math.cos(an) * (b * 1.25 + d * .9), cy + Math.sin(an) * (b + dy) + (an > 0 ? k * 8 * Math.sin(an) : 0)]); } return pts; }
  function tepe(R, t, o = {}) { const K_ = (k, p, g) => R.kat(k, o.p1 ? 1 : p, g);
    const g = { ...G, ...(o.g || {}) }, kum = o.kum ?? .74;
    // zemin: sayfanın kendisi (açık arşiv kâğıdı), dış duvar, tribün basamakları
    K_(0, .5, 0); R.ton(P.rect(-800, -600, 3600, 2400), .42, 1, { kenar: false });
    R.ton(uYol(g.tw + 70, g.tw * .82 + 40, g), .3, 1, { kw: 4 });
    for (let k = 7; k >= 0; k--) R.ton(uYol(30 + k * 22, 20 + k * 17, g), .5 + (k % 2) * .06, 1, { kenar: false });
    K_(1, .55, .5); R.ton(uYol(0, 0, g), kum, 1, { kw: 5 });
    // kum dokusu: tırmık izleri (yatık, kesişmez)
    const r = rng(41); for (let i = 0; i < 60; i++) { const x = g.cx - g.a + r() * g.a * 1.7, y = g.cy - g.b * .9 + r() * g.b * 1.8, l = 30 + r() * 80; R.cizgi(P.poly([[x, y], [x + l, y + 2]], false), 1.4, kum - .12, .35); }
    // spina: alçak uzun set, üstünde dikilitaş (sivri uç; tepede kütle yok) ve iki alçak kaide; dikilitaşın gölgesi kuma düşer
    const sy = g.cy, sx0 = g.cx - g.a * .62, sx1 = g.cx + g.a * .5;
    R.ton(P.rect(sx0, sy - 13, sx1 - sx0, 26), .52, 1, { kw: 3 }); R.ton(P.rect(sx0, sy - 13, sx1 - sx0, 8), .62, 1, { kenar: false });
    const ox = o.dikX ?? (g.cx - 40), oh = o.dikH ?? 150;
    R.ton(P.poly([[ox + 8, sy + 2], [ox + 200, sy + 46], [ox + 210, sy + 34], [ox + 20, sy - 6]]), kum - .22, .55, { kenar: false });   // gölge (güneş solda üstte)
    K_(2, .6, .8); R.koyu({ l: [P.rect(ox - 20, sy - 30, 40, 22), P.poly([[ox - 13, sy - 30], [ox - 7, sy - 30 - oh], [ox, sy - 42 - oh], [ox + 7, sy - 30 - oh], [ox + 13, sy - 30]])] }, { pay: 3, payA: .4 });
    for (const kx of [sx0 + 90, sx1 - 110]) R.koyu(P.rect(kx - 14, sy - 34, 28, 26), { pay: 3, payA: .4 });
    // kathisma (imparator locası): arka tribünün ortasında dolu taş blok + çatı (kemerli; haç ve hale yok)
    const kx = o.locaX ?? g.cx + 60, ky = g.cy - g.b - 40;
    K_(1, .55); R.ton(P.rect(kx - 70, ky - 120, 140, 104), .36, 1, { kw: 3 }); R.ton(P.poly([[kx - 82, ky - 120], [kx, ky - 158], [kx + 82, ky - 120]]), .3, 1, { kw: 3 }); R.ton(P.rect(kx - 70, ky - 34, 140, 22), .56, 1, { kenar: false });
    // tribün kalabalığı: sıra sıra küçük figürler (kıpırtısız baş dokusu); soluk: ton + sis, dolu: siyah kâğıt
    const kat = o.tribun === 'yok' ? null : 3; if (kat == null) return;
    K_(kat, .6, o.tribun === 'soluk' ? 0 : .5);
    const fig = [], s0 = o.figS ?? 7;
    for (let k = 0; k < 6; k++) for (const yan of ['arka', 'kavis', 'on']) { if (k >= 4 && (o.ekSira ?? 1) < (k === 4 ? .1 : .55)) continue;
      for (const F of figurSirasi(siraPts(k, yan, g), s0 * (yan === 'on' ? 1.15 + k * .06 : 1 - k * .03), 100 + k * 7 + (yan === 'arka' ? 0 : yan === 'on' ? 50 : 90), { sik: 2.3, yj: .3, bas: true, bosluk: .12 })) { if (yan === 'arka' && Math.abs(F.x - kx) < 90) continue; fig.push(F); } }
    // ön tribünün baş dokusu kumun önünde kalır, arka tribün arkasında (sıra: arka önce)
    if (o.tribun === 'soluk') { for (const F of fig) R.ton(F.P, .4, 1, { kenar: false }); R.sis(.42, '214,198,170'); }
    else { for (const F of fig) R.ton(F.P, o.tribunV ?? .2, 1, { kenar: false }); }
  }
  // kum kümesi: kumun üstünde bir öbek ayakta figür (tek kâğıt). Döner: { paths, taban }
  function kume(cx, cy, n, s, tohum) { const r = rng(tohum), paths = []; let minY = cy;
    const iz = [];
    for (let i = 0; i < n; i++) { const a = r() * TAU, d = Math.sqrt(r()), x = cx + Math.cos(a) * d * s * n * .5, y = cy + Math.sin(a) * d * s * n * .18; const F = kucukFigur(x, y, s * (.9 + r() * .2), r); paths.push(F.P); iz.push(P.ell(x, y - s * .2, F.w * 1.15, s * .75)); }
    return { paths, iz, taban: [cx, cy + s * n * .2] }; }
  // tek figürün taban izi (yandan): figür tabanının genişliğinde yatık, kenarı düzensiz leke (insan biçimi değil)
  function tabanIz(x, y, w, h, tohum = 3) { const r = rng(tohum), pts = []; for (let i = 0; i < 14; i++) { const a = i / 14 * TAU, q = .82 + r() * .3; pts.push([x + Math.cos(a) * w * q, y + Math.sin(a) * h * q]); } return P.sp(pts, true, .9); }
  // duman perdesi: kumun üstünden yatay akan soluk şeritler; a 0..1 (çekilince 0)
  function dumanPerde(R, t, y0, y1, a, tohum = 3) { if (a <= 0) return; const r = rng(tohum);
    for (let i = 0; i < 7; i++) { const yy = lerp(y0, y1, (i + .5) / 7) + Math.sin(t * .6 + i) * 10, xx = ((t * (30 + r() * 30) + r() * 2000) % 2600) - 600, w = 900 + r() * 700, h = 60 + r() * 60;
      const pts = Array.from({ length: 12 }, (_, j) => { const an = j / 12 * TAU, q = .7 + r() * .5; return [xx + Math.cos(an) * w * .5 * q, yy + Math.sin(an) * h * q]; });
      R.ton(P.sp(pts, true, .9), .62, .5 * a, { kenar: false }); } }
  // KUM DÜZEYİ: uzak tribün (soluk ya da dolu) + kum zemini; ufuk zy
  function kumDuzey(R, t, o = {}) { const K_ = (k, p, g) => R.kat(k, o.p1 ? 1 : p, g); const zy = o.zy ?? 640;
    K_(0, .3, 0); R.ton(P.rect(-800, -600, 3600, 2400), .5, 1, { kenar: false });
    // arka tribün duvarı: basamaklı, kemer dizisi; üstünde baş dokusu
    R.ton(P.rect(-800, zy - 330, 3600, 340), .4, 1, { kenar: false }); for (let k = 0; k < 6; k++) R.ton(P.rect(-800, zy - 330 + k * 48, 3600, 6), .32, 1, { kenar: false });
    const fig = []; for (let k = 0; k < 6; k++) for (const F of figurSirasi([[-700, zy - 300 + k * 48], [2700, zy - 300 + k * 48]], 9 + k * .6, 300 + k, { sik: 2.1, yj: .2 })) fig.push(F);
    if (o.tribun === 'soluk') { for (const F of fig) R.ton(F.P, .36, 1, { kenar: false }); }
    else if (o.tribun !== 'yok') R.koyu({ l: fig.map(F => F.P) }, { pay: 2, payA: .3 });
    R.ton(P.rect(-800, zy - 30, 3600, 34), .46, 1, { kw: 3 });   // parapet duvarı (dolu taş)
    R.sis(o.tribun === 'soluk' ? .5 : .25, '214,198,170');
    K_(1, .7, .4); R.ton(P.rect(-800, zy, 3600, 1400), o.kum ?? .74, 1, { kenar: false });
    const r = rng(7); for (let i = 0; i < 40; i++) { const y = zy + 20 + r() * 420, x = -200 + r() * 2300, l = 40 + r() * 120 * (y - zy) / 300; R.cizgi(P.poly([[x, y], [x + l, y + 1]], false), 1.2 + (y - zy) / 300, (o.kum ?? .74) - .12, .35); }
  }
  // rüzgârla sürüklenen kum tozu (küçük alan): ince yatık çizgiler
  function kumTozu(R, t, y0, y1, a = .5) { const r = rng(17); for (let i = 0; i < 26; i++) { const x = ((t * (90 + r() * 60) + r() * 2400) % 2600) - 300, y = lerp(y0, y1, r()), l = 30 + r() * 60; R.cizgi(P.poly([[x, y], [x + l, y - 3]], false), 2, .86, a * (.4 + r() * .6)); } }
  // flama (eğik sopa + bez): desen 'cizgili' (Yeşiller: açık, üç kalın şerit) | 'duz' (Maviler: koyu, desensiz). a: sopa açısı (dikeyden, ≥ .3 eğik)
  function flama(R, x, y, L, a, desen, t, u = 1, o = {}) { const tx = x + Math.sin(a) * L, ty = y - Math.cos(a) * L, fw = L * .55 * u, fh = L * .34, dal = Math.sin(t * 3 + x) * fh * .12;
    R.koyu(P.poly([[x - 3, y], [x + 3, y], [tx + 3, ty], [tx - 3, ty]]), { pay: 2, payA: .4 }); if (u <= 0) return;
    const yon = o.yon ?? 1, p0 = [tx, ty], p1 = [tx + yon * fw, ty + dal], p2 = [tx + yon * fw, ty + fh + dal], p3 = [tx, ty + fh];
    const bez = desen === 'cizgili' && o.kirlangic ? P.poly([p0, p1, [tx + yon * fw * .72, ty + fh * .5 + dal], p2, p3]) : P.poly([p0, p1, p2, p3]);
    if (desen === 'duz') { R.ton(bez, .16, 1, { kw: 3 }); return; }
    R.ton(bez, .86, 1, { kw: 3 }); const g = R.g(); g.save(); g.clip(bez); g.fillStyle = R.renk(.3); for (let k = 0; k < 3; k++) { const yy = ty + fh * (.12 + k * .3) + dal * .5; g.beginPath(); g.moveTo(tx - 5, yy); g.lineTo(tx + yon * fw + 5, yy + dal * .5); g.lineTo(tx + yon * fw + 5, yy + dal * .5 + fh * .14); g.lineTo(tx - 5, yy + fh * .14); g.closePath(); g.fill(); } g.restore(); }
  // araba (quadriga, küçük): kutu + tekerlek + iki at kütlesi; f yön; faz bacak döngüsü (≤ 2/sn)
  function araba(R, x, y, s, f, faz, desen) { const q = []; q.push(P.rect(x - s * .5, y - s * .55, s, s * .5)); q.push(P.ell(x - s * .1 * f, y - s * .12, s * .28, s * .28));
    for (let k = 0; k < 2; k++) { const ax = x + f * s * (1.1 + k * .2), ay = y - s * .55 - k * s * .1, b = Math.sin(faz * TAU + k) * .25; q.push(P.sp([[ax - s * .5 * f, ay - s * .1], [ax + s * .3 * f, ay - s * .25], [ax + s * .55 * f, ay - s * .65], [ax + s * .75 * f, ay - s * .55], [ax + s * .5 * f, ay], [ax - s * .5 * f, ay + s * .1]], true, .8));
      for (const lb of [-.35, .3]) q.push(P.poly([[ax + lb * s * f, ay], [ax + (lb + b * (lb > 0 ? 1 : -1)) * s * f, ay + s * .45], [ax + (lb + .06 + b * (lb > 0 ? 1 : -1)) * s * f, ay + s * .45], [ax + (lb + .1) * s * f, ay]])); }
    R.koyu({ l: q }, { pay: 2, payA: .4 }); const g = R.g(); if (desen === 'cizgili') R.ton(P.rect(x - s * .44, y - s * .48, s * .88, s * .1), .86, 1, { kenar: false }); }
  // ayı (yan profil, dört ayak; faz yürüyüş); boy s
  function ayi(R, x, y, s, f, faz) { const b = Math.sin(faz * TAU) * .08, q = [];
    q.push(P.sp([[x - .55 * s * f, y - .3 * s], [x - .5 * s * f, y - .62 * s], [x - .1 * s * f, y - .7 * s], [x + .3 * s * f, y - .66 * s], [x + .5 * s * f, y - .55 * s], [x + .78 * s * f, y - .6 * s], [x + .86 * s * f, y - .5 * s], [x + .8 * s * f, y - .4 * s], [x + .5 * s * f, y - .3 * s]], true, .8));
    q.push(P.ell(x + .74 * s * f, y - .66 * s, .05 * s, .05 * s));
    for (const [lx, ph] of [[-.45, 0], [-.3, .5], [.25, .5], [.4, 0]]) { const sw = Math.sin(faz * TAU + ph * TAU) * .08 * s; q.push(P.poly([[x + lx * s * f - .07 * s, y - .35 * s], [x + lx * s * f + .07 * s, y - .35 * s], [x + lx * s * f + .07 * s + sw, y], [x + lx * s * f - .09 * s + sw, y]])); }
    R.koyu({ l: q }, { pay: 4, payA: .5 }); }
  // baklava örgü kafes (dikey çubuk yok: film şeridi okunmaz)
  function kafes(R, x, y, w, h, v = .26) { const g = R.g(); R.ton(P.rect(x - 14, y - h - 14, w + 28, 18), v, 1, { kw: 3 }); R.ton(P.rect(x - 14, y - 4, w + 28, 18), v, 1, { kw: 3 });
    g.save(); g.beginPath(); g.rect(x, y - h, w, h); g.clip(); g.strokeStyle = R.renk(v); g.lineWidth = 6; const d = 70; for (let k = -h; k < w + h; k += d) { g.beginPath(); g.moveTo(x + k, y - h); g.lineTo(x + k + h, y); g.stroke(); g.beginPath(); g.moveTo(x + k + h, y - h); g.lineTo(x + k, y); g.stroke(); } g.restore();
    R.ton(P.rect(x - 14, y - h - 14, 22, h + 28), v, 1, { kw: 3 }); R.ton(P.rect(x + w - 8, y - h - 14, 22, h + 28), v, 1, { kw: 3 }); }
  // loca parapeti (dolu taş, ön plan): üst kenarı y
  function parapet(R, y, v = .22) { R.ton(P.P(q => { q.rect(-400, y, 2800, 800); }), v, 1, { kw: 5 }); R.ton(P.rect(-400, y, 2800, 26), v + .14, 1, { kenar: false }); }
  // sayaç çentik dizisi (eğik)
  function centik(R, x, y, n, h = 60) { for (let i = 0; i < n; i++) { const xx = x + i * 22 + Math.floor(i / 7) * 26; R.cizgi(P.poly([[xx, y], [xx + 14, y - h]], false), 5, .18, .9); } }
  return { G, tepe, kume, tabanIz, dumanPerde, kumDuzey, kumTozu, flama, araba, ayi, kafes, parapet, centik, uYol, siraPts };
})();

// ── SAYFA: belge zemini + kodeks kenarı + kalem ucu + gölge kâğıdı (Sabit 4-5) ──
const YAZI_KIRP = [70, 560, 540, 250];   // yazi_ornegi.jpg: yalnız alt-sol kıvrımlar (el ve okunur satır dışarıda)
const SAYFA = (() => {
  const P = YOL;
  // belge zemini: açık kâğıt + gerçek el yazısı malzemesi (çarpma, silik) + silik satırlar
  function zemin(R, x, y, w, h, a = 1, o = {}) { R.ton(P.rect(x, y, w, h), o.v ?? .86, a, { kw: 5 }); if (a <= .02) return;
    for (let i = 0; i * 540 < w; i++) for (let j = 0; j * 250 < h; j++) R.resim('yazi', YAZI_KIRP, P.rect(x, y, w, h), [x + i * 540, y + j * 250, 540, 250], { mod: 'multiply', a: .3 * a }); BSET.belge(R, x + 40, y + 20, w - 80, h - 40, { a: .18 * a, tohum: o.tohum || 5 }); }
  // kodeks kenarı: koyu, lekeli, ip dikişli sol kenar (sayfanın solunda dikey şerit) + sarkan ip ucu
  function kodeksKenar(R, x, y, h, t, o = {}) { const w = o.w ?? 120, r = rng(o.tohum || 12);
    R.ton(P.sp([[x - w, y - 20], [x + 6, y - 10], [x + 14, y + h * .3], [x + 4, y + h * .6], [x + 12, y + h + 10], [x - w, y + h + 20]], true, .6), .18, 1, { kw: 4 });
    for (let i = 0; i < 9; i++) { const ly = y + r() * h, lx = x - r() * w * .8; R.ton(P.ell(lx, ly, 10 + r() * 30, 8 + r() * 20, r()), .1, .7, { kenar: false }); }   // mürekkep lekesi
    for (let i = 0; i < 7; i++) { const yy = y + 60 + i * (h - 120) / 6; R.ton(P.ell(x - 30, yy, 7, 7), .04, 1, { kenar: false }); R.cizgi(P.poly([[x - 30, yy], [x - 30, yy + (h - 120) / 12]], false), 4, .62, .9); }   // dikiş delikleri + ip
    const sw = Math.sin(t * 1.3) * 8; R.cizgi(P.sp([[x - 30, y + h - 60], [x - 44 + sw, y + h + 40], [x - 30 + sw * 1.5, y + h + 120]], false, .8), 4, .62, .9); }
  // kalem ucu (tüy; el yok): uç (ux, uy), u: yazma ilerlemesi
  function kalem(R, ux, uy, o = {}) { const L = o.L ?? 520, a = o.a ?? -.9;
    const bx = ux + Math.cos(a) * L, by = uy + Math.sin(a) * L; R.koyu(P.poly([[ux, uy], [ux + 6, uy - 14], [bx + 4, by], [bx - 4, by + 4], [ux - 5, uy - 10]]), { pay: 2, payA: .4 });
    R.ton(P.sp([[ux + Math.cos(a) * L * .35, uy + Math.sin(a) * L * .35], [bx + 40, by - 60], [bx + 10, by - 10], [bx - 50, by + 30], [ux + Math.cos(a) * L * .3 - 10, uy + Math.sin(a) * L * .3 + 14]], true, .8), .8, 1, { kw: 3 }); }
  // akan yazı satırı: x..x+w boyunca u kadar
  function satir(R, x, y, w, u, v = .16) { if (u <= 0) return; const pts = []; for (let xx = 0; xx < w * u; xx += 9) pts.push([x + xx, y - 8 + Math.sin(xx * .09 + y) * 6]); if (pts.length > 1) R.cizgi(P.sp(pts, false, .6), 3, v, .9); }
  function masa(R, x, y, w, h, v = .2) { R.ton(P.P(q => { q.rect(-1600, -1200, 5200, 3600); q.moveTo(x, y); q.lineTo(x, y + h); q.lineTo(x + w, y + h); q.lineTo(x + w, y); q.closePath(); }), v, 1, { kw: 6 }); }
  return { zemin, kodeksKenar, kalem, satir, masa };
})();
