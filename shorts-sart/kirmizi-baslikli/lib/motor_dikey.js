// DİKEY KOPYA: gölge ve kâğıt dokusu tuvalleri dik, vinyet dik kareye göre. Kaynak: biyografi/gorsel/lib/motor_kolaj.js
// motor_kolaj.js: ADAY A "arşiv kolajı" ressamı. Her katman ayrı bir kâğıt parçasıdır: kâğıt dokusu + katmanlar arası gölge (masaya
// yapıştırılmış kesik kâğıt). Siluetler siyah kâğıttan kesilmiş gibi: ince fildişi kesim payı (birleşik dış kontur; eklem çizgisi yok).
// Hareket: figür ve nesne "ikişerli" (15 poz/sn: elle kaydırılmış kesik kâğıt), kamera akıcı (30 kare/sn).
// Ton eşlemesi: v (0 mürekkep .. 1 kâğıt) → sıcak arşiv paleti; tek vurgu rengi kehribar.
'use strict';
const KOLAJ = (() => {
  const NK = 9;                                    // katman sayısı (0 arka zemin .. 7 ön); v4: derinlik için 8
  const mkL = () => { const c = makeCanvas(DW, DH); return { c, g: c.getContext('2d') }; };
  const L = Array.from({ length: NK }, () => ({ ton: mkL(), kenar: mkL(), siyah: mkL(), ust: mkL(), kullan: false, p: 1, golge: 1, kirli: {} }));
  let KI = null;   // ışık kenarı için tam boy geçici tuval (ilk kullanımda)
  const KUC = makeCanvas(270, 480), kx = KUC.getContext('2d'), KUC2 = makeCanvas(270, 480), kx2 = KUC2.getContext('2d');   // düşük çözünürlüklü gölge
  // v3 (Tur 7): sahneye göre zemin değeri: palet ailesi (v 0 mürekkep .. 1 kâğıt). Gece serin ve koyu, saray altın, belge krem.
  const PALS = {
    sepya: [[27, 22, 17], [74, 60, 46], [128, 108, 84], [176, 156, 124], [214, 198, 166], [238, 228, 205]],
    gece:  [[10, 11, 16], [26, 30, 40], [52, 56, 66], [96, 94, 96], [160, 150, 136], [226, 214, 190]],
    altin: [[30, 20, 10], [82, 54, 24], [146, 104, 48], [196, 156, 84], [226, 198, 132], [244, 230, 196]],
    krem:  [[34, 28, 22], [96, 82, 64], [156, 140, 112], [204, 190, 160], [230, 220, 196], [246, 240, 224]],
  };
  let PAL = PALS.sepya;
  const renk = (v, a = 1) => { v = clamp(v) * (PAL.length - 1); const i = Math.min(PAL.length - 2, Math.floor(v)), u = v - i, c = PAL[i].map((x, k) => Math.round(lerp(x, PAL[i + 1][k], u))); return `rgba(${c[0]},${c[1]},${c[2]},${a})`; };
  const VURGU = 'rgb(200,128,40)', KAGIT = 'rgb(238,228,205)', SIYAH = 'rgb(24,19,15)';
  // v3: lifli kesim payı deseni (fildişi, düzensiz saydamlık + lif çizgileri), baskı tramı deseni (45° nokta)
  let LIF = null, TRAM = null;
  function desenler(g) {
    if (!LIF) { const c = makeCanvas(256, 256), x = c.getContext('2d'), id = x.createImageData(256, 256), r = rng(31);
      for (let j = 0; j < 256; j++) for (let i = 0; i < 256; i++) { const n = noise2(i / 9, j / 9, 11) * .6 + noise2(i / 2.5, j / 2.5, 12) * .4; const k = (j * 256 + i) * 4;
        id.data[k] = 206; id.data[k + 1] = 192; id.data[k + 2] = 168; id.data[k + 3] = Math.round(clamp(.2 + n * .9) * .82 * 255); }   /* v8 (Theodora, 13 Aralık; HASSASIYET): kesim payı sıcak gri, parlak fildişi değil (koyu zemin önünde baş çevresi hale okunuyordu) */
      x.putImageData(id, 0, 0); x.strokeStyle = 'rgba(222,208,184,.6)'; x.lineWidth = 1.2; for (let i = 0; i < 70; i++) { const a = r() * TAU, x0 = r() * 256, y0 = r() * 256, l = 6 + r() * 18; x.beginPath(); x.moveTo(x0, y0); x.quadraticCurveTo(x0 + Math.cos(a + .4) * l * .5, y0 + Math.sin(a + .4) * l * .5, x0 + Math.cos(a) * l, y0 + Math.sin(a) * l); x.stroke(); }
      LIF = c; }
    if (!TRAM) { const c = makeCanvas(14, 14), x = c.getContext('2d'); x.fillStyle = 'rgba(20,12,6,.55)'; x.beginPath(); x.arc(3.5, 3.5, 2.3, 0, TAU); x.arc(10.5, 10.5, 2.3, 0, TAU); x.fill(); TRAM = c; }
    return { lif: g.createPattern(LIF, 'repeat'), tram: g.createPattern(TRAM, 'repeat') };
  }
  const GOR = {};   // yüklenen gerçek malzeme görselleri (VARLIKLAR.md)
  function gorselYukle(ad, src) { return new Promise(r => { const im = new Image(); im.onload = () => { GOR[ad] = im; r(); }; im.onerror = () => { console.log('görsel yok ' + src); r(); }; im.src = src; }); }
  // kâğıt dokusu (bir kez): lif + leke + gren; katmanlara 'multiply' ile ve yalnız boyalı yerlere (source-atop)
  let DOKU = null;
  function doku() {   // v3: 960×540 kâğıt: leke + lif + gren (2 kat büyütülür)
    if (DOKU) return DOKU; const w = 540, h = 960, c = makeCanvas(w, h), x = c.getContext('2d'), id = x.createImageData(w, h);
    for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const m = noise2(i / 110, j / 110, 3) * .5 + noise2(i / 21, j / 21, 7) * .3 + noise2(i / 3, j / 50, 9) * .2;
      const v = 255 - Math.round(m * 44 + hash2(i, j, 5) * 16); const k = (j * w + i) * 4; id.data[k] = v; id.data[k + 1] = v - 4; id.data[k + 2] = v - 12; id.data[k + 3] = 255; }
    x.putImageData(id, 0, 0); const r = rng(77);
    for (let i = 0; i < 900; i++) { const a = r() * TAU, x0 = r() * w, y0 = r() * h, l = 8 + r() * 40, d = r() < .5; x.strokeStyle = d ? `rgba(120,96,70,${.08 + r() * .12})` : `rgba(255,252,240,${.15 + r() * .2})`; x.lineWidth = .6 + r() * .8;
      x.beginPath(); x.moveTo(x0, y0); x.bezierCurveTo(x0 + Math.cos(a) * l * .3 + r() * 6, y0 + Math.sin(a) * l * .3, x0 + Math.cos(a) * l * .7, y0 + Math.sin(a) * l * .7 + r() * 6, x0 + Math.cos(a) * l, y0 + Math.sin(a) * l); x.stroke(); }
    return (DOKU = c);
  }
  let cam = { x: W / 2, y: H / 2, z: 1 }, kat = 0, st0 = null;
  const R = {
    ad: 'kolaj', VURGU, renk,
    // v2 (Tur 2): yalnız önceki karede boyanan tuvaller temizlenir (kirli bayrağı)
    basla(st, c) { cam = c; st0 = st; PAL = PALS.sepya; R.KENAR_A = .5; R.PAY_A = 1; R._havuz = null; R._isik = null; R._cerceve = null; R._kenarIsik = null; R.PAY_W = 11; for (const l of L) { for (const n in l.kirli) { const q = l[n]; q.g.setTransform(1, 0, 0, 1, 0, 0); q.g.clearRect(0, 0, DW, DH); q.g.globalAlpha = 1; } l.kirli = {}; l.kullan = false; l.p = 1; l.golge = 1; l.sis = 0; } R.kat(0, 1); },
    // katman seç: p paralaks payı, golge 0..1 (katmanın altındaki gölge gücü)
    // v5 (Tur 11): ışık kenarı: siyah kâğıdın ışığa bakan kenarına ince sıcak çizgi (kesik kâğıdın arkadan aydınlanması). Işık noktası havuzun merkezi (ya da o.x/o.y);
    // kalınlık d px (ışığa uzaklıkla büyür), r yarıçapında söner. katlar: hangi katmanların siyahına uygulanır.
    kenarIsik(o = {}) { R._kenarIsik = { renk: o.renk || '255,190,110', d: o.d ?? 5, r: o.r ?? 900, a: o.a ?? .9, katlar: o.katlar || [1, 2, 3], x: o.x, y: o.y }; },
    // v4 (Tur 9): atmosferik açılma: katmanın bütün boyası uzak hava rengine çekilir (sis 0..1). R.sis(a, 'r,g,b') o anki katmana.
    sis(a, renk = '150,130,110') { L[kat].sis = a; L[kat].sisRenk = renk; },
    kat(k, p = 1, golge) { kat = k; const l = L[k]; l.kullan = true; l.p = p; if (golge != null) l.golge = golge;
      for (const q of [l.ton, l.kenar, l.siyah, l.ust]) { baseT(q.g); katDonusum(q.g, cam, p); } },
    KENAR: true,   // kâğıt kenarı: her ton parçasının dışında ince açık kesim kenarı (kolaj kimliği)
    g: () => L[kat].ton.g,
    // ekran x ≥ xb bölgesine kırp (sağdan silme geçişi)
    klip(xb) { const l = L[kat]; for (const q of [l.ton, l.kenar, l.siyah, l.ust]) { q.g.save(); baseT(q.g); q.g.beginPath(); q.g.rect(xb, -20, W - xb + 40, H + 40); q.g.clip(); katDonusum(q.g, cam, l.p); } },
    // herhangi bir yola kırp (pencere kafesi gibi): klipYol(P) … klipBitir()
    klipYol(P) { const l = L[kat]; for (const q of [l.ton, l.kenar, l.siyah, l.ust]) { q.g.save(); q.g.clip(P); } },
    klipBitir() { const l = L[kat]; for (const q of [l.ton, l.kenar, l.siyah, l.ust]) q.g.restore(); },
    ton(P, v, a = 1, o = {}) { const l = L[kat], g = l.ton.g; l.kirli.ton = 1;
      if (R.KENAR && o.kenar !== false && a > .9) { g.save(); g.globalAlpha = R.KENAR_A ?? .5; g.strokeStyle = desenler(g).lif; g.lineWidth = (o.kw || 6) / cam.z; g.lineJoin = 'round'; g.stroke(P); g.restore(); }   // v3: kalın, lifli, düzensiz kesim kenarı (yarı saydam: çizgi değil kâğıt kenarı)
      g.fillStyle = renk(v, a); g.fill(P);
      if (o.tram) { g.save(); g.globalAlpha = o.tram; g.fillStyle = desenler(g).tram; g.fill(P); g.restore(); } },   // baskı tramı (gölgeli parça)
    tonGrad(P, v0, v1, y0, y1) { L[kat].kirli.ton = 1; const g = L[kat].ton.g, gr = g.createLinearGradient(0, y0, 0, y1); gr.addColorStop(0, renk(v0)); gr.addColorStop(1, renk(v1)); g.fillStyle = gr; g.fill(P); },
    // siyah kâğıt: dolgu siyah tuvale, kesim payı (fildişi kalın kontur) kenar tuvaline; birleşince yalnız dış kontur kalır
    koyu(P, o = {}) { const l = L[kat]; l.kirli.siyah = l.kirli.kenar = 1; const g = l.siyah.g, k = l.kenar.g; g.fillStyle = o.renk || SIYAH; k.save(); k.strokeStyle = desenler(k).lif; k.lineWidth = Math.min(o.pay ?? R.PAY_W ?? 6, 7); /* v8: ince kesim payı (en çok 7 px; görünür yarısı 3,5) */ k.globalAlpha = o.payA ?? R.PAY_A ?? 1; k.lineJoin = 'round';   // v3: kalın lifli kesim payı (figür); mimaride ince ve soluk
      for (const p of (P.l || [P])) { if (k.lineWidth > 0) k.stroke(p); g.fill(p); } k.restore(); },
    // v5 (Tur 13): üst tuvale koyu kâğıt (vurgu kumaşın ÜSTÜNE gelen yaka, fibula): siyah tuval her zaman üst tuvalin altında kalıyordu
    ustKoyu(P) { L[kat].kirli.ust = 1; const g = L[kat].ust.g; g.save(); g.fillStyle = SIYAH; g.strokeStyle = 'rgba(214,190,146,.7)'; g.lineWidth = 2; for (const p of (P.l || [P])) { g.fill(p); g.stroke(p); } g.restore(); },
    vurgu(P, a = 1) { L[kat].kirli.ust = 1; const g = L[kat].ust.g; g.save(); g.globalAlpha = a; g.fillStyle = R.VURGU; if (P.l) for (const p of P.l) g.fill(p); else g.fill(P); g.restore(); },
    // okre: diadem bandı (v8): başın içinde, alın hattında sıcak altın tonlu ayrı bant; ince koyu kenar
    okre(P, w = 1.6) { L[kat].kirli.ust = 1; const g = L[kat].ust.g; g.save(); g.fillStyle = 'rgb(172,136,76)'; g.strokeStyle = 'rgba(40,26,14,.8)'; g.lineWidth = w; for (const p of (P.l || [P])) { g.fill(p); g.stroke(p); } g.restore(); },
    acik(P, w = 3) { L[kat].kirli.ust = 1; const g = L[kat].ust.g; g.fillStyle = KAGIT; g.strokeStyle = SIYAH; g.lineWidth = w; for (const p of (P.l || [P])) { g.fill(p); g.stroke(p); } },
    cizgi(P, w = 3, v = 0, a = 1) { L[kat].kirli.ton = 1; const g = L[kat].ton.g; g.save(); g.globalAlpha = a; g.strokeStyle = renk(v); g.lineWidth = w; g.lineCap = 'round'; g.lineJoin = 'round'; g.stroke(P); g.restore(); },
    isik(x, y, r, a = .5) { L[kat].kirli.ton = 1; const g = L[kat].ton.g, gr = g.createRadialGradient(x, y, 0, x, y, r); gr.addColorStop(0, `rgba(255,236,196,${a})`); gr.addColorStop(1, 'rgba(255,236,196,0)'); g.fillStyle = gr; g.fillRect(x - r, y - r, 2 * r, 2 * r); },
    // vurguAlt: siyah kâğıdın ALTINDA kalan vurgu (pelerin gövdenin arkasında), kesim payıyla
    vurguAlt(P) { const l = L[kat]; l.kirli.siyah = l.kirli.kenar = 1; const g = l.siyah.g, k = l.kenar.g; g.fillStyle = R.VURGU; k.strokeStyle = desenler(k).lif; k.lineWidth = 11; for (const p of (P.l || [P])) { k.stroke(p); g.fill(p); } },
    // serbest dolgu (gradyan ya da renk): ton tuvaline, kâğıt kenarı isteğe bağlı
    dolgu(P, fill, a = 1) { const l = L[kat]; l.kirli.ton = 1; const g = l.ton.g; g.save(); g.globalAlpha = a; g.fillStyle = typeof fill === 'function' ? fill(g) : fill; g.fill(P); g.restore(); },
    palet(ad) { PAL = PALS[ad] || PALS.sepya; R.KENAR_A = ad === 'gece' ? .22 : .5; R.PAY_A = ad === 'gece' ? .6 : 1; },
    // yangın için ikinci sıcak ton (vurgudan ayrı): koyu kırmızı-kahve kenardan sarı öze; d: parlaklık
    ates(P, d = 1, o = {}) { const l = L[kat]; l.kirli.ust = 1; const g = l.ust.g; g.save(); g.globalAlpha = o.a ?? 1; const bb = o.kutu;
      if (bb) { const gr = g.createLinearGradient(0, bb[1] + bb[3], 0, bb[1]); gr.addColorStop(0, `rgb(${Math.round(150 + 60 * d)},${Math.round(50 + 40 * d)},20)`); gr.addColorStop(.55, `rgb(${Math.round(220 + 30 * d)},${Math.round(120 + 60 * d)},34)`); gr.addColorStop(1, `rgb(255,${Math.round(214 + 30 * d)},120)`); g.fillStyle = gr; }
      else g.fillStyle = `rgb(232,${Math.round(130 + 60 * d)},40)`;
      for (const p of (P.l || [P])) g.fill(p); g.restore(); },
    // gerçek malzeme parçası (kamu malı görsel): kırpılıp yola göre kesilir; mod 'multiply' (doku) | 'source-over' (yapıştırılmış kesik)
    resim(ad, kaynak, P, hedef, o = {}) { const im = GOR[ad]; if (!im) return; const l = L[kat]; l.kirli.ton = 1; const g = l.ton.g; g.save(); g.beginPath(); g.clip(P); g.globalAlpha = o.a ?? 1; g.globalCompositeOperation = o.mod || 'source-over';
      if (o.filtre) g.filter = o.filtre; const [sx, sy, sw, sh] = kaynak || [0, 0, im.width, im.height], [dx, dy, dw, dh] = hedef; g.drawImage(im, sx, sy, sw, sh, dx, dy, dw, dh); g.restore(); },
    // plan başına tek ışık havuzu (dünya koordinatı, p = 1): dışı kararır, içi ısınır; figür gölgeleri bu ışıktan düşer
    havuz(x, y, r, o = {}) { R._havuz = { x, y, r, kar: o.kar ?? .55, isi: o.isi ?? .35, renk: o.renk || '255,196,120', kat: o.kat, parla: o.parla, huzme: o.huzme, t: o.t || 0 }; R._isik = [x, y]; },
    // koyu ön plan çerçevesi (ekrana yakın, yüksek paralaks): bitir'de en üste
    cerceve(fn) { R._cerceve = fn; },
    kisi(o) { const k = KISI.yap(o);
      if (R._isik && o.golge !== false && !(o.poz === 'yatak' || o.poz === 'otur')) {   // düşen gölge: ayaktan, ışığın ters yönüne, yere yatık (tek kaynak)
        const fx = o.x, fy = o.y, s = clamp((fx - R._isik[0]) / 900, -1.4, 1.4), m = new DOMMatrix([1, 0, -s * .9, -.22, s * .9 * fy, fy * 1.22]);
        const l = L[kat], g = l.ton.g; l.kirli.ton = 1; g.save(); g.globalAlpha = .34; g.fillStyle = 'rgb(16,10,6)'; for (const p of k.koyu.l) { const q = new Path2D(); q.addPath(p, m); g.fill(q); } g.restore(); }
      if (k.arka.l.length) R.vurguAlt(k.arka); R.koyu(k.koyu); if (k.ic && k.ic.l.length) R.ic(k.ic, Math.max(1.6, k.boy * .0042)); if (k.acik.l.length) R.acik(k.acik, Math.max(2, k.boy * .005));
      const tasKoyu = o.sapka === 'tac532' && o.vurgu !== true && k.vurgu.l.length ? k.vurgu.l[0] : null;   // v7 (Theodora, 13 Aralık): taç taşı yalnız vurgu: true figürde VURGU; ötekinde koyu taş (vurgu rengi bölümün kahramanına ait)
      if (k.vurgu.l.length) R.vurgu(tasKoyu ? { l: k.vurgu.l.slice(1) } : k.vurgu);   // v5: BSET.parca ile aynı sıra (iç kesik vurgu kumaşın altında)
      if (k.ust && k.ust.l.length) R.ustKoyu(k.ust); if (k.ustAcik && k.ustAcik.l.length) { if (o.sapka === 'tac532') { R.okre(k.ustAcik.l[0]); if (k.ustAcik.l.length > 1) R.acik({ l: k.ustAcik.l.slice(1) }, Math.max(1.5, k.boy * .003)); } else R.acik(k.ustAcik, Math.max(1.5, k.boy * .003)); } if (tasKoyu) R.ustKoyu({ l: [tasKoyu] });
      if (k.ic2 && k.ic2.l.length) { const e = R.IC_RENK; R.IC_RENK = 'rgba(30,16,12,.55)'; R.ic(k.ic2, Math.max(1.4, k.boy * .0036)); R.IC_RENK = e; } return k; },
    // iç kesik çizgiler (kazıma gibi): siyah kâğıdın üstünde sıcak açık ince çizgi
    ic(P, w = 2) { const l = L[kat]; l.kirli.ust = 1; const g = l.ust.g; g.save(); g.strokeStyle = R.IC_RENK || 'rgba(212,186,140,.78)'; g.lineWidth = w; g.lineCap = 'round'; g.lineJoin = 'round'; for (const p of (P.l || [P])) g.stroke(p); g.restore(); },
    yazi(s, x, y, px, v = 0, o = {}) { L[kat].kirli.ton = 1; const g = L[kat].ton.g; g.save(); g.font = o.font || `600 ${px}px "Cormorant Garamond"`; g.globalAlpha = o.a ?? 1; g.fillStyle = o.vurgu ? R.VURGU : renk(v); g.textAlign = o.align || 'center'; g.textBaseline = 'middle'; if (o.rot) { g.translate(x, y); g.rotate(o.rot); g.fillText(s, 0, 0); } else g.fillText(s, x, y); g.restore(); },
    // kare bitişi: katmanlar arkadan öne; her katman: ton (+doku) → siyah kâğıt (kesim payı + doku) → üst; altına gölge
    bitir(ctx) {
      ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
      // ışık havuzu: dışı kararır (çarpma), içi ısınır (ekran); dünya → ekran (p = 1). v4: havuz.kat verilirse o katmandan sonra uygulanır (ön plan karanlık kalır)
      const havuzUygula = () => {      const hv = R._havuz; if (hv) { const zk = cam.z, sx = (W / 2 + (hv.x - cam.x) * zk) * RS, sy = (H / 2 + (hv.y - cam.y) * zk) * RS, sr = hv.r * zk * RS;
        let gr = ctx.createRadialGradient(sx, sy, sr * .35, sx, sy, sr * 1.6); gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(1, `rgba(12,8,6,${hv.kar})`);
        ctx.fillStyle = gr; ctx.fillRect(0, 0, DW, DH);
        ctx.globalCompositeOperation = 'screen'; gr = ctx.createRadialGradient(sx, sy, 0, sx, sy, sr); gr.addColorStop(0, `rgba(${hv.renk},${hv.isi})`); gr.addColorStop(1, `rgba(${hv.renk},0)`); ctx.fillStyle = gr; ctx.fillRect(0, 0, DW, DH);
        const W2S = (x, y) => [(W / 2 + (x - cam.x) * zk) * RS, (H / 2 + (y - cam.y) * zk) * RS];
        // v6 (Tur 12): hüzme: ışık kaynağından süzülen hacimli ışık (ekran kipinde, uca doğru söner) + içinde ağır süzülen toz zerreleri (tohumlu)
        if (hv.huzme) { const [a, b, c, d] = hv.huzme.map(p => W2S(p[0], p[1])); ctx.save(); ctx.beginPath(); ctx.moveTo(...a); ctx.lineTo(...b); ctx.lineTo(...c); ctx.lineTo(...d); ctx.closePath(); ctx.clip();
          const g2 = ctx.createLinearGradient((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (c[0] + d[0]) / 2, (c[1] + d[1]) / 2); g2.addColorStop(0, `rgba(${hv.renk},.26)`); g2.addColorStop(1, `rgba(${hv.renk},0)`); ctx.fillStyle = g2; ctx.fillRect(0, 0, DW, DH);
          const r = rng(91); ctx.fillStyle = `rgba(${hv.renk},.75)`; for (let i = 0; i < 70; i++) { const u = r(), v = r(), sp = .02 + r() * .03, ph = r() * 6.28, uu = (u + hv.t * sp) % 1, vv = v + .03 * Math.sin(hv.t * .7 + ph);
            const x = a[0] + (d[0] - a[0]) * uu + (b[0] - a[0]) * vv, y = a[1] + (d[1] - a[1]) * uu + (b[1] - a[1]) * vv; ctx.beginPath(); ctx.arc(x, y, (1 + r() * 1.6) * RS, 0, 6.283); ctx.fill(); }
          ctx.restore(); }
        // v6: parıltı: kaynağın kendisi parlar (kandil alevi, pencere): küçük, yoğun, ekran kipinde
        if (hv.parla) { const [px, py] = W2S(hv.parla.x, hv.parla.y), pr = hv.parla.r * zk * RS; const g3 = ctx.createRadialGradient(px, py, 0, px, py, pr); g3.addColorStop(0, `rgba(${hv.renk},${hv.parla.a ?? .55})`); g3.addColorStop(.4, `rgba(${hv.renk},${(hv.parla.a ?? .55) * .35})`); g3.addColorStop(1, `rgba(${hv.renk},0)`); ctx.fillStyle = g3; ctx.fillRect(0, 0, DW, DH); }
        ctx.globalCompositeOperation = 'source-over'; }
      };
      for (const [li, l] of L.entries()) { if (!l.kullan) { if (R._havuz && R._havuz.kat === li) havuzUygula(); continue; } const kir = l.kirli;
        const parca = [kir.ton && l.ton.c, kir.kenar && l.kenar.c, kir.siyah && l.siyah.c].filter(Boolean);
        if (l.sis > 0) for (const q of [l.ton, l.kenar, l.siyah, l.ust]) { const g = q.g; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'source-atop'; g.fillStyle = `rgba(${l.sisRenk},${l.sis})`; g.fillRect(0, 0, DW, DH); g.restore(); }   // atmosferik açılma
        // gölge: katmanın küçük kopyası → koyu renk → bulanık → büyütülüp kaydırılarak altına (tam boy gölge bulanıklığı çok pahalıydı)
        if (l.golge > 0 && parca.length) { kx.setTransform(1, 0, 0, 1, 0, 0); kx.globalCompositeOperation = 'source-over'; kx.clearRect(0, 0, 270, 480); for (const c of parca) kx.drawImage(c, 0, 0, 270, 480);
          kx.globalCompositeOperation = 'source-in'; kx.fillStyle = 'rgb(20,12,6)'; kx.fillRect(0, 0, 270, 480); kx.globalCompositeOperation = 'source-over';
          kx2.clearRect(0, 0, 270, 480); kx2.filter = 'blur(3px)'; kx2.drawImage(KUC, 0, 0); kx2.filter = 'none';
          ctx.globalAlpha = Math.min(1, .55 * l.golge); ctx.drawImage(KUC2, 5 * RS, 7 * RS, DW, DH); ctx.globalAlpha = 1; }
        for (const c of parca) ctx.drawImage(c, 0, 0);
        const ki = R._kenarIsik; if (ki && kir.siyah && ki.katlar.includes(li)) {   // ışık kenarı: maske − (ışığa doğru kaydırılmış maske); ışık noktasına göre ölçekleme ile her piksel ışığa doğru kayar
          const wx = ki.x ?? (R._havuz && R._havuz.x), wy = ki.y ?? (R._havuz && R._havuz.y);
          if (wx != null) { if (!KI) KI = makeCanvas(DW, DH); const g = KI.getContext('2d'), zk = cam.z * (1 + (l.p - 1) * 0), Lx = (W / 2 + (wx - cam.x) * zk) * RS, Ly = (H / 2 + (wy - cam.y) * zk) * RS;
            g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'source-over'; g.globalAlpha = 1; g.clearRect(0, 0, DW, DH); g.drawImage(l.siyah.c, 0, 0);
            g.globalCompositeOperation = 'destination-out';   // sabit kalınlık: tuval 6 dikey şeride bölünür, her şeritte kayma yönü şeridin ortasından ışığa (uzaklıkla kalınlaşmaz)
            for (let s = 0; s < 6; s++) { const x0 = DW * s / 6, bx = x0 + DW / 12, by = DH * .7, dx = Lx - bx, dy = Ly - by, n = Math.hypot(dx, dy) || 1, ux = dx / n * ki.d * RS, uy = dy / n * ki.d * RS;
              g.save(); g.beginPath(); g.rect(x0, 0, DW / 6 + 1, DH); g.clip(); g.drawImage(l.siyah.c, -ux, -uy); g.restore(); }
            g.globalCompositeOperation = 'source-in'; g.fillStyle = `rgb(${ki.renk})`; g.fillRect(0, 0, DW, DH);
            g.globalCompositeOperation = 'destination-in'; const gr = g.createRadialGradient(Lx, Ly, 0, Lx, Ly, ki.r * zk * RS); gr.addColorStop(0, 'rgba(0,0,0,1)'); gr.addColorStop(.5, 'rgba(0,0,0,.6)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(0, 0, DW, DH);
            g.globalCompositeOperation = 'source-over'; ctx.globalAlpha = ki.a; ctx.drawImage(KI, 0, 0); ctx.globalAlpha = 1; } }
        if (kir.ust) ctx.drawImage(l.ust.c, 0, 0);
        if (R._havuz && R._havuz.kat === li) havuzUygula();
      }
      if (!R._havuz || R._havuz.kat == null) havuzUygula();
      // kâğıt dokusu bir kez, bütün kareye (çarpma)
      ctx.globalCompositeOperation = 'multiply'; ctx.globalAlpha = .9; ctx.drawImage(doku(), 0, 0, DW, DH); ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 1;
      ctx.restore();
      if (R._cerceve) { ctx.save(); ctx.setTransform(RS, 0, 0, RS, 0, 0); ctx.translate(W / 2, H / 2); ctx.scale(1 + (cam.z - 1) * 1.4, 1 + (cam.z - 1) * 1.4); ctx.translate(-W / 2 - (cam.x - W / 2) * 1.4, -H / 2 - (cam.y - H / 2) * 1.4);
        R._cerceve(ctx); ctx.restore(); }
    },
    // son işlem: hafif vinyet + kâğıt lekesi (ekrana sabit), sıcak ton
    son(ctx) { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); const g = ctx.createRadialGradient(DW / 2, DH * .47, DW * .62, DW / 2, DH * .47, DH * .62); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(30,18,8,.38)'); ctx.fillStyle = g; ctx.fillRect(0, 0, DW, DH); ctx.restore(); },
    gecis: {
      // zaman sıçraması: yeni kâğıt sayfası alttan değil SAĞDAN kayar ve eskiyi örter (dosyada sayfa çevirmek); kenarda gölge
      zaman(ctx, eski, p) { const e = E.io3(p), x0 = DW * (1 - e); const yeni = makeCanvas.cache || (makeCanvas.cache = makeCanvas(DW, DH)); const yx = yeni.getContext('2d');
        yx.setTransform(1, 0, 0, 1, 0, 0); yx.clearRect(0, 0, DW, DH); yx.drawImage(ctx.canvas, 0, 0);
        ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(eski, 0, 0);
        ctx.shadowColor = 'rgba(15,9,4,.6)'; ctx.shadowBlur = 30 * RS; ctx.shadowOffsetX = -12 * RS; ctx.drawImage(yeni, x0, (1 - e) * 40 * RS, DW, DH); ctx.restore(); },
      cozul(ctx, eski, p) { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1 - E.io2(p); ctx.drawImage(eski, 0, 0); ctx.restore(); },
    },
    // figürler 15 poz/sn (kesik kâğıt hissi): sahne bu zamanı kullanır
    pozT: t => Math.floor(t * 15 + 1e-6) / 15,
  };
  R.gorselYukle = gorselYukle; R.GOR = GOR;
  return R;
})();
