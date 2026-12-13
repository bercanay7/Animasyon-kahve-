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
  if (o.kol && r() < o.kol) { const ka = f * (.45 + r() * .5), sx = x + f * w * .7, sy = by + s * 2.2, L = s * (2.2 + r()); q.addPath(P.poly([[sx - s * .18, sy], [sx + s * .18, sy], [sx + Math.sin(ka) * L + s * .14, sy - Math.cos(ka) * L], [sx + Math.sin(ka) * L - s * .14, sy - Math.cos(ka) * L]])); }   // Neon 3: seyrek eğik kol (saf düzenini bozar)
  return { P: q, x, y, h, w };
}
// yol boyunca figür sırası (eğik tribün sıraları, kavis): pts dünya polyline; aralık düzensiz (eş aralıklı özdeş dizi yok: köle pazarı okuması)
function figurSirasi(pts, s, tohum = 1, o = {}) {
  const r = rng(tohum), out = []; let seg = 0, u = 0; const L = []; let top = 0;
  for (let i = 1; i < pts.length; i++) { const d = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); L.push(d); top += d; }
  let d = r() * s * 2;
  while (d < top) { let k = 0, a = d; while (k < L.length - 1 && a > L[k]) { a -= L[k]; k++; } const t = L[k] ? a / L[k] : 0, x = lerp(pts[k][0], pts[k + 1][0], t), y = lerp(pts[k][1], pts[k + 1][1], t);
    if (!o.bosluk || r() > o.bosluk) out.push(kucukFigur(x + (r() - .5) * s * .6, y + (r() - .5) * s * (o.yj ?? .5), s * (.75 + r() * .5), r, o)); else r();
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
      if (o.izKlip) { g.beginPath(); g.rect(...o.izKlip); g.clip(); } for (const p of (o.izYol || paths)) g.fill(p); g.restore();
      if (o.izKenar) { const g2 = R.g(); g2.save(); g2.strokeStyle = R.renk(o.izKenar, .7); g2.lineWidth = 2.2; for (const p of (o.izYol || paths)) g2.stroke(p); g2.restore(); } }
    if (u >= 1) return;
    const a = E.out2(clamp(u / .35)), b = E.in2(clamp((u - .3) / .7)), sc = 1 + .28 * a + .5 * b, ty = -b * (o.cik ?? 1100), gx = (o.golgeX ?? 34) * (a + b * 2), gy = (o.golgeY ?? 48) * (a + b * 2);
    const m = new DOMMatrix([sc, 0, 0, sc, bx - bx * sc, by - by * sc + ty]);
    R.kat(o.golgeKat ?? (o.izKat ?? 1), o.izP ?? 1, 0); const g = R.g(); g.save(); g.globalAlpha = .32 * (1 - b * .8); g.fillStyle = 'rgb(18,11,6)'; g.filter = `blur(${o.golgeBlur ?? (2 + 5 * (a + b))}px)`;   // tur 05: büyük bulanık gölge patlama/çatışma okunuyordu
    for (const p of paths) g.fill(yolMat(p, new DOMMatrix([sc, 0, 0, sc, bx - bx * sc + gx, by - by * sc + ty * .35 + gy]))); g.restore();
    R.kat(o.ustKat ?? 6, 1, .6); const sol = o.solar ? 1 - E.in2(clamp((u - .45) / .55)) : 1; if (sol <= .01) return; const g2 = R.g(); R.koyu({ l: paths.map(p => yolMat(p, m)) }, { pay: o.pay ?? 4, payA: .45 * sol, renk: sol < 1 ? `rgba(24,19,15,${sol})` : undefined });
  }
  // noktalı kenarlı boşluk (P115: kesin olmayan ölüm): kum tonunda, beyaz değil
  function bosluk(R, P, v, a = 1) { R.ton(P, v, a, { kenar: false }); const g = R.g(); g.save(); g.globalAlpha = a; g.setLineDash([6, 9]); g.lineWidth = 3; g.strokeStyle = 'rgba(70,52,34,.7)'; g.stroke(P); g.restore(); }
  // YATMA (merkez kararı, 13 Aralık; Sabit 4: bütün filmin ölüm dili). u: 0..1 (sözcüğe bağlı, 0,4-0,6 sn). Kâğıt tabanına doğru yatar (dikey ölçek 1 → 0, taban sabit),
  // net ve saydamsız; iz (tek parça, açık kâğıt tonu) altta belirir. o.iz: iz yolu (tek Path2D; tabanIz); o.izKat/o.ustKat katmanlar; o.vIz iz tonu; o.yan: yandan bakışta hafif yana yatış (radyan)
  function yat(R, paths, taban, u, o = {}) { const [bx, by] = taban;
    // iz (merkez, 13 Aralık; üçüncü tekrarda yöntem değişti: oval ya da yırtık leke küçük boyda su birikintisi okunuyordu): kümenin kendi siluetinin kâğıttan kesilip alınmış boşluğu.
    // Baş-omuz dış hattı aynen, içi açık kâğıt, kenarı ince koyu çizgi. o.izTaban: eski taban izi (yandan tek figür; ayakta hayalet okunmasın diye)
    if (u > 0) { const A = E.out2(clamp(u * 1.4)); R.kat(o.izKat ?? 1, o.izP ?? 1, 0);
      if (o.izTaban && o.iz) R.ton(o.iz, o.vIz ?? .94, A, { kw: 2 });
      else { const g = R.g(); R.ton(YOL.rect(0, 0, 1, 1), .5, 0); g.save(); g.globalAlpha = A; g.strokeStyle = 'rgb(46,34,24)'; g.lineWidth = 2 * (o.izCizgi ?? 2); g.lineJoin = 'round'; for (const q of paths) g.stroke(q); g.fillStyle = R.renk(o.vIz ?? .82); for (const q of paths) g.fill(q); g.restore(); } }   /* önce kalın kontur, sonra dolgu: yalnız birleşik dış hat kalır (iç çizgiler karalama okunuyordu); zeminden bir ton açık */
    if (u >= 1) return; const k = E.io2(u), sy = 1 - k, sk = (o.yan ?? 0) * k, m = new DOMMatrix([1, 0, sk, sy, -sk * by, by - by * sy]);
    R.kat(o.ustKat ?? 4, o.ustP ?? 1, .7); R.koyu({ l: paths.map(q => yolMat(q, m)) }, { pay: o.pay ?? 2, payA: .4 }); }
  return { kaldir, bosluk, yat };
})();

// ── HIPO: Hipodrom ──
const HIPO = (() => {
  const P = YOL;
  // TEPE: yüksek eğik bakış (oyun tahtası gibi masaya yatık sayfa). Arena U'su: sol uçta düz başlangıç (carceres), sağda yuvarlak uç (sphendone).
  // Geometri ekran-dünya: merkez (cx, cy), yarı uzunluk a, yarı derinlik b (eğik: b < a). o.tribun: 'dolu'|'soluk'; o.kum: kum tonu.
  const G = { cx: 900, cy: 600, a: 640, b: 220, tw: 150 };
  function uYol(dx = 0, dy = 0, g = G) { const { cx, cy, a, b } = g, x0 = cx - a - dx, xe = cx + a - b * 1.2; return P.P(q => { q.moveTo(x0, cy - b - dy); q.lineTo(xe, cy - b - dy); q.ellipse(xe, cy, b * 1.25 + dx * .7, b + dy, 0, -Math.PI / 2, Math.PI / 2); q.lineTo(x0, cy + b + dy); q.closePath(); }); }
  // tribün sırası yolu (polyline), k: kaçıncı sıra dışarı. yan: 'arka' (üst uzun kenar) | 'on' (alt) | 'kavis'
  function siraPts(k, yan, g = G) { const { cx, cy, a, b, tw } = g, d = 18 + k * 22, dy = 12 + k * 19, xe = cx + a - b * 1.2, x0 = cx - a + 30;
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
    const ox = o.dikX ?? (sx0 + 70), oh = o.dikH ?? 150;
    // (dikilitaşın kumdaki uzun gölgesi kalktı: yakın kadrajda eğik çubuk okunuyordu; Neon 2)
    K_(2, .6, .8); { const kh = oh * .5; R.ton(P.rect(ox - 34, sy - 30, 68, 22), .3, 1, { kw: 3 }); R.ton(P.rect(ox - 26, sy - 40, 52, 12), .36, 1, { kw: 2 });   // geniş, iki kademeli kaide
      R.ton(P.poly([[ox - 17, sy - 40], [ox - 12, sy - 40 - kh], [ox + 12, sy - 40 - kh], [ox + 17, sy - 40]]), .34, 1, { kw: 3 }); R.ton(P.poly([[ox + 4, sy - 40], [ox + 6, sy - 40 - kh], [ox + 12, sy - 40 - kh], [ox + 17, sy - 40]]), .27, 1, { kenar: false });   // kalın gövde (taş tonu, gölgeli yüz)
      R.ton(P.poly([[ox - 13, sy - 40 - kh], [ox, sy - 40 - kh - 20], [ox + 13, sy - 40 - kh]]), .4, 1, { kw: 3 }); }   // küçük ama belirgin piramidyon (Neon sesli kanca: küt tepe mezar taşı, sivri uzun tepe minare okunuyordu; Theodosius dikilitaşı gibi orta yol)
    R.kat(1, o.p1 ? 1 : .55); R.ton(P.ell(sx1 - 160, sy, 90, 16), .4, 1, { kw: 3 }); R.ton(P.ell(sx1 - 160, sy, 70, 10), .32, 1, { kenar: false });   // Neon v4: koyu su tonu (açık havuz yırtık izle karışıyordu; iz krem, havuz koyu)   // alçak oval havuz (spinada; dikey anıt değil)
    // kathisma (imparator locası): arka tribünün ortasında dolu taş blok + çatı (kemerli; haç ve hale yok)
    const kx = o.locaX ?? g.cx + 60, ky = g.cy - g.b - 40;
    K_(1, .55); R.ton(P.rect(kx - 70, ky - 120, 140, 104), .36, 1, { kw: 3 }); R.ton(P.poly([[kx - 82, ky - 120], [kx, ky - 158], [kx + 82, ky - 120]]), .3, 1, { kw: 3 }); R.ton(P.rect(kx - 70, ky - 34, 140, 22), .56, 1, { kenar: false });
    // tribün kalabalığı: sıra sıra küçük figürler (kıpırtısız baş dokusu); soluk: ton + sis, dolu: siyah kâğıt
    const kat = o.tribun === 'yok' ? null : 3; if (kat == null) return;
    K_(kat, .6, o.tribun === 'soluk' ? 0 : .5);
    const fig = [], s0 = o.figS ?? 7;
    for (let k = 0; k < 6; k++) for (const yan of ['arka', 'kavis', 'on']) { if (k >= 4 && (o.ekSira ?? 1) < (k === 4 ? .1 : .55)) continue;
      for (const F of figurSirasi(siraPts(k, yan, g), s0 * (yan === 'on' ? 1.15 + k * .06 : 1 - k * .03), 100 + k * 7 + (yan === 'arka' ? 0 : yan === 'on' ? 50 : 90), { sik: 2.0 + ((k * 7 + 3) % 4) * .3, yj: 1.1, bas: true, bosluk: .26, kol: .05 })) { if (yan === 'arka' && Math.abs(F.x - kx) < 90) continue; fig.push(F); } }
    // ön tribünün baş dokusu kumun önünde kalır, arka tribün arkasında (sıra: arka önce)
    for (let k = 0; k < 6; k++) for (const yan of ['arka', 'kavis', 'on']) { const pts = siraPts(k, yan, g), rr = rng(300 + k * 3 + yan.length);   // basamak kenarı: koyu gölge + açık kâğıt kenarı, kavis boyunca kırık parçalar (Neon sesli kanca: düz sıralar küçük boyda saf okunuyordu)
      const parca = []; let cur = [];
      const dense = []; for (let i = 0; i < pts.length - 1; i++) { const [x0, y0] = pts[i], [x1, y1] = pts[i + 1], n = Math.max(1, Math.round(Math.hypot(x1 - x0, y1 - y0) / 40)); for (let j = 0; j < n; j++) dense.push([lerp(x0, x1, j / n), lerp(y0, y1, j / n)]); } dense.push(pts[pts.length - 1]);
      for (const [x, y] of dense) { if (rr() < .09 && cur.length > 2) { parca.push(cur); cur = []; continue; } cur.push([x, y + 3 + (rr() - .5) * 3]); } if (cur.length > 1) parca.push(cur);
      for (const c of parca) { R.cizgi(P.poly(c.map(([x, y]) => [x, y + 2]), false), 5.5, .2, .75); R.cizgi(P.poly(c.map(([x, y]) => [x, y - 2]), false), 2, .82, .7); } }
    if (o.tribun === 'soluk') { for (const F of fig) R.ton(F.P, .4, 1, { kenar: false }); R.sis(.42, '214,198,170'); }
    else { for (const F of fig) R.ton(F.P, o.tribunV ?? .2, 1, { kenar: false }); }
  }
  // kum kümesi: kumun üstünde bir öbek ayakta figür (tek kâğıt). Döner: { paths, taban }
  function kume(cx, cy, n, s, tohum) { const r = rng(tohum), paths = []; let minY = cy;
    const iz = [];
    for (let i = 0; i < n; i++) { const a = r() * TAU, d = Math.sqrt(r()), x = cx + Math.cos(a) * d * s * n * .5, y = cy + Math.sin(a) * d * s * n * .18; const F = kucukFigur(x, y, s * (.9 + r() * .2), r); paths.push(F.P); iz.push(P.ell(x, y - s * .2, F.w * 1.15, s * .75)); }
    return { paths, iz, taban: [cx, cy + s * n * .2] }; }
  // tek figürün taban izi (yandan): figür tabanının genişliğinde yatık, kenarı düzensiz leke (insan biçimi değil)
  function tabanIz(x, y, w, h, tohum = 3) { const r = rng(tohum), pts = []; for (let i = 0; i < 30; i++) { const a = i / 30 * TAU, q = .86 + r() * .14 + (i % 2 ? -.06 : .04); pts.push([x + Math.cos(a) * w * q, y + Math.sin(a) * h * q]); } return P.poly(pts); }   // yırtık kâğıt kenarı (merkez: bulut/su birikintisi okunmasın)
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
    // merkez (Neon B–D v1, 13 Aralık; bayrak kuralı esnemez): çizgili flama küçük boyda ülke bayrağı okunuyordu. Çizgi yok, çerçevesiz düz kumaş, uçları dalgalı;
    // Yeşiller açık tonlu kırlangıç kuyruğu, Maviler koyu tonlu düz uç (ton ve biçim farkı, renk yok)
    const yon = o.yon ?? 1, n = 8, ust = [], alt = [];
    for (let i = 0; i <= n; i++) { const v = i / n, w = Math.sin(t * 3 + x + v * 4) * fh * .09 * v; ust.push([tx + yon * fw * v, ty + w + dal * v]); alt.push([tx + yon * fw * v, ty + fh * (1 - .12 * v) + w + dal * v]); }
    const uc = desen === 'cizgili' ? [[tx + yon * fw * .78, ty + fh * .47 + dal]] : [];
    R.ton(P.sp([...ust, ...uc, ...alt.reverse()], true, .5), desen === 'duz' ? .22 : .8, 1, { kenar: false }); }
  // araba (quadriga, küçük): kutu + tekerlek + iki at kütlesi; f yön; faz bacak döngüsü (≤ 2/sn)
  function araba(R, x, y, s, f, faz, desen) { const q = []; q.push(P.rect(x - s * .5, y - s * .55, s, s * .5)); q.push(P.ell(x - s * .1 * f, y - s * .12, s * .28, s * .28));
    for (let k = 0; k < 2; k++) { const ax = x + f * s * (1.1 + k * .2), ay = y - s * .55 - k * s * .1, b = Math.sin(faz * TAU + k) * .25; q.push(P.sp([[ax - s * .5 * f, ay - s * .1], [ax + s * .3 * f, ay - s * .25], [ax + s * .55 * f, ay - s * .65], [ax + s * .75 * f, ay - s * .55], [ax + s * .5 * f, ay], [ax - s * .5 * f, ay + s * .1]], true, .8));
      for (const lb of [-.35, .3]) q.push(P.poly([[ax + lb * s * f, ay], [ax + (lb + b * (lb > 0 ? 1 : -1)) * s * f, ay + s * .45], [ax + (lb + .06 + b * (lb > 0 ? 1 : -1)) * s * f, ay + s * .45], [ax + (lb + .1) * s * f, ay]])); }
    R.koyu({ l: q }, { pay: 2, payA: .4 }); const g = R.g(); if (desen === 'cizgili') R.ton(P.rect(x - s * .44, y - s * .48, s * .88, s * .1), .86, 1, { kenar: false }); }
  // ayı (yan profil, dört ayak; faz yürüyüş); boy s
  // ayı (merkez, Neon B–D v1: eski siluette burun kopuktu): C bölümünün çift kulaklı gölge siluetiyle aynı geometri
  function ayiYol(x, y, s, f, faz = 0) { const q = [], X = v => x + v * s * f, Y = v => y - v * s;
    q.push(P.sp([[X(-.62), Y(.34)], [X(-.66), Y(.52)], [X(-.52), Y(.68)], [X(-.22), Y(.74)], [X(.08), Y(.82)], [X(.3), Y(.76)], [X(.46), Y(.64)], [X(.52), Y(.46)], [X(.36), Y(.32)], [X(0), Y(.3)], [X(-.36), Y(.32)]], true, .8));
    q.push(P.ell(X(.62), Y(.6), .17 * s, .15 * s)); q.push(P.sp([[X(.7), Y(.66)], [X(.9), Y(.58)], [X(.97), Y(.52)], [X(.92), Y(.47)], [X(.7), Y(.5)]], true, .7));
    q.push(P.ell(X(.55), Y(.76), .06 * s, .055 * s)); q.push(P.ell(X(.68), Y(.75), .05 * s, .05 * s));
    for (const [lx, ph] of [[-.5, 0], [-.3, .5], [.18, .5], [.36, 0]]) { const sw = Math.sin(faz * TAU + ph * TAU) * .06 * s; q.push(P.sp([[X(lx - .08), Y(.4)], [X(lx + .08), Y(.4)], [X(lx + .08) + sw, Y(.02)], [X(lx + .1) + sw, Y(0)], [X(lx - .09) + sw, Y(0)]], true, .5)); }
    return q; }
  function ayi(R, x, y, s, f, faz) { R.koyu({ l: ayiYol(x, y, s * .9, f, faz) }, { pay: 4, payA: .5 }); }
  // baklava örgü kafes (dikey çubuk yok: film şeridi okunmaz)
  function kafes(R, x, y, w, h, v = .26) { const g = R.g(); R.ton(P.rect(x - 14, y - h - 14, w + 28, 18), v, 1, { kw: 3 }); R.ton(P.rect(x - 14, y - 4, w + 28, 18), v, 1, { kw: 3 });
    g.save(); g.beginPath(); g.rect(x, y - h, w, h); g.clip(); g.strokeStyle = R.renk(v); g.lineWidth = 6; const d = 70; for (let k = -h; k < w + h; k += d) { g.beginPath(); g.moveTo(x + k, y - h); g.lineTo(x + k + h, y); g.stroke(); g.beginPath(); g.moveTo(x + k + h, y - h); g.lineTo(x + k, y); g.stroke(); } g.restore();
    R.ton(P.rect(x - 14, y - h - 14, 22, h + 28), v, 1, { kw: 3 }); R.ton(P.rect(x + w - 8, y - h - 14, 22, h + 28), v, 1, { kw: 3 }); }
  // loca parapeti (dolu taş, ön plan): üst kenarı y
  function parapet(R, y, v = .22) { R.ton(P.P(q => { q.rect(-400, y, 2800, 800); }), v, 1, { kw: 5 }); R.ton(P.rect(-400, y, 2800, 26), v + .14, 1, { kenar: false }); }
  // sayaç çentik dizisi (eğik)
  function centik(R, x, y, n, h = 60) { for (let i = 0; i < n; i++) { const xx = x + i * 22 + Math.floor(i / 7) * 26; R.cizgi(P.poly([[xx, y], [xx + 14, y - h]], false), 5, .18, .9); } }
  return { G, tepe, kume, tabanIz, ayiYol, dumanPerde, kumDuzey, kumTozu, flama, araba, ayi, kafes, parapet, centik, uYol, siraPts };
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

// ── GEMI: tek direkli, alçak bordalı, EĞİK latin seren (yatay seren yok: direk + yatay seren haç okunur; C6 #23). Yelken serende sarılı. ──
// o: { s ölçek, f yön (pruva yönü ±1), gevsek 0..1 (sarılı yelkenin bağı çözülür, bez bir kademe sarkar), iskele 0..1 (iskele tahtası iner) , iskeleKalk 0..1 }
const GEMI = (() => { const P = YOL;
  function ciz(R, x, y, s, t, o = {}) { const f = o.f ?? 1, X = v => x + v * s / 100 * f, sal = Math.sin(t * 1.1 + x) * 3 * s / 100;
    const govde = P.sp([[X(-260), y - 40 * s / 100 + sal], [X(-200), y + 26 * s / 100], [X(180), y + 26 * s / 100], [X(300), y - 70 * s / 100 + sal], [X(250), y - 60 * s / 100 + sal], [X(-250), y - 52 * s / 100 + sal]], true, .6);
    const dx = X(-20), dTop = y - 520 * s / 100, direk = P.poly([[dx - 7 * s / 100, y - 50 * s / 100], [dx + 7 * s / 100, y - 50 * s / 100], [dx + 5 * s / 100, dTop], [dx - 5 * s / 100, dTop]]);
    // eğik seren: kıçtan (alçak) pruvaya (yüksek); eğim ~32°
    const s0 = [X(-230), y - 345 * s / 100], s1 = [X(250), y - 745 * s / 100],   // seren direğe tepesinden asılır (tur 04/05: ortadan kesişme çapraz okunuyordu)
    kal = 9 * s / 100, n = [-(s1[1] - s0[1]), s1[0] - s0[0]], nl = Math.hypot(...n), nx = n[0] / nl * kal, ny = n[1] / nl * kal;
    const seren = P.poly([[s0[0] + nx, s0[1] + ny], [s1[0] + nx, s1[1] + ny], [s1[0] - nx, s1[1] - ny], [s0[0] - nx, s0[1] - ny]]);
    const g = o.gevsek || 0, yel = []; for (let i = 0; i <= 10; i++) { const u = i / 10, px = lerp(s0[0], s1[0], u), py = lerp(s0[1], s1[1], u); yel.push([px, py + (14 + 10 * Math.sin(u * 9)) * s / 100]); }
    for (let i = 10; i >= 0; i--) { const u = i / 10, px = lerp(s0[0], s1[0], u), py = lerp(s0[1], s1[1], u); yel.push([px - nx * 0, py + (40 + g * 70 * Math.sin(u * Math.PI) + 8 * Math.sin(u * 7 + t * 2) * g) * s / 100]); }
    R.koyu({ l: [govde, direk, seren] }, { pay: o.pay ?? 3, payA: .4 });
    R.ton(P.sp(yel, true, .7), o.yelkenV ?? .62, 1, { kw: 3 });
    for (let k = 1; k < 4; k++) { const u = k / 4; R.cizgi(P.poly([[lerp(s0[0], s1[0], u), lerp(s0[1], s1[1], u) + 12 * s / 100], [lerp(s0[0], s1[0], u), lerp(s0[1], s1[1], u) + (38 + g * 60) * s / 100]], false), 2.4 * s / 100, .3, .8 * (1 - g)); }   // yelken bağları (çözülünce kalkar)
    // iskele tahtası: pruvanın yanından kıyıya iner (tek kalın tahta; çubuk yok)
    if (o.iskele != null) { const ix = X(o.iskeleX ?? 120), iy = y - 40 * s / 100, a = lerp(1.15, -.16, o.iskele) + (o.iskeleKalk || 0) * .3, L = (o.iskeleL ?? 320) * s / 100;   // a: yataydan yukarı açı (kalkık → kıyıya inmiş)
      const ex = ix + Math.cos(a) * L * f, ey = iy - Math.sin(a) * L; R.ton(P.poly([[ix, iy - 8 * s / 100], [ex, ey - 8 * s / 100], [ex, ey + 8 * s / 100], [ix, iy + 8 * s / 100]]), .32, 1, { kw: 3 }); return [ex, ey]; }
    return null; }
  return { ciz };
})();
// ── ŞEHİR 532, gündüz (P001-P002): düz ve kırma çatılı yapılar; kubbe yok, sütun yok; eski bazilikanın kömürleşmiş, tüten yıkıntısı (alev yok) ──
// yumuşak yangın (Sabit 2: yuvarlak dilli, sivri uzun dil yok): BIZ.yangin'in dil yüksekliği kısılır, uçlar geniş yuvarlak
function yanginY(R, x0, x1, y, h, t, tohum = 1, A = 1, gri = false) { const r = rng(tohum), n = Math.max(3, Math.round((x1 - x0) / 110)), dis = [], ic = [];
  for (let k = 0; k < n; k++) { const u = (k + .5) / n, cx = x0 + (x1 - x0) * u + (r() - .5) * 30, hh = h * (.5 + .9 * Math.sin(Math.PI * u) * (.5 + r() * .7)) * (1 + .14 * Math.sin(t * (3 + r() * 2) + k * 2.1)), w = (x1 - x0) / n * (.5 + r() * .3), yat = hh * (.22 + .1 * Math.sin(t * 1.5 + k)), sw = Math.sin(t * 2.6 + k) * 8;
    dis.push(YOL.sp([[cx - w, y + 40], [cx - w * .95, y - hh * .45], [cx - w * .55 + yat * .4 + sw, y - hh * .85], [cx + yat * .7 + sw, y - hh], [cx + w * .55 + yat * .6 + sw, y - hh * .82], [cx + w * .95, y - hh * .4], [cx + w, y + 40]], true, 1.0));
    if (k % 2 === 0) ic.push(YOL.sp([[cx - w * .5, y + 40], [cx - w * .3, y - hh * .4], [cx + yat * .4 + sw * .6, y - hh * .58], [cx + w * .3, y - hh * .38], [cx + w * .5, y + 40]], true, 1.0)); }
  const kutu = [x0 - 60, y - h * 1.1, x1 - x0 + 120, h * 1.1 + 40];
  for (const q of dis) R.ton(q, .78, A, { kenar: false }); if (gri) { for (const q of ic) R.ton(q, .86, A, { kenar: false }); return; } R.ates({ l: dis }, .3, { kutu, a: .15 * A }); R.ates({ l: ic }, .6, { kutu: [kutu[0], y - h * .6, kutu[2], h * .6 + 40], a: .21 * A });   // Neon sesli kanca (13 Aralık): ateş de %35 kısıldı   // Neon 2: ölçüm p98 S·V ≤ ~.25 (mor tam .35)   // Neon 1: doygun turuncu morla yarışıyordu
  const rk = rng(tohum + 9); for (let i = 0; i < 14; i++) { const u = ((t * (.3 + rk() * .3) + rk()) % 1), kx = x0 + rk() * (x1 - x0) + u * u * 120, ky = y - h * .6 - u * 300; R.ates(YOL.ell(kx, ky, 3 * (1 - u * .6), 3 * (1 - u * .6)), 1, { a: .6 * (1 - u) * A }); } }
// okre ışık: pencere ve sudaki yansımalar krem/okre, ateş katmanı ancak kenarda (Neon sesli kanca, 13 Aralık: sarı-turuncu ikinci vurgu rengi gibi okunuyordu)
function okre(R, P, a = 1) { R.ton(P, .8, .75 * a, { kenar: false }); R.ates(P, .35, { a: .2 * a }); }
const SEHIR532 = (() => { const P = YOL;
  // o.cok: ortadaki yapının çatı kirişi içe çöker (0..1); o.zy ufuk; o.sil (siyah kâğıt) ; o.olcek
  function ciz(R, t, o = {}) { const zy = o.zy ?? 720, r = rng(o.tohum || 21), cok = o.cok || 0, Y = [];
    // yangın binaların ARKASINDA (alt yüzü binaların arkasında kalır)
    R.kat(o.katA ?? 1, o.pA ?? .5, 0);
    for (const [x0, x1, h, tt] of (o.yanginlar || [[-300, 340, 230, 1], [700, 1240, 280, 2], [1460, 2200, 200, 3]])) yanginY(R, x0, x1, zy - 150, h, t, tt);
    R.kat(o.katB ?? 2, o.pB ?? .65, .6);
    const kutle = [];
    // yapılar: [x, w, h, çatı: 'kirma'|'duz', pencere]
    const Y0 = o.yapilar || [[-260, 380, 230, 'duz'], [150, 300, 170, 'kirma'], [980, 380, 250, 'kirma', 'orta'], [1400, 300, 190, 'duz'], [1720, 420, 220, 'kirma']];
    for (const [x, w, h, cati, rol] of Y0) { const top = zy - h; let q;
      if (cati === 'kirma') { const sirt = rol === 'orta' ? lerp(0, 60, cok) : 0; q = P.poly([[x, zy + 30], [x, top], [x + w * .5 - 30, top - w * .14 + sirt], [x + w * .5 + 30, top - w * .14 + sirt * 1.4], [x + w, top], [x + w, zy + 30]]); }
      else q = P.poly([[x, zy + 30], [x, top], [x + w, top], [x + w, zy + 30]]);
      kutle.push(q); Y.push({ x, w, h, top, rol }); }
    // eski bazilika: kömürleşmiş, kubbesiz, çatısı yok olmuş uzun gövde; kırık duvar ağzı (alçak, eni boyundan geniş); tüter
    const bx = o.bazX ?? 520, bw = o.bazW ?? 380; kutle.push(P.poly([[bx, zy + 30], [bx, zy - 150], [bx + 40, zy - 170], [bx + 90, zy - 120], [bx + 150, zy - 160], [bx + 210, zy - 110], [bx + 280, zy - 150], [bx + bw, zy - 100], [bx + bw, zy + 30]]));
    R.koyu({ l: kutle }, { pay: 4, payA: .35 });
    // yatık, paralel kömür kirişler (kesişmez: haç yok)
    for (let i = 0; i < 3; i++) R.cizgi(P.poly([[bx + 60 + i * 90, zy - 100 - i * 6], [bx + 140 + i * 90, zy - 128 - i * 6]], false), 7, .08, 1);
    // pencereler: ateş ışığı (yanan yapılarda), bazilikada yok
    for (const b of Y) { const n = Math.floor(b.w / 70); for (let i = 0; i < n; i++) if (r() < .7) { const wx = b.x + 30 + i * 70, wy = b.top + 50; okre(R, P.P(q => { q.moveTo(wx, wy + 60); q.lineTo(wx, wy + 16); q.arc(wx + 14, wy + 16, 14, Math.PI, 0); q.lineTo(wx + 28, wy + 60); q.closePath(); }), .55 + .2 * Math.sin(t * 3 + i + b.x)); } }
    
    // çöküş: kıvılcım bulutu (orta yapının sırtından)
    const orta = Y.find(b => b.rol === 'orta'); if (orta && cok > 0) { const rk = rng(5); for (let i = 0; i < 40; i++) { const u = clamp(cok * 1.3 - rk() * .3), a = -Math.PI / 2 + (rk() - .5) * 1.8, d = u * (120 + rk() * 260); if (u <= 0) continue;
        R.ates(P.ell(orta.x + orta.w / 2 + Math.cos(a) * d, orta.top - orta.w * .12 + Math.sin(a) * d - u * 80, 4 * (1 - u * .5), 4 * (1 - u * .5)), 1, { a: 1 - u * .8 }); } }
    // duman: bazilika yıkıntısından ve yanan yapılardan (alçak, yatık)
    R.kat(o.katC ?? 3, o.pC ?? .7, 0); BIZ.duman(R, bx + bw * .45, zy - 120, .8, t, 4); BIZ.duman(R, 1180, zy - 260, .9, t, 6);
    return Y; }
  return { ciz };
})();

// ── Kişiler (kanca ve sınamalarda ortak): Theodora (VURGU yarı/tam, takılar), Jüstinyen (koyu chlamys + yamuk tablion), pencere (solmuş yanan şehir) ──
const V_TAM = 'rgb(124,58,150)', V_YARI = 'rgb(92,50,110)';   // yarı değer: tam değerin ~yarısı doygunluk·parlaklık, ama sepya oda zemininin (≈.18) üstünde (merkez, P003)   // VURGU tam / yarı değer (doymaz; P003-P006 açılışı)
const vMix = u => { const a = [92, 50, 110], b = [124, 58, 150]; return `rgb(${a.map((x, i) => Math.round(lerp(x, b[i], u))).join(',')})`; };
const THEO = { cins: 'k', yas: .5, donem: '532', imza: 'manto', sac: 'topuz', vurgu: true };   // vurgu: bölümün kahramanı (R.kisi taç taşı)
const JUST = { cins: 'e', yas: .62, donem: '532', sapka: 'tac532' };
const DAN = { cins: 'e', yas: .7, donem: '532' };
// Theodora: v (0 yarı .. 1 tam değer manto), taki (yaka + diadem görünür); yaka incileri seyrek (3) ve VURGU tonunda (Tur 13 kural 3)
function theo(R, o, v = 0, taki = false) { const k = KISI.yap({ ...THEO, ...o, sapka: taki || o.bant ? 'tac532' : null, yaka: taki });
  const eski = R.VURGU; R.VURGU = vMix(v);
  R.koyu(k.koyu); if (k.ic.l.length) R.ic(k.ic, Math.max(1.6, k.boy * .0042));
  const vl = k.vurgu.l, tas = (taki || o.bant) ? vl[0] : null; R.vurgu({ l: tas ? vl.slice(1) : vl });
  if (k.ic2.l.length) { const e = R.IC_RENK; R.IC_RENK = 'rgba(30,16,12,.55)'; R.ic(k.ic2, Math.max(1.4, k.boy * .0036)); R.IC_RENK = e; }
  if (taki) { R.okre(k.ustAcik.l[0]); R.VURGU = V_TAM; R.vurgu({ l: [tas, k.ustAcik.l[2], k.ustAcik.l[4], k.ustAcik.l[6]].filter(Boolean) }); }
  else if (o.bant) R.okre(k.ustAcik.l[0]);
  R.VURGU = eski; return k; }
// Jüstinyen: koyu, doygunluksuz VURGU tonlu chlamys (merkez kararı 1), yanda yamuk tablion (bel-kalça), koyu taşlı diadem
function just(R, o, isik = 0) { const k = KISI.yap({ ...JUST, ...o });
  const otur = o.poz === 'otur', S0 = k.boy;
  R.koyu(k.koyu, { renk: 'rgb(33,30,29)' }); if (k.ic.l.length) R.ic(k.ic, Math.max(1.4, k.boy * .004));
  if (k.ustAcik.l.length) { R.okre(k.ustAcik.l[0]); if (k.vurgu.l[0]) R.ustKoyu(k.vurgu.l[0]); }   /* diadem: alın hattında okre bant, taş koyu (ortak kural, 13 Aralık) */
  const f = o.f || 1, S = k.boy, x = o.x + f * S * .05, y = o.y - S * (o.poz === 'otur' ? .36 : .46);
  R.ton(YOL.poly([[x, y], [x + f * S * .07, y + S * .01], [x + f * S * .065, y + S * .1], [x + f * S * .005, y + S * .085]]), lerp(.44, .62, isik), 1, { kw: 2 });   // tablion: yanda yamuk pano
  if (otur && o.oturak !== false) { const f = o.f || 1, hy = o.y - S0 * .3; R.ton(YOL.rect(Math.min(o.x - f * S0 * .1, o.x + f * S0 * .1), hy + 4, S0 * .2, o.y - hy - 4), .46, 1, { kw: 3 }); R.ton(YOL.rect(Math.min(o.x - f * S0 * .1, o.x + f * S0 * .1) - 6, hy - 4, S0 * .2 + 12, 12), .56, 1, { kw: 2 }); R.ton(YOL.rect(o.x + f * S0 * .12 - S0 * .1, o.y - 6, S0 * .3, 14), .4, 1, { kw: 2 }); }   // oturak önü + basamak
  return k; }
// pencere: yanan şehir (solmuş) + limanda üç küçük gemi; sis; x0..x1, y0..y1 dünya
function pencere(R, t, x0, y0, x1, y1, o = {}) { const w = x1 - x0, h = y1 - y0, kl = YOL.P(q => { q.moveTo(x0, y1); q.lineTo(x0, y0 + w / 2); q.arc(x0 + w / 2, y0 + w / 2, w / 2, Math.PI, 0); q.lineTo(x1, y1); q.closePath(); });
  R.kat(o.kat ?? 1, o.p ?? .9, 0); R.klipYol(kl);
  R.tonGrad(YOL.rect(x0 - 50, y0 - 50, w + 100, h + 100), .5, .72, y0, y1);
  const zy = y0 + h * .62; for (const [a, b, hh, tt] of [[x0 + w * .02, x0 + w * .3, h * .2, 4], [x0 + w * .6, x0 + w * .85, h * .15, 5]]) yanginY(R, a, b, zy - h * .04, hh, t, tt, o.atesA ?? .5, o.griAtes !== false);   // merkez kararı: pencere yangını sıcak gri (yarı değer morun altında)
  { const r = rng(3); R.ton(YOL.P(q => { q.moveTo(x0 - 60, zy + h * .08); let x = x0 - 60; while (x < x1 + 60) { const bw = w * (.08 + r() * .12), bh = h * (.05 + r() * .12); q.lineTo(x, zy - bh); if (r() < .5) q.lineTo(x + bw * .5, zy - bh - bw * .12); q.lineTo(x + bw, zy - bh); x += bw; } q.lineTo(x1 + 60, zy + h * .08); q.closePath(); }), .36, 1, { kw: 2 }); }
  R.tonGrad(YOL.rect(x0 - 50, zy + h * .06, w + 100, h), .56, .68, zy, y1);
  if (o.gemi !== false) for (const [gx, gs] of [[x0 + w * .25, .16], [x0 + w * .5, .2], [x0 + w * .74, .17]]) GEMI.ciz(R, gx, zy + h * .2, w * gs / 1.0 * .5, t, { pay: 2, f: -1, yelkenV: .42, gevsek: .6 });
  if (o.duman) BIZ.duman(R, x0 + w * (o.dumanX ?? .85), zy, .35, t, 7);
  R.klipBitir(); R.cizgi(kl, o.pervaz ?? 16, .3, 1);   // pervaz: pencere çerçevesi (tur 05: kadın dışarıda gibi okunuyordu) R.sis(o.sis ?? .62, '214,200,176');
  R.kat(o.katCer ?? 1, o.p ?? .9, 0); }


// ── dizleri karnında oturan çocuk (Neon 3: kumda uzanan bacak küçük boyda secde ya da devrilmiş beden okunuyordu). x, y: oturduğu yer; s: boy; f yön ──
function dizKarin(R, x, y, s, f = 1, t = 0, o = {}) { const X = v => x + v * s * f, Y = v => y - v * s, P = YOL, q = [];
  q.push(P.sp([[X(-.12), Y(0)], [X(-.15), Y(.22)], [X(-.1), Y(.44)], [X(-.01), Y(.5)], [X(.09), Y(.47)], [X(.2), Y(.42)], [X(.25), Y(.3)], [X(.24), Y(.04)], [X(.17), Y(0)]], true, .8));   // gövde + dizler + kollar (Neon v3: iri ve kambur okunuyordu; sırt inceldi)
  const bx = X(-.02 + .02 * Math.sin(t * 1.2)), by = Y(.62); q.push(P.ell(bx, by, s * .095, s * .105));   // baş (çocuk oranı: büyükçe)
  q.push(P.sp([[bx - f * s * .07, by - s * .07], [bx - f * s * .12, by + s * .05], [bx - f * s * .1, by + s * .16], [bx - f * s * .03, by + s * .1]], true, .8));   // küt saç
  q.push(P.sp([[X(.22), Y(.02)], [X(.36), Y(.0)], [X(.37), Y(.05)], [X(.24), Y(.07)]], true, .8));   // ayak ucu (etekten çıkan)
  R.koyu({ l: q }, { pay: o.pay ?? 5 }); const lw = Math.max(1.8, s * .012);
  R.ic(P.sp([[X(-.02), Y(.36)], [X(.12), Y(.27)], [X(.26), Y(.24)], [X(.3), Y(.3)]], false, .8), lw); R.ic(P.sp([[X(.06), Y(.5)], [X(.22), Y(.44)], [X(.29), Y(.32)]], false, .8), lw * .8); R.ic(P.sp([[X(.2), Y(.12)], [X(.27), Y(.04)]], false, .8), lw * .6);   // kollar dizlerin çevresinde, diz kıvrımı
  return { bas: [bx, by], boy: s * 1.4 }; }
// ── yana bacaklı oturan çocuk (merkez, Neon sesli kanca: üç ayrı oturuş). Gövde dik, iki bacak bir yana katlı ve yerde; karşı el yere dayalı; baş, omuz ve diz kâğıt konturla ayrı ──
function yanBacak(R, x, y, s, f = 1, t = 0, o = {}) { const X = v => x + v * s * f, Y = v => y - v * s, P = YOL, q = [];
  q.push(P.sp([[X(-.12), Y(0)], [X(-.13), Y(.2)], [X(-.1), Y(.42)], [X(-.04), Y(.5)], [X(.06), Y(.5)], [X(.11), Y(.42)], [X(.12), Y(.2)], [X(.13), Y(0)]], true, .8));   // gövde (dik)
  q.push(P.sp([[X(.06), Y(0)], [X(.1), Y(.11)], [X(.26), Y(.13)], [X(.36), Y(.1)], [X(.4), Y(.05)], [X(.36), Y(0)]], true, .8));   // yana katlı bacaklar (yerde, alçak; etek kenarı)
  q.push(P.sp([[X(.35), Y(.005)], [X(.47), Y(.02)], [X(.5), Y(.05)], [X(.46), Y(.07)], [X(.38), Y(.05)]], true, .8));   // ayak ucu (etekten çıkan; tek blok 'yerde yatan kütle' okunmasın)
  q.push(P.poly([[X(-.1), Y(.4)], [X(-.2), Y(.2)], [X(-.24), Y(.01)], [X(-.19), Y(0)], [X(-.15), Y(.2)], [X(-.06), Y(.36)]]));   // yere dayalı kol
  const bx = X(.0 + .015 * Math.sin(t * 1.1)), by = Y(.62); q.push(P.ell(bx, by, s * .085, s * .095));
  q.push(P.sp([[bx - f * s * .07, by - s * .07], [bx - f * s * .12, by + s * .05], [bx - f * s * .1, by + s * .16], [bx - f * s * .03, by + s * .1]], true, .8));   // küt saç
  R.koyu({ l: q }, { pay: o.pay ?? 5 }); const lw = Math.max(1.8, s * .012);
  R.ic(P.sp([[X(.1), Y(.08)], [X(.24), Y(.07)], [X(.35), Y(.03)]], false, .8), lw * .8); R.ic(P.sp([[X(.36), Y(.0)], [X(.38), Y(.06)]], false, .8), lw * .7); R.ic(P.sp([[X(-.06), Y(.47)], [X(.08), Y(.47)]], false, .8), lw * .7);   // diz kıvrımı, omuz
  return { bas: [bx, by], boy: s * 1.4 }; }
// ── dizi kalkık oturan çocuk (merkez, Neon v3: yana bacaklı oturuş küçük boyda diz çökme / teşehhüd okunuyordu). Bacaklar öne: biri yerde uzanır, öteki dizden kalkık; el dizde; ayak ucu öne/yukarı (taban izleyiciye dönük değil) ──
function dizKalkik(R, x, y, s, f = 1, t = 0, o = {}) { const X = v => x + v * s * f, Y = v => y - v * s, P = YOL, q = [];
  q.push(P.sp([[X(-.13), Y(0)], [X(-.15), Y(.2)], [X(-.12), Y(.4)], [X(-.06), Y(.47)], [X(.03), Y(.46)], [X(.07), Y(.38)], [X(.08), Y(.16)], [X(.12), Y(0)]], true, .8));   // gövde (hafif geriye yaslı)
  q.push(P.sp([[X(.04), Y(0)], [X(.06), Y(.07)], [X(.3), Y(.065)], [X(.46), Y(.05)], [X(.47), Y(.0)]], true, .8));   // yerde uzanan bacak
  q.push(P.poly([[X(.44), Y(.0)], [X(.47), Y(.11)], [X(.52), Y(.1)], [X(.5), Y(0)]]));   // ayak ucu yukarı-öne
  q.push(P.sp([[X(.02), Y(.02)], [X(.08), Y(.14)], [X(.22), Y(.3)], [X(.29), Y(.28)], [X(.3), Y(.16)], [X(.32), Y(0)], [X(.22), Y(0)], [X(.21), Y(.17)], [X(.12), Y(.08)]], true, .8));   // kalkık diz (uyluk + baldır)
  q.push(P.poly([[X(.3), Y(0)], [X(.41), Y(.005)], [X(.41), Y(.04)], [X(.31), Y(.05)]]));   // ikinci ayak (öne)
  q.push(P.sp([[X(.0), Y(.42)], [X(.12), Y(.36)], [X(.24), Y(.31)], [X(.26), Y(.27)], [X(.2), Y(.27)], [X(.09), Y(.32)], [X(-.02), Y(.36)]], true, .8));   // dize uzanan kol, el dizde
  const bx = X(-.03 + .012 * Math.sin(t * 1.1)), by = Y(.59); q.push(P.ell(bx, by, s * .09, s * .1));
  q.push(P.sp([[bx - f * s * .075, by - s * .075], [bx - f * s * .125, by + s * .05], [bx - f * s * .1, by + s * .17], [bx - f * s * .03, by + s * .1]], true, .8));   // küt saç
  R.koyu({ l: q }, { pay: o.pay ?? 5 }); const lw = Math.max(1.8, s * .012);
  R.ic(P.sp([[X(.08), Y(.09)], [X(.2), Y(.25)], [X(.27), Y(.28)]], false, .8), lw * .8); R.ic(P.sp([[X(.1), Y(.07)], [X(.3), Y(.06)]], false, .8), lw * .7); R.ic(P.sp([[X(-.08), Y(.45)], [X(.04), Y(.45)]], false, .8), lw * .6);   // diz, uzanan bacak, omuz
  return { bas: [bx, by], boy: s * 1.4 }; }
function temasGolge(R, x, y, w, h = 10) { const g = R.g(); R.ton(YOL.rect(0, 0, 1, 1), .5, 0); g.save(); g.fillStyle = 'rgba(40,26,14,.35)'; g.filter = 'blur(3px)'; g.beginPath(); g.ellipse(x, y, w, h, 0, 0, TAU); g.fill(); g.restore(); }

// ── kurdele (merkez kararı, 12 Aralık; Sabit 2 istisnası): çocuk ve sahne yıllarında Theodora'nın tek moru: saçta küçük kurdele, yarı değerin altında ──
const V_KURDELE = 'rgb(88,52,104)';   // yarı değerin (92,50,110) hemen altında; koyu saçta okunsun diye başın dışına taşar
function kurdele(R, k, f = 1, m = 1) { const [bx, by] = k.bas, r = m * Math.max(k.boy * .066, 12) /* merkez: küçük ölçekte birkaç piksel büyük */, P = YOL, eski = R.VURGU; R.VURGU = V_KURDELE;
  R.vurgu({ l: [P.ell(bx - f * r * 1.02, by - r * .5, r * .34, r * .22, f * .5), P.ell(bx - f * r * 1.22, by - r * .2, r * .24, r * .14, f * 1.1), P.ell(bx - f * r * .84, by - r * .72, r * .2, r * .13, -f * .4)] }); R.VURGU = eski; }
