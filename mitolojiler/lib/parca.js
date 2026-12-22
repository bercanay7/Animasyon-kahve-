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
  // yan yana döşenen dikişsiz şerit (deniz). dip verilirse altı, aynı gravürün kaydırılmış kopyalarıyla doldurulur: düz renk bant kalmaz. ayna: yalnız gök
  function serit(R, ad, x, y, s, x0, x1, sy = 1, dip) { const im = IM[ad]; if (!im) return; const c = g(R), ayna = /^gok/.test(ad), w = im.width * s - (ayna ? 3 : .5), h = im.height * s * sy;
    if (dip) { c.fillStyle = dip; c.fillRect(x0, y + h * .5, x1 - x0, 1400); }
    for (let q = dip ? 2 : 0; q >= 0; q--) { const xx = x + q * w * .37, yy = y + q * h * .62; let k = Math.floor((x0 - xx) / w);
      for (; xx + k * w < x1; k++) { c.save(); const a = ayna && k & 1; c.translate(xx + k * w + (a ? w : 0), yy); c.scale(a ? -s : s, s * sy); c.drawImage(im, 0, 0); c.restore(); } } }
  const parcaCiz = (c, ad, d, r = 0, sx = 1, sy = 1) => { const im = IM[ad]; if (!im) return; c.save(); c.rotate(r); c.scale(sx, sy); c.drawImage(im, -d[0], -d[1]); c.restore(); };
  const fark = (a, b) => [a[0] - b[0], a[1] - b[1]];
  const ku = (R, x, y, o, fn) => { const c = g(R); c.save(); c.translate(x, y); c.rotate((o.r || 0)); c.scale((o.s ?? .2) * (o.yon ?? 1) * (o.don ?? 1), o.s ?? .2); if (o.a != null) c.globalAlpha = o.a; fn(c); c.restore(); };
  // w: kanat −1 (aşağıda) … 1 (yukarıda)
  function guvercin(R, x, y, w, o = {}) { const ek = o.ek || ''; const K = o.kilit || 0;  // kilit 0..1: kanatlar sikkedeki özgün duruşuna oturur
    ku(R, x, y - w * 14 * (o.s ?? .2) * 4 * (1 - K), o, c => { const G = J.guvercin_govde, og = G.orta;
    let p = fark(G.alt, og); c.save(); c.translate(...p); parcaCiz(c, 'guvercin_alt' + ek, J.guvercin_alt.kok, (.1 - w * .34) * (1 - K), 1, lerp(.78 + .22 * w, 1, K)); c.restore();
    parcaCiz(c, 'guvercin_govde' + ek, og); p = fark(G.ust, og); c.save(); c.translate(...p); parcaCiz(c, 'guvercin_ust' + ek, J.guvercin_ust.kok, (.06 + w * .34) * (1 - K), lerp(1 - .1 * (1 - w), 1, K), lerp(.76 + .24 * w, 1, K)); c.restore(); }); }
  function kuzgun(R, x, y, w, o = {}) { ku(R, x, y - w * 26 * (o.s ?? .3), o, c => { const G = J.kuzgun_govde, og = G.orta;
    for (const [ad, y, r] of [['kuzgun_sol', 'sol', .12 + w * .42], ['kuzgun_sag', 'sag', -.12 - w * .42]]) { const p = fark(G[y], og); c.save(); c.translate(...p); parcaCiz(c, ad, J[ad].kok, r, 1 - .12 * Math.abs(w), 1); c.restore(); }
    parcaCiz(c, 'kuzgun_govde', og); }); }
  function kirlangic(R, x, y, w, o = {}) { const ek = o.ek || ''; ku(R, x, y, o, c => { const G = J.kirlangic_govde, og = G.orta, p = fark(G.kok, og);
    c.save(); c.translate(p[0] + 60, p[1] - 40); parcaCiz(c, 'kirlangic_arka' + ek, J.kirlangic_arka.kok, -w * .5); c.restore(); parcaCiz(c, 'kirlangic_govde' + ek, og); c.save(); c.translate(...p); parcaCiz(c, 'kirlangic_kanat' + ek, J.kirlangic_kanat.kok, .15 + (1 - w) * .4, 1, .75 + .25 * w); c.restore(); }); }
  const cirp = (t, hz = 3, faz = 0) => { const u = (t * hz + faz) % 1; return u < .42 ? 1 - 2 * E.io2(u / .42) : -1 + 2 * E.sine((u - .42) / .58); };   // hızlı iniş, yavaş kalkış
  return { yukle, boya, koy, serit, guvercin, kuzgun, kirlangic, cirp, IM, get J() { return J; }, g };
})();
