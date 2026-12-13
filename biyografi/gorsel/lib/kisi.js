// kisi.js: biyografi karakter kiti (parametrik koyu siluet rig'i). Biyografi görsel dil çalışması, 12 Aralık 2026.
// Bir kişiyi çocuk → genç → yetişkin → yaşlı gösterir; yaş SÜREKLİ bir sayıdır (0..1), aradaki her değer çizilebilir (yaş geçişi = yas'ı zamanla değiştirmek).
// Yüz yok (gerçek kişiye benzeyen yüz yok); kimlik siluetten gelir: boy oranı, duruş, saç kütlesi, giysi dönemi ve TEK İMZA NESNESİ (vurgu rengi).
// Çıktı katmanları (Path2D, dünya koordinatı): koyu (siluet), acik (kâğıt renkli nesne: mektup, tomar), vurgu (imza nesnesi). Motor bağımsız:
// her motor kendi boyasıyla doldurur (kolaj: kâğıt kesik + gölge; baskı: çizgi plakası; sessiz film: ton).
// Yerel birim: kişinin KENDİ boyu = 1 (ayak y = 0, baş tepesi y = -1), +x bakış yönü. o.boy: yetişkin boyu (px); yaş boyu küçültür.
//
// KISI.yap(o) → { koyu, acik, vurgu, el: [x,y] (öndeki el), bas: [x,y] (baş merkezi), boy (px) }
//   o: { x, y, boy, f (±1), yas (0 çocuk ~7 · .3 genç ~17 · .6 yetişkin ~40 · 1 yaşlı ~75), cins 'k'|'e', donem '1600'|'1816'|'1870'|'1920'|'cubbe'|'cocuk',
//        sac (zorla: 'uzun'|'topuz'|'kisa'|'bob'), sapka ('tac'|'fotr'|'bere'|null), poz: 'dur'|'yuru'|'kos'|'otur', faz (yürüyüş fazı, döngü), go (0..1 yürüme karışımı),
//        kolO / kolA: [omuz, dirsek] (0 = aşağı, + öne kalkar; dirsek + öne bükülür), egim (ek öne eğilme, radyan), basEgim, imza: 'toka'|'bros'|'sal'|'kitap'|null,
//        elde: 'tomar'|'mektup'|'kitap'|null (öndeki elde, açık katman), ruzgar (saç/etek savrulması -1..1) }
// Hassasiyet (kanal/HASSASIYET.md): düz kalkık kol yok (dirsek sınırı), beyaz göz yok (göz çizilmez), göğüste beyaz dikdörtgen yok,
// başın arkasında açık yuvarlak yok (imza nesnesi başın ARKASINDA değil yanında ve küçük), saç kütlesi başı sarmaz (ense açık), kırmızı saç bandı yok.
'use strict';
const KISI = (() => {
  const TAU = Math.PI * 2;
  const L = (a, b, u) => a + (b - a) * u;
  const C = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
  // yaş tablosu: yas anahtarları [0, .3, .6, 1]
  const YK = [0, .3, .6, 1];
  const YT = {
    boyK:   [.60, .965, 1.0, .95],   // boy çarpanı
    basR:   [.088, .066, .062, .063],// baş yarı yüksekliği (kendi boyuna göre)
    omuz:   [.098, .1, .112, .106],  // omuz yarı genişliği
    boyun:  [.012, .026, .022, .014],
    bel:    [.07, .058, .07, .08],
    kambur: [0, 0, .03, .2],         // üst sırt öne eğilmesi (radyan)
    basOne: [0, 0, .004, .05],       // baş öne uzanması
    kalcaY: [-.47, -.5, -.5, -.485],
    uzuvK:  [.82, 1, 1, .96],        // kol/bacak kalınlık çarpanı (oran; çocuk ince)
  };
  function yt(k, yas) { const a = YT[k]; yas = C(yas); for (let i = 1; i < YK.length; i++) if (yas <= YK[i]) { const u = (yas - YK[i - 1]) / (YK[i] - YK[i - 1]); const s = u * u * (3 - 2 * u); return L(a[i - 1], a[i], s); } return a[a.length - 1]; }
  // saç parametreleri yaşa göre (sürekli: geçişte biçim büyür/küçülür, sıçramaz)
  function sacP(yas, cins, zorla) {
    if (cins === 'e') return { kapak: L(1, .35, C((yas - .55) / .4)), kuyruk: 0, topuz: 0, sakal: C((yas - .5) / .3) * .8, bob: 0 };
    const P = {
      bob: { kapak: 1, kuyruk: .32, topuz: 0, bob: 1 }, uzun: { kapak: 1, kuyruk: 1, topuz: 0, bob: 0 },
      topuz: { kapak: 1, kuyruk: 0, topuz: 1, bob: 0 }, kisa: { kapak: 1, kuyruk: .28, topuz: 0, bob: .7 } };
    if (zorla) return { ...P[zorla], sakal: 0 };
    // çocuk: küt (bob) · genç: uzun açık saç · yetişkin: topuz · yaşlı: küçük topuz
    const k = [[0, P.bob], [.22, P.bob], [.32, P.uzun], [.46, P.uzun], [.6, P.topuz], [1, { ...P.topuz, topuz: .72 }]];
    for (let i = 1; i < k.length; i++) if (yas <= k[i][0]) { const u = C((yas - k[i - 1][0]) / (k[i][0] - k[i - 1][0])), a = k[i - 1][1], b = k[i][1]; const o = { sakal: 0 }; for (const n in a) o[n] = L(a[n], b[n], u); return o; }
    return { ...P.topuz, topuz: .72, sakal: 0 };
  }
  // Catmull-Rom kapalı/açık yol
  function sp(P, pts, closed = true, k = .85) {
    const n = pts.length; const Q = i => closed ? pts[(i + n) % n] : pts[C(i, 0, n - 1)];
    P.moveTo(pts[0][0], pts[0][1]); const last = closed ? n : n - 1;
    for (let i = 0; i < last; i++) { const p0 = Q(i - 1), p1 = Q(i), p2 = Q(i + 1), p3 = Q(i + 2);
      P.bezierCurveTo(p1[0] + (p2[0] - p0[0]) / 6 * k, p1[1] + (p2[1] - p0[1]) / 6 * k, p2[0] - (p3[0] - p1[0]) / 6 * k, p2[1] - (p3[1] - p1[1]) / 6 * k, p2[0], p2[1]); }
    if (closed) P.closePath();
  }
  // konik uzuv (yuvarlak uçlu)
  function uzuv(P, a, b, w0, w1) {   // tek yönlü çokgen (yarım daire uçlar noktalarla): delik açmaz
    const dx = b[0] - a[0], dy = b[1] - a[1], th = Math.atan2(dy, dx), q = new Path2D(), N = 8;
    for (let i = 0; i <= N; i++) { const u = th - Math.PI / 2 + Math.PI * i / N; const x = b[0] + Math.cos(u) * w1 / 2, y = b[1] + Math.sin(u) * w1 / 2; i ? q.lineTo(x, y) : q.moveTo(x, y); }
    for (let i = 0; i <= N; i++) { const u = th + Math.PI / 2 + Math.PI * i / N; q.lineTo(a[0] + Math.cos(u) * w0 / 2, a[1] + Math.sin(u) * w0 / 2); }
    q.closePath(); P.addPath(q);
  }
  const ell = (P, c, rx, ry, a = 0) => { const q = new Path2D(); q.ellipse(c[0], c[1], rx, ry, a, 0, TAU); P.addPath(q); };
  // parça listesi: her parça ayrı doldurulur (tek Path2D'de ters yönlü alt yollar 'nonzero' ile delik açıyordu: kol ve elde beyaz boşluk)
  class Parca { constructor() { this.l = []; } addPath(p) { this.l.push(p); } }
  const doldur = (g, P) => { for (const p of P.l) g.fill(p); };
  const rotA = (p, o, a) => { const c = Math.cos(a), s = Math.sin(a), x = p[0] - o[0], y = p[1] - o[1]; return [o[0] + x * c - y * s, o[1] + x * s + y * c]; };

  function yap(o) {
    const yas = o.yas ?? .45, cins = o.cins || 'k', f = o.f || 1, donem = o.donem || (yas < .2 ? 'cocuk' : '1600');
    const S = (o.boy || 400) * yt('boyK', yas), X = o.x || 0, Y = o.y || 0;
    const T = p => [X + p[0] * S * f, Y + p[1] * S];
    const koyu = new Parca(), acik = new Parca(), vurgu = new Parca(), arka = new Parca(), ic = new Parca(), ic2 = new Parca(), ust = new Parca(), ustAcik = new Parca();   // ic2 (v5): vurgu kumaş üstünde koyu kıvrım; ic (v2): siluetin üstüne açık iç kesik çizgiler (kıvrım, yaka, kemer, yen, saç teli)
    const cizI = pts => { const q = new Path2D(); sp(q, pts.map(T), false, .8); ic.addPath(q); }, cizW = pts => { const q = new Path2D(); sp(q, pts, false, .8); ic.addPath(q); };   // arka: gövdenin ARKASINDA kalan vurgu (pelerin)
    const add = (P, pts, cl = true, k = .85) => { const q = new Path2D(); sp(q, pts.map(T), cl, k); P.addPath(q); };
    const addW = (P, pts, cl = true, k = .85) => { const q = new Path2D(); sp(q, pts, cl, k); P.addPath(q); };   // dünya noktaları (bp çıktısı)
    const uk = yt('uzuvK', yas), basR = yt('basR', yas), omuz = yt('omuz', yas) * (cins === 'e' ? 1.12 : 1), bel = yt('bel', yas), boyun = yt('boyun', yas);
    const poz = o.poz || 'dur', otur = poz === 'otur' || poz === 'yatak';   // yatak: bacaklar kalça hizasında düz öne, üst gövde egim ile geriye yaslanır
    const kos = poz === 'kos';
    const kalcaY0 = yt('kalcaY', yas);
    // ── bacaklar: HAREKET (araclar/hareket) yürüyüş çözücüsü varsa ondan; yoksa duruş ──
    // HAREKET uzayı: ayak y=120, kalça x=40, boy ≈ 95 birim → yerel = ((x-40)/95, (y-120)/95)
    let ayak = [[-.03, 0], [.035, 0]], diz = [[-.025, -.25], [.03, -.25]], kalca = [0, kalcaY0], bob = 0;
    if ((poz === 'yuru' || kos) && typeof HAREKET !== 'undefined') {
      const g = kos ? HAREKET.yuruyus({ tip: 'kos', uyluk: 23, baldir: 23 }) : HAREKET.yuruyus({ tip: o.surun ? 'surun' : 'yuru' });
      const pz = g.poz(o.faz || 0, o.go ?? 1), hk = p => [(p[0] - 40) / 95 * (-kalcaY0 / .5), (p[1] - 120) / 95 * (-kalcaY0 / .5)];
      kalca = hk(pz.kalca); bob = kalca[1] - kalcaY0; kalca = [kalca[0], kalcaY0 + bob];
      ayak = pz.ayaklar.map(a => hk(a.bilek)); diz = pz.ayaklar.map(a => hk(a.diz));
      if (pz.on === 0) { ayak.reverse(); diz.reverse(); }   // [arka, ön]
    }
    if (otur) { kalca = [0, -.3]; diz = [[.2, -.31], [.22, -.3]]; ayak = [[.2, -.02], [.24, 0]]; }
    if (poz === 'yatak') { diz = [[.24, -.3], [.25, -.29]]; ayak = [[.5, -.3], [.5, -.29]]; }
    // ── gövde ekseni: kalçadan omza; eğilme (kambur + egim + koşu) ──
    const egim = yt('kambur', yas) + (o.egim || 0) + (kos ? .2 : 0) + (poz === 'otur' ? .05 : 0);
    const H0 = kalca, gov = p => rotA([H0[0] + p[0], H0[1] + p[1]], H0, egim);
    const govdeBoy = (1 + kalcaY0) - 2 * basR - boyun;          // kalçadan omuz çizgisine
    const om = -govdeBoy, belY = -govdeBoy * .42;
    const imparator = donem === '1816';
    // üst gövde (korse / ceket): omuz kavisli, bel daralır; kutu değil
    const govdeP = [[-omuz * .96, om + .028], [-omuz * .62, om + .004], [0, om - .004], [omuz * .62, om + .004], [omuz * .98, om + .03],
      [omuz * .9, om + .1], [bel * 1.05, imparator ? belY * 1.55 : belY], [bel * .95, 0], [-bel * .95, 0], [-bel * 1.05, imparator ? belY * 1.55 : belY], [-omuz * .92, om + .1]];
    add(koyu, govdeP.map(gov));
    cizI([gov([-omuz * .5, om + .012]), gov([0, om + .055]), gov([omuz * .5, om + .012])]);   // v2: yaka kesiği (kavis; düz beyaz dikdörtgen değil)
    if (cins === 'e') cizI([gov([-omuz * .7, om + .2]), gov([-omuz * .2, belY + .02]), gov([omuz * .5, om + .16])]);   // ceket/cübbe göğüs kıvrımı (çapraz)
    // boyun ve baş
    const bo = gov([.01, om - boyun * .2]), basC0 = gov([.012 + yt('basOne', yas), om - boyun - basR * .92]);
    const basC = [basC0[0] + yt('basOne', yas) * .6, basC0[1] + yt('basOne', yas) * .5];
    const bEg = (o.basEgim || 0) + egim * .4;
    uzuv(koyu, T(bo), T([basC[0] - .004, basC[1] + basR * .5]), basR * .62 * S, basR * .56 * S);
    // baş: hafif yumurta, profilde burun ve çene çıkıntısı (küçük); göz YOK
    const bp = (x, y) => T(rotA([basC[0] + x * basR, basC[1] + y * basR], basC, bEg));
    { const q = new Path2D(); const cocuk = yas < .2;
      const pts = [[0, -1], [.6, -.86], [.84, -.42], [.86, -.08], [cocuk ? .93 : 1.0, .08], [.86, .22], [.84, .44], [.66, .76], [.2, 1.0], [-.34, .9], [-.74, .56], [-.88, .02], [-.72, -.62]];
      sp(q, pts.map(([x, y]) => bp(x, y)), true, .8); koyu.addPath(q); }
    // saç
    const sc = sacP(yas, cins, o.sac), rz = o.ruzgar || 0;
    { // kapak: başın üst-arka yarısı; alın açık bırakılır (profil okunur)
      const k = sc.kapak;
      if (k > .02) addW(koyu, [[.5, -1.08 + (1 - k) * .1], [.86, -.62], [.62, -.66], [.1, -.8], [-.5, -.5], [-.9, .05 + (1 - k) * .2], [-1.02, -.4], [-.72, -.94]].map(([x, y]) => bp(x, y)), true, .9);
      if (sc.bob > .02) { const b = sc.bob;   // küt saç: tepeden enseye ve çene hizasına tek kütle + kısa perçem
        addW(koyu, [[-.1, -1.1], [-.85, -.86], [-1.1, -.2], [-1.06, .4 + .25 * b], [-.72, .7 + .2 * b], [-.42, .55], [-.5, 0], [-.2, -.6]].map(([x, y]) => bp(x, y)));
        addW(koyu, [[.1, -1.05], [.7, -.74], [.72, -.46], [.3, -.62], [-.1, -.7]].map(([x, y]) => bp(x, y))); }
      if (sc.kuyruk > .02) { // uzun saç: başın arkasından geniş tek kütle hâlinde sırta iner (kol gibi ince kıvrım değil); uç rüzgârla savrulur
        const K = sc.kuyruk, uz = 1.2 + K * 2.2, r2 = rz + .1;
        addW(koyu, [[-.2, -1.08], [-.95, -.8], [-1.22, -.1], [-1.3 - r2 * .2, .9], [-1.38 - r2 * .9, uz * .82], [-1.1 - r2 * 1.3, uz], [-.6 - r2 * .8, uz * .9], [-.32, uz * .6], [-.12, 1.2], [-.08, .5], [-.2, -.3]].map(([x, y]) => bp(x, y)), true, .8);
      }
      if (sc.topuz > .02) { const r = .38 * sc.topuz; ell(koyu, bp(-.86, -.32), r * basR * S, r * basR * S * .92); if (r > .2) cizW([[-.62, -.6], [-.86, -.66], [-1.08, -.4]].map(([x, y]) => bp(x, y))); }
      if (sc.kapak > .5 && o.sapka !== 'tac532') cizW([[.4, -.96], [-.1, -.86], [-.6, -.56], [-.82, -.1]].map(([x, y]) => bp(x, y)));   // v2: saç teli kesiği
      if (sc.sakal > .3) { cizW([[.6, .5], [.5, .86], [.2, 1.0]].map(([x, y]) => bp(x, y))); }
      if (sc.sakal > .02) { const s = sc.sakal; addW(koyu, [[.7, .4], [.82, .78 + .3 * s], [.4, 1.12 + .35 * s], [-.1, 1.0 + .2 * s], [-.2, .7], [.3, .55]].map(([x, y]) => bp(x, y))); }
    }
    if (cins === 'k' && yas > .82 && !o.sapka && !o.sac) { addW(koyu, [[-.2, -1.06], [-.9, -.84], [-1.08, -.3], [-.9, -.12], [-.5, -.5], [.1, -.86]].map(([x, y]) => bp(x, y)), true, .8); cizW([[.1, -.86], [-.5, -.5], [-.9, -.12]].map(([x, y]) => bp(x, y))); }   // v2: yaşlı kadın: başın arkasında küçük başlık (yüz, kulak, ense açık: başörtüsü okunmasın)
    // şapka / taç
    if (o.sapka === 'tac532') { // v5b (Tur 13): stemma ALNIN ÜSTÜNDE, başın tepesini saran AÇIK (altın/inci kâğıdı) bant: göz bağı / vizör okunmasın, koyu başta okunur.
      // Tek merkez taş (vurgu); üç taş 'üç göz' okunuyordu. Bant tepeyi izler (köşeli düz tepe yok). Kulak yanında kısa iki inci (pendilia; tespih okunmasın diye 2).
      const band = new Path2D(); sp(band, [[-.8, -.36], [-.78, -.56], [-.4, -.7], [.2, -.72], [.6, -.62], [.72, -.46], [.6, -.4], [.2, -.5], [-.4, -.48], [-.74, -.3]].map(([x, y]) => bp(x, y)), true, .7); ustAcik.addPath(band);   // v8 (Theodora, 13 Aralık): bant başın İÇİNDE, alın hattında (tepeyi saran bant küçük boyda hale okunuyordu); okre R.okre ile
      { const c = bp(.24, -.6), q = new Path2D(); q.rect(c[0] - basR * S * .09, c[1] - basR * S * .08, basR * S * .18, basR * S * .16); vurgu.addPath(q); }
      for (let k2 = 0; k2 < 2; k2++) ell(koyu, bp(-.34, .92 + k2 * .24), basR * S * .09, basR * S * .1); }   // pendilia başın altında, boyun yanında koyu (başın üstünde açık nokta 'göz' okunuyordu)
    // v3: geniş mücevher yaka (6. yy imparatorluk giysisi): omuzları saran koyu bant + açık taş sırası
    if (o.yaka) { const YK2 = o.imza === 'manto' ? ust : koyu; addW(YK2, [gov([-omuz * .9, om + .028]), gov([0, om - .01]), gov([omuz * .9, om + .028]), gov([omuz * .82, om + .058]), gov([0, om + .044]), gov([-omuz * .82, om + .058])].map(T), true, .8);   // v5b: yaka dar şerit (yakın planda bütün omzu kaplıyordu)
      for (let i = 0; i < 7; i++) { const u = i / 6, c = T(gov([lerp(-omuz * .72, omuz * .72, u), om + .03 + Math.sin(u * Math.PI) * .012])); const q = new Path2D(); q.ellipse(c[0], c[1], S * .0042, S * .0048, 0, 0, TAU); (o.imza === 'manto' ? ustAcik : acik).addPath(q); } }
    if (o.sapka === 'tac') { // v3: Rudolf'un taç biçimi (sade): taç halkası + iki yarım kubbe (mitra) + ortada kemer; sivri masal dişi yok, haç yok
      addW(koyu, [[-.84, -.62], [-.86, -.98], [.8, -1.0], [.8, -.6], [0, -.7]].map(([x, y]) => bp(x, y)), true, .4);
      for (const sx of [-.42, .38]) { const q = new Path2D(); const c = bp(sx, -1.0); q.ellipse(c[0], c[1], basR * S * .38, basR * S * .36, 0, Math.PI, TAU); koyu.addPath(q); }
      const ka = new Path2D(), k0 = bp(-.04, -.98), k1 = bp(-.02, -1.5), k2 = bp(0, -.98); ka.moveTo(k0[0] - basR * S * .07, k0[1]); ka.quadraticCurveTo(k1[0], k1[1] - basR * S * .1, k2[0] + basR * S * .07, k2[1]); ka.lineTo(k2[0] - basR * S * .07, k2[1]); ka.quadraticCurveTo(k1[0], k1[1] + basR * S * .08, k0[0] + basR * S * .07, k0[1]); ka.closePath(); koyu.addPath(ka);
      for (let i = 0; i < 4; i++) { const c = bp(-.6 + i * .4, -.8); const q = new Path2D(); q.ellipse(c[0], c[1], basR * S * .07, basR * S * .08, 0, 0, TAU); acik.addPath(q); } }
    if (o.sapka === 'fotr') addW(koyu, [[-1.3, -.7], [1.4, -.74], [1.2, -.62], [.72, -.84], [.66, -1.4], [-.1, -1.5], [-.74, -1.34], [-.8, -.84], [-1.2, -.6]].map(([x, y]) => bp(x, y)), true, .6);
    if (o.sapka === 'bere') addW(koyu, [[-.95, -.62], [-.9, -1.1], [-.2, -1.32], [.7, -1.12], [.92, -.74], [.2, -.86]].map(([x, y]) => bp(x, y)));
    // ── giysinin alt kısmı (etek / pantolon) ──
    const hem = (yas < .2 ? -.12 : 0);
    const ayakO = ayak[1], ayakA = ayak[0];
    const yuru = poz === 'yuru' || kos;
    if (cins === 'k' && poz === 'yatak') addW(koyu, [gov([-bel * 1.05, belY]), gov([bel * 1.05, belY]), [.3, -.36], [.56, -.34], [.56, -.25], [.1, -.24], [-.12, -.27]].map(T), true, .5);
    else if (cins === 'k' && otur && donem !== '1920') {   // oturan kadın: etek dizden öne, sonra yere
      addW(koyu, [gov([-bel * 1.05, belY]), gov([bel * 1.05, belY]), [.28, -.33], [.31, -.2], [.3, -.01], [.02, -.01], [-.08, -.2], [-.14, -.3]].map(T), true, .5);
    } else if (cins === 'k' && donem !== '1920') {
      // uzun etek: bel → etek ucu; uç ayakların öne/arkaya açılmasını izler; dönemle biçim değişir
      const gen = (donem === '1600' ? .21 : donem === '1816' ? .13 : donem === '1870' ? .16 : donem === '532' ? .15 : donem === 'cocuk' ? .17 : .2) * L(.92, 1.12, C((yas - .3) / .6));   // v2: etek yaşla dolgunlaşır
      const bY = imparator ? belY * 1.55 : belY;
      const onU = Math.max(gen, (ayakO[0] - kalca[0]) + .06), arU = Math.max(gen * (donem === '1870' ? 1.25 : 1), -(ayakA[0] - kalca[0]) + .06);
      const sv = rz * .05 + (kos ? -.06 : 0);
      const uY = Math.min(-.01, hem - .01);
      // bel noktaları gövdeyle birlikte eğilir (gov), etek ucu yerde (mutlak y)
      const wL = gov([-bel * 1.02, bY]), wR = gov([bel * 1.02, bY]), hx = kalca[0], kY = kalca[1];
      const mid = (u, x) => [hx + x, L(wR[1], uY, u)];
      const P = [wL, wR,
        mid(.3, onU * (donem === '1600' ? .6 : .5)), mid(.65, onU * (donem === '1600' ? .86 : .97) + sv * .3), [hx + onU + sv, uY], [hx + onU * .4, uY + .008], [hx - arU * .4, uY + .008], [hx - arU + sv, uY],
        mid(.65, -arU * (donem === '1600' ? .86 : .96) + sv * .3), mid(.3, -arU * (donem === '1600' ? .6 : donem === '1870' ? .95 : .5))];
      add(koyu, P, true, .7);
      if (hem < -.02) for (const k of [0, 1]) uzuv(koyu, T([kalca[0] + (k ? .02 : -.02), uY]), T(ayak[k]), .036 * S, .03 * S);
      // v2: ayak etek içinde; yalnız yürürken öndeki ayağın burnu etek ucundan görünür (havada ayak okunmasın)
      if (hem < -.02) for (const a of [ayakA, ayakO]) add(koyu, [[a[0] - .02, a[1] - .012], [a[0] + .05, a[1] - .01], [a[0] + .056, a[1]], [a[0] - .02, a[1]]], true, .4);
      else if (yuru && ayakO[0] - hx > onU * .7) add(koyu, [[ayakO[0] - .01, -.012], [ayakO[0] + .05, -.01], [ayakO[0] + .056, 0], [ayakO[0] - .01, 0]], true, .4);
      // iç kesikler: etek kıvrımları (merkezden kaydırılmış, haç okunmasın), bel kemeri, etek ucu payı
      for (let i = 0; i < 4; i++) { const u = (i + .5) / 4, w0 = L(wL[0], wR[0], .15 + u * .7), w1 = L(wL[1], wR[1], .15 + u * .7) + .03, x1 = hx + L(-arU * .78, onU * .78, u) + sv * .6; cizI([[w0, w1], [L(w0, x1, .5) + (u - .5) * .02, L(w1, uY, .55)], [x1, uY - .014]]); }   // yerel koordinat (T ile)
      cizI([wL, [hx, (wL[1] + wR[1]) / 2 + .012], wR]);   // bel kemeri
      cizI([[hx - arU * .9, uY - .03], [hx, uY - .022], [hx + onU * .9, uY - .03]]);   // etek ucu payı
    }
    if (cins === 'e' || donem === '1920') {
      // bacaklar ayrı yol: kalça → diz → bilek; ayakkabı
      const w0 = .062 * uk, w1 = .04 * uk;
      const uzunTunik = donem === '532';   // v5 (Tur 13): 532 erkek: tunik baldıra iner, bacak yalnız kalın çizme olarak görünür (çöp bacak / çubuk ayak okunuyordu)
      for (const k of [0, 1]) {
        if (uzunTunik) { const a = ayak[k], d = diz[k]; if (otur) uzuv(koyu, T(d), T(a), .05 * S * uk, .042 * S * uk); else uzuv(koyu, T([L(d[0], a[0], .55), -.1]), T(a), .046 * S * uk, .04 * S * uk);
          add(koyu, [[a[0] - .022, a[1] - .022], [a[0] + .045, a[1] - .014], [a[0] + .058, a[1] - .003], [a[0] + .054, a[1]], [a[0] - .026, a[1]]], true, .5); continue; }
        if (donem === 'cubbe' && otur) { add(koyu, [[.24, -.03], [.34, -.025], [.35, 0], [.24, 0]], true, .4); continue; }   // ayakta cübbe baldırda biter: bacaklar görünür (erkek okunur)
        const h = [kalca[0] + (k ? .015 : -.015), kalca[1] - .01];
        uzuv(koyu, T(h), T(diz[k]), w0 * S * (cins === 'e' ? 1 : .8), w1 * S);
        uzuv(koyu, T(diz[k]), T(ayak[k]), w1 * S, .028 * S * uk);
        add(koyu, [[ayak[k][0] - .025, ayak[k][1] - .02], [ayak[k][0] + .055, ayak[k][1] - .012], [ayak[k][0] + .06, ayak[k][1]], [ayak[k][0] - .028, ayak[k][1]]], true, .4);
      }
      if (cins === 'k') { // 1920 elbise: düşük bel, diz altı
        addW(koyu, [gov([-bel * 1.05, belY * .6]), gov([bel * 1.05, belY * .6]), [kalca[0] + .16, -.2], [kalca[0] + .02, -.19], [kalca[0] - .15, -.2]].map(T), true, .6);
      } else if (donem === '1600') { // kısa pelerin + şişkin pantolon
        add(koyu, [[-bel * 1.1, 0], [bel * 1.1, 0], [.1, .12], [-.1, .12]].map(([x, y]) => [kalca[0] + x, kalca[1] + y]), true, .8);
      } else if (donem === 'cubbe') {
        // erkek cübbesi (Tur 2): omuzdan yere düz ve geniş, belsiz (kadın elbisesi okunmasın); oturunca dizden öne ve yere dökülür
        if (otur) addW(koyu, [gov([-omuz * .98, om + .06]), gov([omuz * .98, om + .06]), gov([omuz * .8, -.04]), [.3, -.32], [.32, -.2], [.3, -.01], [.04, -.01], [-.06, -.2], [-.14, -.3]].map(T), true, .5);
        else addW(koyu, [gov([-omuz * .98, om + .06]), gov([omuz * .98, om + .06]), gov([omuz * .9, om * .5]), gov([omuz * .84, belY * .2]), [kalca[0] + .16 + (ayakO[0] - kalca[0]) * .3, -.13], [kalca[0] - .16 + (ayakA[0] - kalca[0]) * .3, -.14], gov([-omuz * .84, belY * .2]), gov([-omuz * .9, om * .5])].map(T), true, .55);
      }
      if (donem === 'cubbe' && !otur) { for (const s of [-1, 1]) cizI([gov([s * omuz * .3, belY * .2]), [kalca[0] + s * .07 + (s > 0 ? ayakO[0] - kalca[0] : ayakA[0] - kalca[0]) * .2, -.16]]); cizI([gov([-omuz * .8, belY * .25]), gov([omuz * .8, belY * .22])]); }   // v2: iki çapraz kıvrım + kuşak (dikey orta çizgi YOK: kaftan + şerit + kuşak = haç)
      if (false) {
      } else if (donem === '532') { // tunik (diz altı) + omuzdan iğneyle tutturulmuş uzun pelerin (chlamys), arkadan baldıra iner
        if (otur) addW(koyu, [gov([-omuz * .9, om + .06]), gov([omuz * .9, om + .06]), gov([bel * 1.1, 0]), [diz[1][0] + .04, -.34], [diz[1][0] + .05, -.2], [diz[1][0] - .04, -.17], [kalca[0] - .1, -.26]].map(T), true, .5);   // oturan: tunik dize ve baldıra dökülür
        else { const onT = Math.max(.12, ayakO[0] - kalca[0] + .05), arT = Math.max(.12, kalca[0] - ayakA[0] + .05);
          addW(koyu, [gov([-omuz * .9, om + .06]), gov([omuz * .9, om + .06]), gov([bel * 1.1, 0]), [kalca[0] + onT, -.085], [kalca[0] + onT * .3, -.078], [kalca[0] - arT * .3, -.078], [kalca[0] - arT, -.085], gov([-bel * 1.1, 0])].map(T), true, .5);
          cizI([[kalca[0] - arT * .9, -.1], [kalca[0], -.094], [kalca[0] + onT * .9, -.1]]); }   // etek ucu şeridi (clavus/segmentum yerine sade)
        if (!(o.kolPelerin ?? true)) addW(koyu, [gov([omuz * .7, om + .02]), gov([-omuz * 1.1, om + .04]), [kalca[0] - .2 - rz * .05, -.04], [kalca[0] - .08, -.03], gov([omuz * .2, om * .5])].map(T), true, .6);   // eski arka pelerin (kollar açıkken)
      } else if (donem === '1816') { // frak kuyruğu
        add(koyu, [[-bel, belY * .3], [bel * .4, 0], [-.05, .2], [-.12, .22]].map(([x, y]) => [kalca[0] + x, kalca[1] + y]), true, .7);
      }
    }
    // ── kollar: ayrı yol (üst kol + ön kol + el), arka kol önce ──
    const kolU = .17, onU = .155, wU = .05 * uk * (cins === 'e' ? 1.1 : 1), wO = .038 * uk, elR = .019 * (yas < .2 ? 1.15 : 1);
    let kolO = o.kolO || [.12, .1], kolA = o.kolA || [-.05, .08];
    if (kos) { const ph = Math.sin((o.faz || 0) * TAU); kolO = [.5 + ph * .7, 1.5]; kolA = [.5 - ph * .7, 1.5]; }
    else if (poz === 'yuru' && !o.kolO) { const ph = Math.sin((o.faz || 0) * TAU) * (o.go ?? 1); kolO = [.1 + ph * .32, .25]; kolA = [.05 - ph * .32, .25]; }
    const kol = ([a, d], yan) => {
      d = C(d, .08, 2.6);   // dirsek hep biraz bükük (düz kalkık kol yok)
      const sh = gov([yan * omuz * .6 + .01, om + .045]);
      const eg = egim * (o.kolEgim ?? .3);   // v3: gövde eğilince kol yerçekimiyle sarkar (eğimin yalnız %30'u): yaşlıda öne uzanan düz kol okunmasın
      const el1 = [sh[0] + Math.sin(a + eg) * kolU, sh[1] + Math.cos(a + eg) * kolU];
      const el2 = [el1[0] + Math.sin(a + d + eg) * onU, el1[1] + Math.cos(a + d + eg) * onU];
      return { sh, dir: el1, el: el2, ang: a + d + eg };
    };
    const KA = kol(kolA, -1), KO = kol(kolO, 1);
    // v2: el gösterilmez (kodun zayıf yanı): ön kol genişleyen bir YEN ile biter; yen ağzı iç kesikle işaretlenir. o.el === true eski el.
    const kolCiz = (k, P, on = true) => { uzuv(P, T(k.sh), T(k.dir), wU * S, wO * S * 1.05);
      if (o.el) { uzuv(P, T(k.dir), T(k.el), wO * S, wO * S * .9); ell(P, T([k.el[0] + Math.sin(k.ang) * elR * .7, k.el[1] + Math.cos(k.ang) * elR * .7]), elR * S * .85, elR * S * 1.15, -k.ang * f); return; }
      const ex = [k.el[0] + Math.sin(k.ang) * elR * 1.2, k.el[1] + Math.cos(k.ang) * elR * 1.2]; uzuv(P, T(k.dir), T(ex), wO * S, wO * S * 1.55);   // yen: bileğe doğru genişler
      const nx = Math.cos(k.ang), ny = -Math.sin(k.ang), yw = wO * .7; if (on) cizI([[k.el[0] + nx * yw, k.el[1] + ny * yw], [k.el[0] - nx * yw, k.el[1] - ny * yw]]); };
    // v5 (Tur 13): 532'de kollar pelerin/manto altında (o.kolPelerin, 532'de varsayılan): sosis kol ve el ele tutuşma okuması kalkar.
    // o.kolCik (0..1): öndeki ön kol pelerin kenarından çıkar (konuşma jesti; yalnız yen görünür, bel-göğüs hizasında)
    const gizli = o.kolPelerin ?? (donem === '532' && poz !== 'kos');
    if (!gizli) { kolCiz(KA, koyu, false); kolCiz(KO, koyu); }   // arkadaki kolun yen kesiği gövdenin üstüne düşmesin
    else {
      const manto = o.imza === 'manto', P = manto ? vurgu : koyu, r1 = rz * .05;
      // v5b: pelerin sırtı ve omuzları örter; ön kenarı omuzdan bele dik iner (öndeki kol içinde), sonra çaprazlama arkaya: elbisenin/tuniğin önü görünür (dikdörtgen levha okunmasın)
      const dz = otur ? -.29 : (cins === 'k' ? -.1 : -.12);
      addW(P, [gov([-omuz * 1.16, om + .04]), gov([-omuz * .2, om - .006]), gov([omuz * .98, om + .028]), gov([omuz * 1.08, om + .1]), gov([omuz * 1.02, belY * .9]), gov([cins === 'e' ? bel * 1.1 : omuz * .7, belY * .3]),
        [kalca[0] + (otur ? .1 : cins === 'e' ? .06 : .02), otur ? -.3 : -.3], [kalca[0] - .1 - r1, dz], [kalca[0] - .2 - r1 * 1.4, dz + .01], gov([-omuz * 1.2, belY * .4])].map(T), true, .6);
      const fold = manto ? (pts => { const q = new Path2D(); sp(q, pts.map(T), false, .8); ic2.addPath(q); }) : cizI;
      fold([gov([omuz * .7, om + .05]), gov([-omuz * .1, belY * .6]), [kalca[0] - .16 - r1, dz + .03]]);
      fold([gov([omuz * .2, om + .04]), gov([-omuz * .6, belY * .4]), [kalca[0] - .19 - r1, dz + .03]]);
      fold([gov([omuz * .9, om + .12]), gov([omuz * .5, belY * .7]), [kalca[0] - .04, -.34]]);
      if (manto) { const q = new Path2D(); sp(q, [gov([omuz * .98, belY * .85]), gov([omuz * .66, belY * .25]), [kalca[0] + .02, -.29], [kalca[0] - .1, dz - .01]].map(T), false, .8); ic.addPath(q); }   // işlemeli kenar (açık kesik; bordür)
      if (o.kolCik) { const u = C(o.kolCik), sh = gov([omuz * .95, belY * .75]), a = L(.25, .85, u), e = [sh[0] + Math.sin(a) * .08, sh[1] + Math.cos(a) * .08];
        uzuv(ust, T(sh), T(e), .046 * S * uk, .056 * S * uk); const nx = Math.cos(a), ny = -Math.sin(a); cizI([[e[0] + nx * .022, e[1] + ny * .022], [e[0] - nx * .022, e[1] - ny * .022]]); }
    }
    if (donem === '1816' && cins === 'k') for (const s of [-1, 1]) ell(koyu, T(gov([s * omuz * .62, om + .05])), .045 * S, .04 * S);   // kabarık kısa kol
    if (donem === '1600') { // tırtıl yaka (koyu, açık değil: beyaz yaka/hale okunmasın)
      const q = new Path2D(); const c = T(gov([.01, om - boyun * .3])); q.ellipse(c[0], c[1], basR * S * 1.05, basR * S * .36, 0, 0, TAU); koyu.addPath(q); }
    // yaşlı: baston (öndeki elden yere; o.baston === false ile kapanır)
    if ((o.baston ?? yas > .82) && !kos && !o.elde) { const e = T([KO.el[0] + .01, KO.el[1] + .01]), y0 = Y; const q = new Path2D(); q.moveTo(e[0] - .006 * S, e[1] - .02 * S); q.lineTo(e[0] + .1 * S * f, y0); q.lineTo(e[0] + .113 * S * f, y0); q.lineTo(e[0] + .008 * S, e[1] - .02 * S); q.closePath(); koyu.addPath(q);
      const h = new Path2D(); h.ellipse(e[0], e[1] - .02 * S, .02 * S, .012 * S, 0, 0, TAU); koyu.addPath(h); }
    // ── elde nesne (açık katman: kâğıt rengi, koyu kenar) ──
    const elP = [KO.el[0] + Math.sin(KO.ang) * elR, KO.el[1] + Math.cos(KO.ang) * elR];
    if (o.elde === 'tomar') { // sarılı kâğıt tomarı: kapsül + bağ (tabak/yumurta okunmasın diye uzun ve ince)
      const c = T(elP), Lt = .11 * S, r = .017 * S, ang = (KO.ang * f) - Math.PI / 2 * f + (f > 0 ? -.4 : .4); const q = new Path2D();
      const ux = Math.cos(ang), uy = Math.sin(ang), nx = -uy, ny = ux, a0 = [c[0] - ux * Lt * .5, c[1] - uy * Lt * .5], a1 = [c[0] + ux * Lt * .5, c[1] + uy * Lt * .5];
      q.moveTo(a0[0] + nx * r, a0[1] + ny * r); q.lineTo(a1[0] + nx * r, a1[1] + ny * r); q.ellipse(a1[0], a1[1], r * .45, r, ang, -Math.PI / 2, Math.PI / 2); q.lineTo(a0[0] - nx * r, a0[1] - ny * r); q.ellipse(a0[0], a0[1], r * .45, r, ang, Math.PI / 2, Math.PI * 1.5); q.closePath(); acik.addPath(q);
      const b = new Path2D(); b.moveTo(c[0] + nx * r * 1.05 + ux * r * .6, c[1] + ny * r * 1.05 + uy * r * .6); b.lineTo(c[0] - nx * r * 1.05 + ux * r * .6, c[1] - ny * r * 1.05 + uy * r * .6); b.lineTo(c[0] - nx * r * 1.05 + ux * r * 1.3, c[1] - ny * r * 1.05 + uy * r * 1.3); b.lineTo(c[0] + nx * r * 1.05 + ux * r * 1.3, c[1] + ny * r * 1.05 + uy * r * 1.3); b.closePath(); koyu.addPath(b); }
    if (o.elde === 'mektup') { const c = T(elP), w = .07 * S, h = .05 * S; const q = new Path2D(); q.rect(c[0] - w * (f > 0 ? .2 : .8), c[1] - h * .9, w, h); acik.addPath(q); }
    if (o.elde === 'kitap') { const c = T(elP), w = .075 * S, h = .1 * S; const q = new Path2D(); q.rect(c[0] - w * .5, c[1] - h * .8, w, h); koyu.addPath(q); }
    // ── imza nesnesi (vurgu) ──
    if (o.imza === 'toka') { // saçta toka: başın yanında (arkasında değil), küçük fiyonk
      const c = bp(sc.topuz > .3 ? -.7 : -.62, sc.topuz > .3 ? -.62 : -.5), r = basR * S * .3;
      const q = new Path2D(); q.moveTo(c[0], c[1]); q.lineTo(c[0] - r * 1.3 * f, c[1] - r * .9); q.lineTo(c[0] - r * 1.2 * f, c[1] + r * .8); q.closePath();
      q.moveTo(c[0], c[1]); q.lineTo(c[0] + r * .9 * f, c[1] - r * .9); q.lineTo(c[0] + r * 1.0 * f, c[1] + r * .7); q.closePath(); vurgu.addPath(q); ell(vurgu, c, r * .38, r * .38);
    }
    if (o.imza === 'bros') { const c = T(gov([omuz * .45, om + .07])); ell(vurgu, c, basR * S * .28, basR * S * .34); }
    if (o.imza === 'pelerin') { // omuzdan yere uzun pelerin (imparatorluk moru gibi tek renk), sırtta; ön omuzda iğne
      const P = new Path2D(); sp(P, [gov([omuz * .7, om + .01]), gov([-omuz * 1.15, om + .03]), [kalca[0] - .24 - rz * .06, -.01], [kalca[0] + .1, -.01], gov([omuz * .3, om * .45])].map(T), true, .6); arka.addPath(P); }
    if (o.imza === 'atki') { // omuzları saran atkı + önden bele inen iki uç (Tur 4: imza nesnesi giysi boyunda; 480'de okunur)
      const P = new Path2D(); sp(P, [gov([-omuz * 1.02, om + .035]), gov([0, om - .012]), gov([omuz * 1.02, om + .035]), gov([omuz * .8, om + .1]), gov([0, om + .07]), gov([-omuz * .8, om + .1])].map(T), true, .8); vurgu.addPath(P);
      for (const s of [.18, .42]) { const Q = new Path2D(); sp(Q, [gov([omuz * s, om + .05]), gov([omuz * (s + .2), om + .05]), gov([omuz * (s + .16) + rz * .02, belY + .03]), gov([omuz * (s - .02) + rz * .02, belY + .04])].map(T), true, .5); vurgu.addPath(Q); } }
    if (o.imza === 'sal') { const P = new Path2D(); sp(P, [[-omuz * 1.05, om + .02], [0, om - .01], [omuz * 1.05, om + .03], [omuz * .7, om + .16], [0, om + .22], [-omuz * .8, om + .16]].map(p => T(gov(p))), true, .8); vurgu.addPath(P); }
    return { koyu, acik, vurgu, arka, ic, ic2, ust, ustAcik, el: T(elP), bas: T(basC), boy: S, omuz: T(gov([0, om])) };
  }
  // yakın plan el (Tur 2): ön kol yeni + el (başparmak ayrı) + isteğe bağlı kalem/tüy. o: {x, y (bilek), s (el boyu px), a (ön kolun geldiği yön, radyan: 0 = sağdan), kav (0 açık .. 1 kapalı), tut: 'kalem'|null}
  // Hassasiyet: parmaklar ayrı ayrı çizilmez (kukla ve uygunsuz şekil riski); el tek kütle + başparmak.
  function el(o) {
    const koyu = new Parca(), acik = new Parca(), s = o.s || 200, a = o.a || 0, kav = o.kav ?? .7, c = Math.cos(a), sn = Math.sin(a);
    const R2 = ([x, y]) => [o.x + x * s * c - y * s * sn, o.y + x * s * sn + y * s * c];   // yerel: +x ön kol yönü (bilekten dirseğe), el -x tarafında
    const sp2 = (pts, k = .8) => { const q = new Path2D(); sp(q, pts.map(R2), true, k); koyu.addPath(q); };
    // Tur 6: bilek daralır, el bilekten geniş (sopa okunmasın): ön kol 1.1 boyunda incelen, avuç + kıvrık parmak kütlesi + başparmak
    sp2([[.08, -.07], [.5, -.11], [1.15, -.16], [1.2, .17], [.5, .11], [.08, .07]], .6);                    // ön kol: dirsekte geniş, bilekte ince
    sp2([[.12, -.08], [-.05, -.17], [-.28, -.2], [-.46, -.13], [-.53, .02], [-.47, .16], [-.25, .21], [-.02, .17], [.12, .08]], .9);   // avuç (bilekten geniş)
    sp2([[-.4, -.14], [-.58, -.1], [-.64, .04], [-.58, .16], [-.44, .17]], .9);                              // kıvrık parmak kütlesi
    sp2([[-.06, -.15], [-.22, -.34], [-.36, -.38], [-.34, -.27], [-.2, -.1]], .8);                           // başparmak
    if (o.tut === 'kalem') { const u = new Path2D(); sp(u, [[-.47, -.2], [-.64, .34], [-.6, .36], [-.43, -.18]].map(R2), true, .3); koyu.addPath(u);   // ince kalem gövdesi (koyu)
      const q = new Path2D(); sp(q, [[-.5, -.2], [-.12, -.8], [.1, -1.05], [0, -.66], [-.42, -.14]].map(R2), true, .8); acik.addPath(q); }      // tüy
    return { koyu, acik, vurgu: new Parca(), arka: new Parca(), uc: R2([-.61, .36]), boy: s };
  }
  // v2 yakın plan YEN (el gösterilmez): kadraj dışından gelen kol, bilekte geniş yen ağzı; elin yerinde yenin karanlık iç gölgesi.
  // o: {x, y (yen ağzı ortası), s (yen genişliği px), a (kolun geldiği yön, radyan: 0 = sağdan), kenar: vurgu şerit genişliği (0..1)}
  function yen(o) {
    const koyu = new Parca(), vurgu = new Parca(), ic = new Parca(), s = o.s || 160, a = o.a || 0, c = Math.cos(a), sn = Math.sin(a);
    const R2 = ([x, y]) => [o.x + x * s * c - y * s * sn, o.y + x * s * sn + y * s * c];
    const q = new Path2D(); sp(q, [[0, -.55], [.6, -.42], [3.2, -.36], [3.3, .36], [.6, .42], [0, .55], [-.06, 0]].map(R2), true, .55); koyu.addPath(q);
    if (o.kenar) { const b = new Path2D(); sp(b, [[0, -.55], [.12 + o.kenar * .25, -.52], [.12 + o.kenar * .25, .52], [0, .55], [-.06, 0]].map(R2), true, .5); vurgu.addPath(b); }
    for (const yy of [-.25, .1]) { const l = new Path2D(); sp(l, [[.9, yy], [1.6, yy + .06], [2.4, yy + .02]].map(R2), false, .8); ic.addPath(l); }   // kumaş kıvrımı kesiği
    return { koyu, acik: new Parca(), vurgu, arka: new Parca(), ic, uc: R2([-.04, 0]), boy: s * 3 };
  }
  // yol dönüşümü: Parca'yı DOMMatrix ile taşı/döndür (uzanan, eğilen figür)
  function donustur(P, m) { const Q = new Parca(); for (const p of P.l) { const q = new Path2D(); q.addPath(p, m); Q.addPath(q); } return Q; }
  // kolay çizim: g'ye koyu + açık + vurgu (renkler o.renk)
  function ciz(g, o, r = {}) {
    const k = yap(o);
    g.save(); if (k.arka.l.length) { g.fillStyle = r.vurgu || '#d08a2a'; doldur(g, k.arka); } g.fillStyle = r.koyu || '#16120f'; doldur(g, k.koyu);
    if (r.acik !== false) { g.fillStyle = r.acik || '#efe6d2'; doldur(g, k.acik); g.strokeStyle = r.koyu || '#16120f'; g.lineWidth = Math.max(1.5, k.boy * .006); for (const p of k.acik.l) g.stroke(p); }
    if (r.vurgu !== false) { g.fillStyle = r.vurgu || '#d08a2a'; doldur(g, k.vurgu); }
    if (k.ic && k.ic.l.length) { g.strokeStyle = r.ic || 'rgba(214,190,146,.8)'; g.lineWidth = Math.max(1.4, k.boy * .0042); g.lineCap = 'round'; for (const p of k.ic.l) g.stroke(p); }
    g.restore(); return k;
  }
  return { yap, ciz, yt, sacP, doldur, el, yen, donustur, Parca };
})();
