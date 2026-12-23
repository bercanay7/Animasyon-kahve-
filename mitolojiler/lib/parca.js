// parca.js: gerçek eserlerden kesilmiş kâğıt parçaları (varlik/*.webp + parca.json) KOLAJ motorunun katmanlarına basar.
// Kuşların kanatları ayrı parçadır: kanat açısı yalnız zamana bağlı, 15 poz/sn (kesik kâğıt). Gövde kaynakta sola bakar; yon = -1 sağa çevirir.
'use strict';
const PR = (() => {
  const IM = {}, BOS = new Path2D(); let J = {};
  const g = R => { R.dolgu(BOS, '#000'); return R.g(); };          // katmanı "kirli" işaretler, ton tuvalini verir
  async function yukle(kok, adlar) { J = await (await fetch(kok + 'parca.json')).json();
    await Promise.all(adlar.map(a => new Promise(r => { const im = new Image(); im.onload = () => { IM[a] = im; r(); }; im.onerror = () => { console.log('parça yok ' + a); r(); }; im.src = kok + (/\.\w+$/.test(a) ? a : a + '.webp'); }))); }
  // renk perdesi: çarpma + isteğe bağlı açma; bir kez hesaplanır
  function boya(yeni, eski, carp, ac) { const im = IM[eski]; if (!im) return; const c = makeCanvas(im.width, im.height), x = c.getContext('2d'); x.drawImage(im, 0, 0); x.globalCompositeOperation = 'multiply'; x.fillStyle = carp; x.fillRect(0, 0, c.width, c.height);
    if (ac) { x.globalCompositeOperation = 'screen'; x.fillStyle = ac; x.fillRect(0, 0, c.width, c.height); } x.globalCompositeOperation = 'destination-in'; x.drawImage(im, 0, 0); IM[yeni] = c; J[yeni] = J[eski]; }
  // parça: (x,y) dünyada dayanak noktasının yeri; d dayanak adı ya da [px,py]
  function koy(R, ad, x, y, o = {}) { const im = IM[ad]; if (!im) return; const c = g(R), s = o.s ?? 1, d = typeof o.d === 'string' ? J[ad][o.d] : o.d || [im.width / 2, im.height / 2];
    c.save(); c.globalAlpha = o.a ?? 1; c.translate(x, y); if (o.r) c.rotate(o.r); c.scale(s * (o.sx ?? 1), s * (o.sy ?? 1)); c.drawImage(im, -d[0], -d[1]); c.restore(); }
  // alt kenarı eriyen kopya: üst üste binen deniz sıralarında düz ek çizgisi kalmaz
  const SOL = {}; function solgun(ad) { const im = IM[ad]; if (!im) return null; if (SOL[ad]) return SOL[ad]; const c = makeCanvas(im.width, im.height), x = c.getContext('2d'), h = im.height, q = x.createLinearGradient(0, h * .62, 0, h); x.drawImage(im, 0, 0); q.addColorStop(0, '#000'); q.addColorStop(1, 'rgba(0,0,0,0)'); x.globalCompositeOperation = 'destination-in'; x.fillStyle = q; x.fillRect(0, 0, im.width, h); return SOL[ad] = c; }
  // yan yana döşenen dikişsiz şerit (deniz). dip verilirse altı, aynı gravürün kaydırılmış kopyalarıyla doldurulur: düz renk bant kalmaz. ayna: yalnız gök
  function serit(R, ad, x, y, s, x0, x1, sy = 1, dip) { const im = dip ? solgun(ad) : IM[ad]; if (!im) return; const c = g(R), ayna = /^gok/.test(ad), w = im.width * s - (ayna ? 3 : .5), h = im.height * s * sy;
    if (dip) { c.fillStyle = dip; c.fillRect(x0, y + h * .5, x1 - x0, 1400); }
    for (let q = dip ? 2 : 0; q >= 0; q--) { const xx = x + q * w * .37, yy = y + q * h * .62; let k = Math.floor((x0 - xx) / w);
      for (; xx + k * w < x1; k++) { c.save(); const a = ayna && k & 1; c.translate(xx + k * w + (a ? w : 0), yy); c.scale(a ? -s : s, s * sy); c.drawImage(im, 0, 0); c.restore(); } } }
  const parcaCiz = (c, ad, d, r = 0, sx = 1, sy = 1) => { const im = IM[ad]; if (!im) return; c.save(); c.rotate(r); c.scale(sx, sy); c.drawImage(im, -d[0], -d[1]); c.restore(); };
  const fark = (a, b) => [a[0] - b[0], a[1] - b[1]];
  const ku = (R, x, y, o, fn) => { const c = g(R); c.save(); c.translate(x, y); c.rotate((o.r || 0)); c.scale((o.s ?? .2) * (o.yon ?? 1) * (o.don ?? 1), o.s ?? .2); if (o.a != null) c.globalAlpha = o.a; fn(c); c.restore(); };
  const ez = v => (v < 0 ? -1 : 1) * Math.max(.36, Math.abs(v));   // kâğıt kanat yandan görünürken çıtaya dönmesin
  // w: kanat −1 (aşağıda) … 1 (yukarıda). Vuruşta kanat gövdenin önünden aşağı geçer (kâğıt kanat bir an yandan görünür); gövde inişte yükselir.
  function guvercin(R, x, y, w, o = {}) { const ek = o.ek || '', K = o.kilit || 0, q = (w + 1) / 2;  // kilit 0..1: kanatlar sikkedeki özgün duruşuna oturur
    ku(R, x, y + w * 60 * (o.s ?? .2) * (1 - K), { ...o, r: (o.r || 0) + .05 * w * (1 - K) * (o.yon ?? 1) * Math.sign(o.don ?? 1) }, c => { const G = J.guvercin_govde, og = G.orta;
    let p = fark(G.alt, og); c.save(); c.translate(p[0], p[1] - (55 + 95 * q) * (1 - K)); parcaCiz(c, 'guvercin_alt' + ek, J.guvercin_alt.kok, (.05 - w * .3) * (1 - K), 1, lerp(ez(lerp(1, -.8, q)), 1, K)); c.restore();
    parcaCiz(c, 'guvercin_govde' + ek, og); p = fark(G.ust, og); c.save(); c.translate(...p); parcaCiz(c, 'guvercin_ust' + ek, J.guvercin_ust.kok, (.04 + (w < 0 ? .1 : -.12) * (1 - Math.abs(w)) * 2 + w * .16) * (1 - K), 1, lerp(ez(lerp(-.72, 1, q)), 1, K)); c.restore(); }); }
  // eklemli kanat: bilekten kırılır; uç, omuzdan biraz geriden gelir (r2)
  function eklem(c, ad, r, bx, by, yon, r2) { const im = IM[ad], k = J[ad].kok, h = im.height, B = 22; if (!im) return; c.save(); c.rotate(r); c.translate(-k[0], -k[1]);
    const yari = (x0, x1) => { c.save(); c.beginPath(); c.rect(x0, -200, x1 - x0, h + 400); c.clip(); c.drawImage(im, 0, 0); c.restore(); };
    c.save(); c.translate(bx, by); c.rotate(r2); c.translate(-bx, -by); yon < 0 ? yari(-40, bx + B) : yari(bx - B, im.width + 40); c.restore(); yon < 0 ? yari(bx - B * .4, im.width + 40) : yari(-40, bx + B * .4); c.restore(); }
  function kuzgun(R, x, y, w, o = {}) { const g2 = ((o.u ?? w) - w) * .62; ku(R, x, y + w * 34 * (o.s ?? .3), o, c => { const G = J.kuzgun_govde, og = G.orta;
    for (const [ad, y, r, bx, by, yn] of [['kuzgun_sol', 'sol', .06 + w * .5, 347, 88, -1], ['kuzgun_sag', 'sag', -.06 - w * .5, 305, 81, 1]]) { const p = fark(G[y], og); c.save(); c.translate(...p); eklem(c, ad, r, bx, by, yn, -yn * (g2 + .10 * w)); c.restore(); }
    parcaCiz(c, 'kuzgun_govde', og); }); }
  const kirCiz = (c, w, ek, K = 0) => { const G = J.kirlangic_govde, og = G.orta, p = fark(G.kok, og);
    c.save(); c.translate(p[0] + 60, p[1] - 40); if (K < .6) parcaCiz(c, 'kirlangic_arka' + ek, J.kirlangic_arka.kok, -w * .5, 1, 1 - K); c.restore(); parcaCiz(c, 'kirlangic_govde' + ek, og); c.save(); c.translate(p[0] - 16 * K, p[1] + 34 * K); parcaCiz(c, 'kirlangic_kanat' + ek, J.kirlangic_kanat.kok, lerp(.15 + (1 - w) * .4, 1.5, K), lerp(1, .82, K), lerp(.75 + .25 * w, .42, K)); c.restore(); };   // K 1: konmuş, kanat gövdeye katlı
  function kirlangic(R, x, y, w, o = {}) { ku(R, x, y, o, c => kirCiz(c, w, o.ek || '', o.katla || 0)); }
  // kırlangıç biçiminde boşluk: dolu kalıp (_iz) ve kesik kâğıt kenarı (_kenar)
  function izYap(w) { const a = makeCanvas(1700, 1700), x = a.getContext('2d'); x.translate(850, 950); kirCiz(x, w, ''); const b = makeCanvas(1700, 1700), y = b.getContext('2d'); for (let i = 0; i < 20; i++) y.drawImage(a, 9 * Math.cos(i / 20 * TAU), 9 * Math.sin(i / 20 * TAU)); y.globalCompositeOperation = 'source-in'; y.fillStyle = 'rgb(250,244,228)'; y.fillRect(0, 0, 1700, 1700); y.globalCompositeOperation = 'destination-out'; for (let i = 0; i < 6; i++) y.drawImage(a, 0, 0);
    const k = makeCanvas(1700, 1700), z = k.getContext('2d'); for (let i = 0; i < 6; i++) z.drawImage(a, 0, 0); IM.kirlangic_iz = k; IM.kirlangic_kenar = b; J.kirlangic_iz = J.kirlangic_kenar = {}; }
  const cirp = (t, hz = 3, faz = 0) => { const u = (t * hz + faz) % 1; return u < .42 ? 1 - 2 * E.io2(u / .42) : -1 + 2 * E.sine((u - .42) / .58); };   // hızlı iniş, yavaş kalkış
  return { izYap, yukle, boya, koy, serit, guvercin, kuzgun, kirlangic, cirp, IM, get J() { return J; }, g };
})();
