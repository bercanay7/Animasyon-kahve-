// Marcus Shorts: dikey için yazılmış planlar (dünya 1080×1920; filmin fresk motoru, MAR ve s1ortak yardımcıları).
// Her plan bir cümleyle (KS(i)) ya da cümledeki bir kelimeyle başlar; içteki olaylar kelimelere bağlı (W('S02','söylemedi')): ses değişirse görüntü kayar.
// Duvar yazıları Roma duvarına kazınmış yazı üslubunda (sıvaya çizik: koyu oyuk + alt kenarda ışık), Türkçe, Cinzel harfleri daraltılarak (rustik büyük harf).
// Düzeltmeler (çizgi, kaynak) taze kırmızı boyayla: tek vurgu rengi (kapak ve altyazı vurgusu aynı aile).
// Ölçek sırası: orta (duvar 1) → yakın (imza) → orta → orta (duvar 2) → yakın (imza) → geniş (Tuna) → orta (çadır) → yakın (defter) → orta (iki pano) → geniş (ordugâh) → ayrıntı (defter kapanır) → orta (duvar 1, döngü).
// Hassasiyet (kanal/HASSASIYET.md): hale yok (kandil, güneş, ay başın arkasına gelmez), kalkık kol + ince koyu nesne yok, sıra hâlinde asker yok, diz çöküş yok.
'use strict';
(() => {
  const O = window.s1ortak, FR = MAR.FR, STY = MAR.STY_FR;
  const W = (id, w, n, e) => Wd(id, w, n, e);
  const KS = i => SZ.KESIT[i].t0;
  const KAYIT = (t0, id, olcek, ne, draw, o = {}) => { PLAN[id] = { at: 'S01', set: o.set || 'SHORTS', olcek, ne }; shot(t0, draw, { id, tr: o.tr || { type: 'cut' }, mb: o.mb || 4, post: o.post }); };
  // Türkçe büyük harf, yabancı adlarda noktasız I (Theodora kitaplığının trBuyuk'u, biyografi/gorsel/lib/core.js, ca96a725; liste yalnız bu Shorts'un Latin yazımlı adları).
  // Ortak sart.js altyazıyı toLocaleUpperCase('tr') ile büyütüyor (AURELİUS, TYWİN): ortak dosyaya dokunmadan, yabancı ad geçen sözcüklerin görünen biçimi (d) burada önceden büyütülür;
  // büyük I, 'tr' büyütmesinde I kalır. Sahneler zamanları w ile bulur (d değil), sart.js bu dosyadan sonra yüklenir.
  const YABANCI_AD = new Set(['marcus', 'aurelius', 'tywin', 'lannister', 'game', 'of', 'thrones']);
  const trBuyuk = s => String(s).replace(/[A-Za-zÇĞİIÖŞÜçğıiöşüâîû]+/g, w => YABANCI_AD.has(w.toLocaleLowerCase('tr').replace(/i̇/g, 'i')) ? w.replace(/İ/g, 'I').replace(/ı/g, 'i').toUpperCase() : w.toLocaleUpperCase('tr'));
  SZ.WORDS.forEach(w => { const b = trBuyuk(w.d); if (b !== w.d.toLocaleUpperCase('tr')) w.d = b; });
  // Kelime zamanı düzeltmesi (tur 4): zaman.py'nin kestirimi 'Tywin'i 7,25'e koyuyordu; seste 'Thrones'ta'dan sonra 7,30–7,48 kapanma (sessizlik), 'Ty' patlaması 7,49.
  // Neon'un 4 kat yavaş ölçümü de (7,43 / 7,88 / 8,45) ve hece payı (Ty-win 2, Lan-nis-ter-ın 4, rep-li-ği 3; 7,49–8,91) aynı yeri veriyor. Yalnız bu üç sözcük; ötekilerde enerji kanıtı belirsiz.
  { const D = { thronesta: [null, 7.30], tywin: [7.49, 7.81], lannisterın: [7.81, 8.44], repliği: [8.44, null] };
    SZ.WORDS.forEach(w => { const d = w.id === 'S03' && D[w.w]; if (d) { if (d[0] != null) w.s = d[0]; if (d[1] != null) w.e = d[1]; } }); }
  const TR = trBuyuk;

  // ───────────────────────────── duvar yazısı (kazıma) ─────────────────────────────
  // satır: harf harf; her harf küçük dönme, kayma ve ölçek oynaması (elle kazınmış). p: görünen harf oranı (0..1; yarım harf soldan kırpılır).
  // Işık sol üstten: oyuğun alt-sağ kenarı açık (hl), oyuk koyu (col). Bitince 'kazi' katmanında aşınma beneği (destination-out).
  const KZ = { col: 'rgba(58,36,26,.9)', hl: 'rgba(255,248,232,.75)', font: px => `400 ${px}px Cinzel`, sx: .8 };
  function kaziSatir(c, s, x, y, px, p = 1, seed = 1, o = {}) {
    const ch = [...s], sx = o.sx ?? KZ.sx;
    c.font = KZ.font(px);
    let ws = ch.map(k => c.measureText(k).width * sx), ls = px * .05, tot = ws.reduce((a, b) => a + b, 0) + ls * (ch.length - 1);
    const mw = o.maxW ?? 790; if (tot > mw) { const f = mw / tot; px *= f; c.font = KZ.font(px); ws = ws.map(w => w * f); ls *= f; tot = mw; }
    let cx = x - (o.align === 'left' ? 0 : tot / 2);
    const n = ch.length, q = clamp(p) * n;
    for (let i = 0; i < n; i++) {
      if (q <= i) break;
      const r = rng(seed * 97 + i * 13), rotA = (r() - .5) * .07, dy = (r() - .5) * px * .06, sc = 1 + (r() - .5) * .07, fr = Math.min(1, q - i);
      if (ch[i] !== ' ') {
        c.save(); c.translate(cx + ws[i] / 2, y + dy); c.rotate(rotA); c.scale(sx * sc, sc);
        if (fr < 1) { c.beginPath(); c.rect(-ws[i] / sx, -px * 1.4, ws[i] / sx * 2 * fr, px * 2); c.clip(); }
        c.textAlign = 'center'; c.textBaseline = 'alphabetic';
        c.fillStyle = o.hl || KZ.hl; c.fillText(ch[i], px * .03, px * .035);
        c.fillStyle = o.col || KZ.col; c.fillText(ch[i], 0, 0);
        c.restore();
      }
      cx += ws[i] + ls;
    }
    return tot;
  }
  // bütün bir yazıt: satırlar [{s, x, y, px, p}] ayrı katmanda çizilir, aşınma beneği delinir, sahneye basılır
  function kazi(ctx, lines, seed = 1, o = {}) {
    const lx = layer('kazi'); lx.setTransform(ctx.getTransform());
    let bb = [1e9, 1e9, -1e9, -1e9];
    lines.forEach((L, i) => { const w = kaziSatir(lx, L.s, L.x, L.y, L.px, L.p ?? 1, seed + i * 7, { ...o, ...L }); bb = [Math.min(bb[0], L.x - w / 2), Math.min(bb[1], L.y - L.px), Math.max(bb[2], L.x + w / 2), Math.max(bb[3], L.y + L.px * .2)]; });
    // aşınma: küçük benekler ve kısa sıyrıklar harfleri yer yer yer siler (sıva dökülmüş gibi)
    lx.globalCompositeOperation = 'destination-out'; const r = rng(seed * 7 + 3), A = (bb[2] - bb[0]) * (bb[3] - bb[1]), n = Math.round(A / 900);
    for (let i = 0; i < n; i++) { const x = lerp(bb[0], bb[2], r()), y = lerp(bb[1], bb[3], r()), rr = 1 + r() * 3.2; lx.fillStyle = `rgba(0,0,0,${(.35 + r() * .5).toFixed(2)})`; lx.beginPath(); lx.ellipse(x, y, rr * (1 + r()), rr, r() * 3, 0, TAU); lx.fill(); }
    lx.globalCompositeOperation = 'source-over';
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha *= o.a ?? 1; ctx.drawImage(LY.kazi, 0, 0); ctx.restore();
  }
  // kazınmış çizgi (çizim): titrek çoklu çizgi; önce ışık kenarı sonra oyuk. p: çizilen oran
  function cizik(ctx, pts, lw = 5, seed = 1, p = 1) {
    const r = rng(seed), P = pts.map(q => [q[0] + (r() - .5) * 3, q[1] + (r() - .5) * 3]);
    const n = Math.max(2, Math.ceil(P.length * clamp(p)));
    const yol = (dx, dy) => { ctx.beginPath(); for (let i = 0; i < n; i++) { const q = P[i]; i ? ctx.lineTo(q[0] + dx, q[1] + dy) : ctx.moveTo(q[0] + dx, q[1] + dy); } ctx.stroke(); };
    ctx.save(); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    ctx.strokeStyle = KZ.hl; ctx.lineWidth = lw; yol(lw * .35, lw * .4);
    ctx.strokeStyle = KZ.col; ctx.lineWidth = lw; yol(0, 0);
    ctx.restore();
  }
  const daire = (cx, cy, rx, ry, a0 = 0, a1 = TAU, n = 28, j = 0, seed = 1) => { const r = rng(seed); return Array.from({ length: n + 1 }, (_, i) => { const a = lerp(a0, a1, i / n), k = 1 + (r() - .5) * j; return [cx + Math.cos(a) * rx * k, cy + Math.sin(a) * ry * k]; }); };

  // çocukça aslan (duvar yazısı üslubu): yandan, sağa bakar; uzun gövde, dört çubuk bacak, karalama yele (ışın değil: güneş okunmasın),
  // burunlu baş, iki kulak, kıvrık kuyruk ucunda püskül; dört ayağı yerde (şahlanmış değil: arma okunmasın)
  function aslan(ctx, x, y, k, p, t) {
    const L = pts => pts.map(q => [x + q[0] * k, y + q[1] * k]);
    const hx = 150, hy = -60;
    // yele: başın çevresinde üç tur düzensiz karalama (yarıçap 46–78 arası dalgalanır, alt kısmı omza sarkar)
    const yele = []; { const r = rng(17); for (let i = 0; i <= 96; i++) { const a = -2.2 + i / 96 * TAU * 2.6, rr = 58 + 16 * Math.sin(i * 1.7) + (r() - .5) * 14 + (Math.sin(a) > .3 ? 14 : 0); yele.push([hx - 8 + Math.cos(a) * rr, hy + 6 + Math.sin(a) * rr * 1.05]); } }
    const parts = [
      [[-120, -14], [-60, -40], [40, -44], [100, -36], [112, 0], [100, 36], [20, 44], [-80, 40], [-126, 20], [-120, -14]], // gövde
      [[-90, 38], [-96, 124]], [[-56, 42], [-50, 126]], [[52, 42], [46, 126]], [[92, 30], [100, 122]],              // bacaklar
      [[-124, -4], [-168, -20], [-190, -66], [-170, -98]],                                                      // kuyruk
      yele,
      [[hx - 30, hy - 30], [hx + 10, hy - 40], [hx + 40, hy - 24], [hx + 66, hy - 8], [hx + 70, hy + 14], [hx + 46, hy + 26], [hx + 10, hy + 34], [hx - 24, hy + 22], [hx - 36, hy - 4], [hx - 30, hy - 30]], // baş (burunlu)
    ];
    const n = parts.length, q = clamp(p) * n;
    parts.forEach((pts, i) => { if (q > i) cizik(ctx, L(pts), i === 3 ? 4.2 : 5.5, 30 + i, Math.min(1, q - i)); });
    if (q >= n) {
      cizik(ctx, L(daire(hx - 6, hy - 40, 12, 10, PI, TAU, 8, 0, 3)), 4.2, 53); cizik(ctx, L(daire(hx + 26, hy - 42, 12, 10, PI, TAU, 8, 0, 4)), 4.2, 54); // kulaklar
      ctx.fillStyle = KZ.col; ctx.beginPath(); ctx.arc(x + (hx + 22) * k, y + (hy - 10) * k, 4.2, 0, TAU); ctx.fill(); // göz
      ctx.beginPath(); ctx.ellipse(x + (hx + 66) * k, y + (hy + 4) * k, 7, 5, 0, 0, TAU); ctx.fill(); // burun
      cizik(ctx, L([[hx + 64, hy + 16], [hx + 44, hy + 20]]), 4, 51); // ağız (düz)
      cizik(ctx, L([[-170, -98], [-186, -116], [-160, -118], [-148, -104], [-170, -98]]), 4.5, 52); // püskül
    }
  }
  // kazınmış güneş (ikinci duvar): daire + kısa ışınlar (başsız duvar; hale okunmaz)
  function gunes(ctx, x, y, R, p) {
    cizik(ctx, daire(x, y, R, R, 0, TAU, 26, .05, 9), 5, 61, clamp(p * 2));
    for (let i = 0; i < 11; i++) { if (p * 2 - 1 < i / 11) break; const a = i / 11 * TAU + .2, r0 = R * 1.25, r1 = R * (1.62 + (i % 2) * .18);
      cizik(ctx, [[x + Math.cos(a) * r0, y + Math.sin(a) * r0], [x + Math.cos(a) * r1, y + Math.sin(a) * r1]], 4.5, 70 + i); }
  }
  // taze kırmızı boya çizgisi (imzanın üstünden): fırça, iki geçiş, uçları yuvarlak; p ilerleme
  const KIRMIZI = '#C2412A';
  function kirmiziCizgi(ctx, x0, x1, y, p, seed = 1) {
    if (p <= 0) return;
    const r = rng(seed), n = 24, xe = lerp(x0, x1, clamp(p)), pts = [];
    for (let i = 0; i <= n; i++) { const u = i / n, xx = lerp(x0, xe, u); pts.push([xx, y - (xx - x0) * .035 + Math.sin(u * 5 + seed) * 3]); }
    ctx.save(); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    ctx.strokeStyle = KIRMIZI; ctx.lineWidth = 17; ctx.beginPath(); pts.forEach((q, i) => i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1])); ctx.stroke();
    ctx.strokeStyle = 'rgba(150,40,26,.55)'; ctx.lineWidth = 5; ctx.beginPath(); pts.forEach((q, i) => i ? ctx.lineTo(q[0], q[1] + 4) : ctx.moveTo(q[0], q[1] + 4)); ctx.stroke();
    ctx.strokeStyle = 'rgba(236,120,96,.35)'; ctx.lineWidth = 3; ctx.beginPath(); pts.forEach((q, i) => i ? ctx.lineTo(q[0], q[1] - 5) : ctx.moveTo(q[0], q[1] - 5)); ctx.stroke();
    ctx.restore();
  }
  // taze kırmızı boyayla yazı (düzeltme): Bebas, harf harf; fırça kenarı için hafif benek
  function kirmiziYazi(ctx, s, x, y, px, p, seed = 1) {
    const ch = [...s]; if (p <= 0) return;
    ctx.save(); ctx.font = `400 ${px}px "Bebas Neue"`; ctx.textBaseline = 'alphabetic'; ctx.textAlign = 'left';
    const ws = ch.map(k => ctx.measureText(k).width), ls = px * .04, tot = ws.reduce((a, b) => a + b, 0) + ls * (ch.length - 1);
    let cx = x - tot / 2; const q = clamp(p) * ch.length;
    for (let i = 0; i < ch.length; i++) { if (q <= i) break; const r = rng(seed * 31 + i), a = Math.min(1, (q - i) * 2);
      ctx.save(); ctx.translate(cx, y + (r() - .5) * px * .04); ctx.rotate((r() - .5) * .04); ctx.globalAlpha *= a;
      ctx.fillStyle = KIRMIZI; ctx.fillText(ch[i], 0, 0); ctx.fillStyle = 'rgba(150,40,26,.5)'; ctx.fillText(ch[i], 1.5, 2.5); ctx.fillStyle = KIRMIZI; ctx.fillText(ch[i], 0, 0);
      ctx.restore(); cx += ws[i] + ls; }
    ctx.restore();
  }

  // ───────────────────────────── Roma duvarı ─────────────────────────────
  // dikey duvar: üst friz (okra asma), ana pano (krem ya da okra sıva) kırmızı zeminde üç çerçeve çizgisiyle, siyah alt bant (dado) üstünde boyalı ot.
  const PANO = { x0: 70, x1: 1010, y0: 330, y1: 1500 };
  function duvar(ctx, t, o = {}) {
    ctx.fillStyle = FR.red; ctx.fillRect(-600, -600, 2300, 3200);
    MAR.brushRect(ctx, -200, -400, 1480, 2600, FR.red, o.seed || 11, { dens: .35 });
    MAR.vineFrieze(ctx, -100, 1180, 170, 84, (o.seed || 11) + 2);
    const { x0, x1, y0, y1 } = PANO;
    MAR.brushRect(ctx, x0, y0, x1 - x0, y1 - y0, o.zemin || FR.cream, (o.seed || 11) + 4, { dens: .7 });
    // sıvanın ince lekeleri ve yaşlanma: sıcak, düzensiz, yarı saydam
    { const r = rng((o.seed || 11) + 9); for (let i = 0; i < 14; i++) { const x = lerp(x0 + 40, x1 - 40, r()), y = lerp(y0 + 40, y1 - 40, r()); ctx.fillStyle = `rgba(150,110,70,${(.03 + r() * .04).toFixed(3)})`; ctx.beginPath(); ctx.ellipse(x, y, 60 + r() * 140, 30 + r() * 80, r() * 3, 0, TAU); ctx.fill(); } }
    MAR.frameLines(ctx, x0 - 30, y0 - 30, x1 - x0 + 60, y1 - y0 + 60, 10, FR.cream, 3, 301);
    MAR.frameLines(ctx, x0, y0, x1 - x0, y1 - y0, 0, FR.blackL, 5, 305);
    MAR.frameLines(ctx, x0, y0, x1 - x0, y1 - y0, 12, FR.redD, 3, 309);
    MAR.brushRect(ctx, -200, 1580, 1480, 900, FR.blackL, (o.seed || 11) + 6, { dens: .5 });
    MAR.brushLine(ctx, [-200, 1584], [1280, 1580], FR.ochre, 5, 77);
    for (const px of [180, 540, 900]) { ctx.strokeStyle = FR.greenD; ctx.lineWidth = 4; ctx.lineCap = 'round';
      for (let k = -2; k <= 2; k++) { ctx.beginPath(); ctx.moveTo(px, 1880); ctx.quadraticCurveTo(px + k * 14, 1780, px + k * 40, 1700 + Math.abs(k) * 30); ctx.stroke(); } }
    // eski küçük çizikler (yazıtın çevresinde başka ellerin izleri: kısa kıvrımlar, harf değil)
    const r = rng((o.seed || 11) + 21);
    for (let i = 0; i < 9; i++) { const x = lerp(x0 + 60, x1 - 60, r()), y = lerp(y0 + 60, y1 - 80, r()); if (o.bos && o.bos(x, y)) continue;
      ctx.save(); ctx.globalAlpha = .45; cizik(ctx, [[x, y], [x + 16 + r() * 20, y - 6 + r() * 12], [x + 30 + r() * 30, y + 4 - r() * 10]], 2.6, 200 + i); ctx.restore(); }
  }

  // ── duvar 1 düzeni (ilk kare = son kare) ──
  // Neon turu 1 (12 Aralık): aslan altta altyazının altında kalıyordu (0–6 sn ve 42 sn). Aslan küçülüp yazının üstüne çıktı; söz ve imza aşağı kaydı:
  // CAM_A'da aslan ekranda y ≈ 457–594, imza ≈ 1239; altyazı bandı (≈ 1300–1390) boş duvara düşer.
  const D1 = { satir: ['ASLAN,', 'KOYUNLARIN', 'FİKRİNİ', 'UMURSAMAZ'], px: 112, y0: 610, lh: 122, imzaY: 1080, imzaPx: 62, aslan: [531, 438, .58] };
  const D1_IMZA = '— MARCUS AURELIUS';
  function duvar1(ctx, t, o = {}) {
    duvar(ctx, t, { seed: 11, zemin: FR.cream, bos: (x, y) => y > 360 && y < 1200 });
    kazi(ctx, D1.satir.map((s, i) => ({ s, x: 540, y: D1.y0 + i * D1.lh, px: D1.px })), 3);
    kazi(ctx, [{ s: D1_IMZA, x: 540, y: D1.imzaY, px: D1.imzaPx }], 41);
    aslan(ctx, ...D1.aslan, 1, t);
    // imzanın sağında taze kırmızı boyayla soru işareti: ilk karede tam (giriş yok); duvara biri itiraz yazmış. Merak sorusu görüntüde ilk saniyede.
    ctx.font = KZ.font(D1.imzaPx); const w = ctx.measureText(D1_IMZA).width * KZ.sx * 1.06;
    kirmiziYazi(ctx, '?', 540 + w / 2 + 44, D1.imzaY + 8, 92, 1, 19);
    if (o.cizgi > 0) kirmiziCizgi(ctx, 540 - w / 2 - 20, 540 + w / 2 + 72, D1.imzaY - D1.imzaPx * .32, o.cizgi, 5);
    if (o.got > 0) kirmiziYazi(ctx, 'GAME OF THRONES, 2011', 540, D1.imzaY + 96, 84, o.got, 7);
  }
  // kamera A: ilk karenin kadrajı (son plan buraya döner)
  const CAM_A = [540, 830, 1.12];

  // ── P01 · orta · S01 · ilk kare: duvarda kazınmış yazı + imza + çocukça aslan; kamera yavaşça iner ──
  KAYIT(0, 'P01', 'orta', 'Roma duvarı: ASLAN, KOYUNLARIN FİKRİNİ UMURSAMAZ — MARCUS AURELIUS', (ctx, st) => {
    const t = st.t, u = ramp(t, 0, KS(1), E.lin);
    // Neon turu 2: ilk 2 sn durağan → kamera imzaya doğru belirgin iner (830→900, 1,12→1,2); ilk kare aynı kalır
    baseT(ctx); camAt(ctx, CAM_A[0], lerp(CAM_A[1], 900, E.sine(u)), lerp(CAM_A[2], 1.2, E.sine(u)));
    duvar1(ctx, t);
  });
  // ── P02 · yakın · S02 → S03 · kamera imzaya iter; 'söylemedi'de kırmızı çizgi imzanın üstünden çekilir; 'Game'de altına kırmızı boyayla GAME OF THRONES, 2011 ──
  KAYIT(KS(1), 'P02', 'yakın', 'İmza kırmızı çizgiyle çizilir; altına GAME OF THRONES, 2011', (ctx, st) => {
    const t = st.t, tS = W('S02', 'söylemedi'), tG = W('S03', 'game'), tR = W('S03', 'repliği');
    const push = ramp(t, st.at - .1, tS + .2, E.io2), back = ramp(t, tG - .4, tR + .6, E.io2);
    // Neon turu 2: 1,34'e itişte aslan ekranın üstünden kesiliyordu → aslan tepesi ekranda ≥ 200 kalacak kadar (1,2 / 1,17)
    baseT(ctx); camAt(ctx, 540, lerp(lerp(900, 1000, push), 1010, back), lerp(lerp(1.2, 1.22, push), 1.17, back));
    duvar1(ctx, t, { cizgi: ramp(t, tS, tS + .42, E.out2), got: ramp(t, tG - .05, tG + 1.15, E.lin) });
  });

  // ── duvar 2 düzeni: okra pano, kazınmış güneş, beş satır (kelime kelime kazınır), imza ──
  const D2 = { satir: [['SABAH', 'KALKINCA,'], ['YAŞAMANIN', 'NE'], ['BÜYÜK', 'BİR'], ['AYRICALIK'], ['OLDUĞUNU', 'DÜŞÜN']], px: 92, y0: 606, lh: 106, imzaY: 1166, imzaPx: 60, gunes: [540, 452, 48] };
  // S04'ün sözcükleri (zaman.js) 'Sabah'tan itibaren sırayla satırlara dağılır: her sözcük kendi süresinde soldan sağa kazınır
  const S04W = (() => { const ws = SZ.WORDS.filter(w => w.id === 'S04'), i0 = ws.findIndex(w => w.w.startsWith('sabah')); return ws.slice(i0); })();
  function duvar2(ctx, t, o = {}) {
    duvar(ctx, t, { seed: 23, zemin: FR.ochreL, bos: (x, y) => y > 380 && y < 1450 });
    gunes(ctx, ...D2.gunes, o.gunes ?? 1);
    let k = 0;
    const lines = D2.satir.map((sozler, i) => {
      // satırın görünen kısmı: tamamlanan sözcükler + şimdiki sözcüğün harf oranı (satır metni tek parça kazınır: p = görünen harf / toplam harf)
      const metin = sozler.join(' '), n = [...metin].length; let gor = 0;
      sozler.forEach((sz, j) => { const w = S04W[k++]; const pr = w ? ramp(t, w.s - .05, w.s + Math.min(.55, (w.e - w.s) * .85), E.lin) : 1; if (pr > 0) gor = (sozler.slice(0, j).join(' ').length + (j ? 1 : 0)) + [...sz].length * pr; });
      return { s: metin, x: 540, y: D2.y0 + i * D2.lh, px: D2.px, p: o.tam ? 1 : gor / n };
    });
    kazi(ctx, lines, 13);
    kazi(ctx, [{ s: D1_IMZA, x: 540, y: D2.imzaY, px: D2.imzaPx }], 43);
    ctx.font = KZ.font(D2.imzaPx); const w = ctx.measureText(D1_IMZA).width * KZ.sx * 1.06;
    if (o.soru > 0) kirmiziYazi(ctx, '?', 540 + w / 2 + 44, D2.imzaY + 8, 90, o.soru, 23); // kendi taramam (tur 2): 'Şu da onun değil'de duvar boştu → ilk duvardaki soru işareti burada boyanır
    if (o.cizgi > 0) kirmiziCizgi(ctx, 540 - w / 2 - 20, 540 + w / 2 + (o.soru > 0 ? 72 : 24), D2.imzaY - D2.imzaPx * .32, o.cizgi, 9);
    if (o.yil > 0) kirmiziYazi(ctx, '1914,', 540, D2.imzaY + 104, 96, o.yil, 11);
    if (o.dergi > 0) kirmiziYazi(ctx, "ABD'DE BİR DERGİ", 540, D2.imzaY + 200, 96, o.dergi, 12);
  }
  // ── P03 · orta · S04 · ikinci duvar: güneş kazınır ('Şu da'), 'Sabah'tan sonra söz kelime kelime kazınır; imza baştan yerinde ──
  KAYIT(KS(3), 'P03', 'orta', 'İkinci duvar: SABAH KALKINCA... — MARCUS AURELIUS, güneş çizimi', (ctx, st) => {
    const t = st.t, u = st.p;
    // kamera duvarın alt yarısına yakın (900→940): imza ekranda y ≈ 1220–1253'te, altyazı bandının (1300–1390) üstünde kalır (Neon, 12 Aralık: imza ile 'ŞU DA ONUN DEĞİL.' üst üsteydi)
    baseT(ctx); camAt(ctx, 540, lerp(900, 940, E.sine(u)), lerp(1.1, 1.15, E.sine(u)));
    duvar2(ctx, t, { gunes: ramp(t, st.at + .05, W('S04', 'sabah') - .1, E.io2), soru: ramp(t, W('S04', 'değil') - .05, W('S04', 'değil') + .3, E.lin) });
  });
  // ── P04 · yakın · S05 · imzaya kesme: 'Bu da'da kırmızı çizgi; '1914'te' kırmızı boyayla 1914, 'Amerikan'da ABD'DE BİR DERGİ ──
  KAYIT(KS(4), 'P04', 'yakın', "İkinci imza çizilir; 1914, ABD'DE BİR DERGİ", (ctx, st) => {
    const t = st.t, u = st.p, t19 = W('S05', '1914'), tA = W('S05', 'amerikan');
    // Neon turu 2: güneş ekranın üstünden yarım kesiliyordu → kamera aşağı (güneş üst kenarın dışında kalır; yazı ve 1914 altyazının üstünde)
    // Neon, tur 5: kamera inerken panonun alt çerçevesi plan sonunda altyazıya (y 1282) yükseliyordu ('ÇIKTI.') → dikeyde sabit, hareket yakınlaşma ve yana kayma
    baseT(ctx); camAt(ctx, lerp(532, 548, E.sine(u)), 1215, lerp(1.32, 1.29, E.sine(u)));
    duvar2(ctx, t, { tam: true, soru: 1, cizgi: ramp(t, st.at + .05, st.at + .47, E.out2), yil: ramp(t, t19 - .05, t19 + .35, E.lin), dergi: ramp(t, tA - .3, tA + .4, E.lin) }); // Neon turu 1: dergi yazısı ~1 sn okunuyordu → 'Amerikan'dan önce başlar, 0,7 sn'de biter
  });

  // ───────────────────────────── Tuna, şafak öncesi (dış) ─────────────────────────────
  function gok(ctx, t, o = {}) { // şafak öncesi: üstte gece laciverti, ufukta soluk sıcak şerit; seyrek küçük yıldızlar (ay yok)
    const g = ctx.createLinearGradient(0, -200, 0, o.ufuk || 1000); g.addColorStop(0, '#171C2C'); g.addColorStop(.55, '#2E3450'); g.addColorStop(.86, '#6C6276'); g.addColorStop(1, o.sicak || '#B88E70');
    ctx.fillStyle = g; ctx.fillRect(-600, -600, 2300, (o.ufuk || 1000) + 600);
    const r = rng(o.seed || 5); ctx.fillStyle = '#F3E6C8';
    for (let i = 0; i < 70; i++) { const x = r() * 1300 - 100, y = r() * (o.ufuk || 1000) * .55 - 150, a = (.25 + .5 * r()) * (.7 + .3 * Math.sin(t * (1 + r() * 2) + i)); ctx.globalAlpha = a * (o.yildiz ?? 1); ctx.beginPath(); ctx.arc(x, y, .8 + r() * 1.6, 0, TAU); ctx.fill(); }
    ctx.globalAlpha = 1;
  }
  function irmak(ctx, t, y0, y1, o = {}) {
    ctx.fillStyle = o.col || '#46505E'; ctx.fillRect(-600, y0, 2300, y1 - y0);
    const r = rng(33); ctx.lineCap = 'round';
    for (let i = 0; i < 40; i++) { const yy = y0 + 8 + r() * (y1 - y0 - 16), L = 30 + r() * 90, xx = ((r() * 1700 + t * (16 + (yy - y0) * .2)) % 1700) - 300;
      ctx.strokeStyle = r() < .6 ? (o.parilti || 'rgba(214,180,150,.5)') : 'rgba(30,36,48,.5)'; ctx.lineWidth = 2 + r() * 3; ctx.beginPath(); ctx.moveTo(xx, yy); ctx.quadraticCurveTo(xx + L / 2, yy - 2, xx + L, yy); ctx.stroke(); }
  }
  function karsiKiyi(ctx, y, col = '#23282A', seed = 5) {
    ctx.fillStyle = col; ctx.beginPath(); ctx.moveTo(-600, y + 30);
    for (let x = -600; x <= 1700; x += 14) ctx.lineTo(x, y - Math.abs(noise1(x * .03, seed)) * 46 - Math.abs(noise1(x * .11, seed + 1)) * 16); ctx.lineTo(1700, y + 30); ctx.closePath(); ctx.fill();
  }
  // Marcus'un çadırı (önden): üçgen alın, yan yüz; kapı aralığından kandil ışığı (sıcak üçgen). Kapı ışığının önünde baş yok.
  function buyukCadir(ctx, t, x, y, w, h, br = 1) {
    ctx.fillStyle = '#5E5448'; ctx.beginPath(); ctx.moveTo(x + w * .5, y - h); ctx.lineTo(x + w * 1.45, y - h * .9); ctx.lineTo(x + w * 1.6, y); ctx.lineTo(x + w, y); ctx.closePath(); ctx.fill();
    ctx.fillStyle = '#7A6E5C'; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + w * .5, y - h); ctx.lineTo(x + w, y); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = 'rgba(40,32,26,.5)'; ctx.lineWidth = 3; for (const k of [.25, .75]) { ctx.beginPath(); ctx.moveTo(x + w * .5, y - h); ctx.lineTo(x + w * k, y); ctx.stroke(); }
    const fl = .9 + .1 * Math.sin(t * 9) * Math.sin(t * 5.3);
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, x + w * .5, y - h * .2, w * .9, `rgba(255,170,90,${(.32 * br * fl).toFixed(3)})`); ctx.restore();
    ctx.fillStyle = mixCol('#7A5030', '#F4BC6A', br * fl); ctx.beginPath(); ctx.moveTo(x + w * .36, y); ctx.lineTo(x + w * .5, y - h * .58); ctx.lineTo(x + w * .64, y); ctx.closePath(); ctx.fill();
    ctx.fillStyle = `rgba(255,230,170,${(.6 * br * fl).toFixed(3)})`; ctx.beginPath(); ctx.moveTo(x + w * .45, y); ctx.lineTo(x + w * .5, y - h * .34); ctx.lineTo(x + w * .55, y); ctx.closePath(); ctx.fill();
    // ışık zemine düşer
    ctx.save(); ctx.translate(x + w * .5, y + 30); ctx.scale(1, .22); glow(ctx, 0, 0, w * .75, `rgba(244,188,106,${(.35 * br).toFixed(3)})`); ctx.restore();
  }
  // ── P05 · geniş · S06 · şafak öncesi Tuna kıyısı: tek ışıklı çadır ekranın ortasında; kamera çadıra yaklaşır ──
  KAYIT(KS(5), 'P05', 'geniş', 'Şafak öncesi Tuna kıyısı: çadırda kandil', (ctx, st) => {
    const t = st.t, u = st.p;
    baseT(ctx); camAt(ctx, lerp(540, 556, E.sine(u)), lerp(940, 990, E.sine(u)), lerp(1.0, 1.1, E.sine(u)));
    gok(ctx, t, { ufuk: 800 });
    karsiKiyi(ctx, 806); irmak(ctx, t, 820, 1040);
    ctx.fillStyle = '#2C241E'; ctx.beginPath(); ctx.moveTo(-600, 1046); ctx.bezierCurveTo(200, 1036, 700, 1056, 1700, 1040); ctx.lineTo(1700, 2600); ctx.lineTo(-600, 2600); ctx.fill();
    // uzak karanlık çadırlar (dağınık, farklı boy)
    [[40, 1086, 86, 62], [810, 1078, 70, 52], [930, 1112, 96, 70], [150, 1150, 76, 56]].forEach(([x, y, w, h]) => MAR.rTent(ctx, x, y, w, h, .75));
    ctx.fillStyle = 'rgba(14,12,16,.38)'; ctx.fillRect(-600, 1040, 2300, 160);
    MAR.pennant(ctx, 800, 1262, 250, t, '#6A2A22');
    buyukCadir(ctx, t, 330, 1270, 330, 390, 1);
    ctx.strokeStyle = '#1E1A14'; ctx.lineWidth = 5; ctx.lineCap = 'round';
    { const r = rng(88); for (let i = 0; i < 26; i++) { const x = r() * 1200 - 60, y = 1640 + r() * 220, h = 26 + r() * 46, sg = r() < .5 ? -1 : 1; // dağınık ot tutamları (dizi değil: çit okunmasın)
      for (let k = -1; k <= 1; k++) { ctx.beginPath(); ctx.moveTo(x + k * 6, y); ctx.quadraticCurveTo(x + k * 10, y - h * .6, x + k * 22 + sg * 8 + Math.sin(t * 1.2 + i) * 3, y - h * (1 - .2 * Math.abs(k))); ctx.stroke(); } } }
  });

  // ───────────────────────────── çadır içi (dikey) ─────────────────────────────
  const C2 = { fl: 1500, x: 260 };
  function cadirIci(ctx, t, o = {}) {
    const fl = C2.fl, door = [760, 1060];
    MAR.tentInterior(ctx, t, { FL: fl, eave: 520, door, mat: [80, 820], gust: o.gust || 0 });
    // kapı aralığı: şafak öncesi (lacivert; ufukta soluk sıcak), çarpma
    ctx.save(); ctx.beginPath(); ctx.moveTo(door[0], fl); ctx.lineTo(door[0] + 40, 510); ctx.lineTo(door[1] - 40, 510); ctx.lineTo(door[1], fl); ctx.closePath(); ctx.clip();
    ctx.globalCompositeOperation = 'multiply'; const g = ctx.createLinearGradient(0, 500, 0, 900); g.addColorStop(0, 'rgba(50,60,110,.9)'); g.addColorStop(1, 'rgba(150,120,130,.6)'); ctx.fillStyle = g; ctx.fillRect(door[0], 500, door[1] - door[0], fl - 500); ctx.restore();
    // oda kandil dışında gölgede (soğuk-sıcak), kandil ışığı bezde
    ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = 'rgba(110,100,130,.55)'; ctx.fillRect(-600, -600, 2300, 3200); ctx.restore();
    const lamp = [700, fl - 236 - 30];
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, lamp[0] + 40, lamp[1] - 20, 800, `rgba(255,214,150,${(.6 * (o.br ?? 1)).toFixed(3)})`); ctx.restore();
    return lamp;
  }
  // ── P06 · orta · S07 · çadırda Marcus taburede öne eğik (kalkmak zor), 'tut'ta eli ruloya gider, 'Bir insanın'da doğrulur, 'kalkıyorum'da başı kalkar; üstte künye ──
  KAYIT(KS(6), 'P06', 'orta', 'Çadır: Marcus doğrulur; KENDİME DÜŞÜNCELER V.1', (ctx, st) => {
    const t = st.t, u = st.p, tT = W('S07', 'tut'), tB = W('S07', 'bir'), tK = W('S07', 'kalkıyorum');
    baseT(ctx); camAt(ctx, lerp(530, 545, E.sine(u)), lerp(1280, 1260, E.sine(u)), lerp(1.3, 1.36, E.sine(u)));
    const lamp = cadirIci(ctx, t);
    const up = ramp(t, tB - .2, tK + .2, E.io2), nod = lerp(.3, 0, ramp(t, tK - .25, tK + .55, E.io2)) + .03 * Math.sin(t * 1.3) * (1 - up);
    const DY = C2.fl - 236, reach = ramp(t, tT - .2, tT + .6, E.io2);
    O.desk(ctx, t, { fl: C2.fl, x: C2.x, write: 0, up, nod, lk: MAR.LK_MAR, pen: false, ink: true, lines: 1,
      hN: lerp2(lerp2([C2.x + 150, DY - 48], [C2.x + 190, DY - 30], reach), [C2.x + 126, DY - 40], up), hF: [C2.x + 130 - 14 * up, DY - 20], handN: 'fist', handF: 'fist' });
    MAR.oilLamp(ctx, lamp[0], lamp[1], 1.3, t, { br: 1, R: 220 });
  });
  // künye (P06 boyunca): Cinzel, krem, yumuşak koyu panel; ekran koordinatında
  // Neon turu 1: Cinzel'in 1 rakamı I gibi (V.1 → 'V.I' okunuyor) → iki satır, rakamsız: KENDİME DÜŞÜNCELER / V. KİTAP, İLK NOT
  function kunyeYaz(ctx, s, s2, y, a) {
    if (a <= 0) return;
    ctx.save(); ctx.setTransform(RS, 0, 0, RS, 0, 0); ctx.globalAlpha = a; ctx.letterSpacing = '5px'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.font = '600 52px Cinzel'; const w = ctx.measureText(s).width; softPanel(ctx, 540, y + 30, w * .5 + 90, 120, .74);
    ctx.fillStyle = '#F2E6CE'; ctx.fillText(s, 540, y); ctx.font = '600 38px Cinzel'; ctx.fillStyle = 'rgba(242,230,206,.85)'; ctx.fillText(s2, 540, y + 62); ctx.restore();
  }
  SHOTS[SHOTS.length - 1].over = (ctx, st) => kunyeYaz(ctx, 'KENDİME DÜŞÜNCELER', 'V. KİTAP, İLK NOT', 310, E.sine(clamp((st.lt - .2) / .5)) * clamp((st.d - st.lt) / .3));

  // ───────────────────────────── defter (papirüs) ─────────────────────────────
  // V.1'in Yunancası (Leopold 1908, kamu malı; filozoflar/marcus/kaynak/metin/kendime_dusunceler_yunanca_leopold.txt 00260 ve 00262), büyük harf, aksansız, ῃ → ΗΙ.
  // 1. sütun: bilinen açılış (sabah, isteksiz kalkarken: bir insanın işine kalkıyorum); 2. sütun: devamı (para düşkünü parayı, şöhret meraklısı şöhreti; ne yemek ne uyku; topluma dönük işler ucuz mu görünüyor)
  const COL1 = ['ΟΡΘΡΟΥ ΟΤΑΝ', 'ΔΥΣΟΚΝΩΣ', 'ΕΞΕΓΕΙΡΗΙ', 'ΠΡΟΧΕΙΡΟΝ ΕΣΤΩ', 'ΟΤΙ ΕΠΙ ΑΝΘΡΩΠΟΥ', 'ΕΡΓΟΝ ΕΓΕΙΡΟΜΑΙ'];
  const COL2 = ['Ο ΦΙΛΑΡΓΥΡΟΣ', 'ΤΟ ΑΡΓΥΡΙΟΝ', 'Η Ο ΚΕΝΟΔΟΞΟΣ', 'ΤΟ ΔΟΞΑΡΙΟΝ', 'ΟΥΤΕ ΦΑΓΕΙΝ', 'ΟΥΤΕ ΚΟΙΜΗΘΗΝΑΙ', 'ΣΟΙ ΔΕ ΑΙ', 'ΚΟΙΝΩΝΙΚΑΙ', 'ΠΡΑΞΕΙΣ', 'ΕΥΤΕΛΕΣΤΕΡΑΙ', 'ΦΑΙΝΟΝΤΑΙ'];
  const PM = new DOMMatrix().translate(70, 620).scale(1, .66).rotate(-3);
  const PW = 1000, PH = 760;
  const LINES = [...COL1.map((s, i) => ({ s, x: 34, y: 40 + i * 70, h: 32 })), ...COL2.map((s, i) => ({ s, x: 540, y: 40 + i * 62, h: 28 }))];
  const toW = q => O.toW(PM, q);
  function defter(ctx, t, rollX, o = {}) {
    ctx.fillStyle = '#9A7650'; ctx.fillRect(-600, -600, 2300, 3200);
    // satırlar rulonun önünde biter: görünen genişlik (rollX - x - 24) kadar harf (dipX ile ikili arama); rulonun ardına taşmaz
    const kes = L => { const room = rollX - L.x - 24; if (room <= 0) return 0; if (MAR.dipX(L.s, L.h, 1, .26) <= room) return 1; let a = 0, b = 1; for (let i = 0; i < 14; i++) { const m = (a + b) / 2; if (MAR.dipX(L.s, L.h, m, .26) <= room) a = m; else b = m; } return a; };
    O.papyrusN(ctx, PM, { w: PW, h: PH, lines: LINES.map(L => ({ ...L, p: kes(L) })).filter(L => L.p > 0), rollX, old: [] });
    const lp = toW([PW - 60, -90]);
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, lp[0] - 80, lp[1] + 160, 900, `rgba(255,214,150,${(.7 * (o.br ?? 1)).toFixed(3)})`); ctx.restore();
    MAR.oilLamp(ctx, lp[0] - 60, lp[1] - 10, 1.5, t, { br: o.br ?? 1, R: 300 });
  }
  // ── P07 · yakın · S08 · defter açılır: 'Devamı'nda rulo sağa açılır, ikinci sütun (devamı) görünür; kamera ilk sütundan ikinciye kayar ──
  KAYIT(KS(7), 'P07', 'yakın', 'Defter açılır: ilk sütun bilinen, ikinci sütun devamı', (ctx, st) => {
    const t = st.t, u = st.p, op = ramp(t, st.at + .1, W('S08', 'bilinir') + .3, E.io2);
    const c = toW([lerp(300, 620, op), 380]);
    baseT(ctx); camAt(ctx, c[0], c[1] + 40, lerp(1.6, 1.32, E.sine(u)));
    defter(ctx, t, lerp(500, PW, op));
  });

  // ───────────────────────────── iki pano (para düşkünü, şöhret meraklısı) ─────────────────────────────
  const PA = [90, 250, 990, 900], PB = [90, 990, 990, 1640];
  // çerçeveli pano: içi clip ile çizilir; üç çerçeve çizgisi (s1ortak.panel'in kırmızı dış dolgusu YOK: iki pano üst üste)
  function pano(ctx, x0, y0, x1, y1, draw, seed) {
    ctx.save(); ctx.beginPath(); ctx.rect(x0, y0, x1 - x0, y1 - y0); ctx.clip(); draw(ctx); ctx.restore();
    MAR.frameLines(ctx, x0 - 34, y0 - 34, x1 - x0 + 68, y1 - y0 + 68, 12, FR.cream, 3, seed);
    MAR.frameLines(ctx, x0, y0, x1 - x0, y1 - y0, 0, FR.blackL, 5, seed + 4);
    MAR.frameLines(ctx, x0, y0, x1 - x0, y1 - y0, 10, FR.ochre, 3, seed + 8);
  }
  // oturan figür (O.desk) k ölçeğinde: masa, tabure ve el hedefleri figürle birlikte ölçeklenir (O.desk masayı figür ölçeğine göre kurmaz)
  function oturan(ctx, t, x, fl, k, o) { ctx.save(); ctx.translate(x, fl); ctx.scale(k, k); ctx.translate(-x, -fl); const R = O.desk(ctx, t, { ...o, x, fl }); ctx.restore(); return R; }
  function odaGece(c, y0, y1, o = {}) { // panonun içi: gece odası, okra duvar karanlıkta, pencerede yıldızlar (ay yok)
    const g = c.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, '#5A4636'); g.addColorStop(1, '#3E3024'); c.fillStyle = g; c.fillRect(-200, y0 - 200, 1500, y1 - y0 + 400);
    c.fillStyle = '#6E5644'; c.fillRect(-200, o.fl ?? y1 - 150, 1500, 400);
    if (o.pencere) { const [wx, wy, ww, wh] = o.pencere; c.fillStyle = '#1C2236'; c.fillRect(wx, wy, ww, wh); const r = rng(o.seed || 3); c.fillStyle = '#F3E6C8'; for (let i = 0; i < 9; i++) { c.globalAlpha = .4 + .5 * r(); c.beginPath(); c.arc(wx + r() * ww, wy + r() * wh, 1.6, 0, TAU); c.fill(); } c.globalAlpha = 1; c.strokeStyle = '#2A1E16'; c.lineWidth = 8; c.strokeRect(wx, wy, ww, wh); }
  }
  function tabak(c, x, y, k = 1, o = {}) { // dolu tabak: ekmek, üzüm, peynir; iç yüzü görünen pişmiş toprak (tava okunmasın)
    c.save(); c.translate(x, y); c.scale(k, k);
    c.fillStyle = '#8A5634'; c.beginPath(); c.ellipse(0, 0, 60, 18, 0, 0, TAU); c.fill(); c.fillStyle = '#A86E44'; c.beginPath(); c.ellipse(0, -3, 52, 13, 0, 0, TAU); c.fill();
    c.fillStyle = '#B88450'; c.beginPath(); c.ellipse(-16, -12, 26, 13, 0, PI, TAU); c.fill(); c.fillStyle = '#D9B47A'; c.beginPath(); c.ellipse(-16, -14, 18, 6, 0, 0, TAU); c.fill();
    c.fillStyle = '#5A3046'; for (let i = 0; i < 7; i++) { c.beginPath(); c.arc(18 + (i % 3) * 8, -10 - Math.floor(i / 3) * 7, 5, 0, TAU); c.fill(); }
    c.fillStyle = '#E8D9A8'; c.fillRect(30, -14, 16, 10);
    if (o.buhar > 0) { c.strokeStyle = `rgba(240,230,210,${(.35 * o.buhar).toFixed(3)})`; c.lineWidth = 3; c.lineCap = 'round'; for (let i = 0; i < 3; i++) { const w = Math.sin(FIG_T * 2 + i) * 4; c.beginPath(); c.moveTo(-20 + i * 18, -26); c.bezierCurveTo(-30 + i * 18 + w, -50, -8 + i * 18 - w, -60, -18 + i * 18 + w, -84); c.stroke(); } }
    c.restore();
  }
  function sikkeler(c, x, y, say) { // sikke yığınları (soluk okra-gümüş); 'say' ile en sağdaki yığın büyür
    for (let k = 0; k < 4; k++) { const h = 3 + ((k * 7) % 5) + (k === 3 ? Math.floor(say * 6) : 0);
      for (let i = 0; i < h; i++) { c.fillStyle = i % 2 ? '#B8862A' : '#E3AE3C'; /* Neon turu 2: soluk sikke fincan/mum okunuyordu → altın */ c.beginPath(); c.ellipse(x + k * 40, y - i * 7, 17, 6, 0, 0, TAU); c.fill(); c.strokeStyle = 'rgba(80,60,30,.6)'; c.lineWidth = 1; c.stroke(); } }
  }
  // ── P08 · orta · S09 · iki pano üst üste: 'Para' üstte sikke sayan, 'şöhret'te kamera alttaki panoya iner (boş basamaklara bakan), 'yemek'te ikisi birden: el sürülmemiş tabaklar, 'uyku'da gece koyulaşır, kandil yanar ──
  KAYIT(KS(8), 'P08', 'orta', 'İki pano: sikke sayan ve alkış bekleyen; el sürülmemiş tabaklar', (ctx, st) => {
    const t = st.t, tP = W('S09', 'para'), tS = W('S09', 'şöhret'), tY = W('S09', 'yemek'), tU = W('S09', 'uyku');
    const d1 = ramp(t, tS - .2, tS + .4, E.io2) /* Neon, tur 4: 1 sn'lik kayışta 'İÇİN,' pano arası şeritten geçiyordu → 0,6 sn */, d2 = ramp(t, tY - .3, tY + .8, E.io2);
    baseT(ctx); ctx.fillStyle = FR.red; ctx.fillRect(-600, -600, 2300, 3200); MAR.brushRect(ctx, -200, -400, 1480, 2600, FR.red, 31, { dens: .35 });
    const cy = lerp(lerp(520, 1250, d1), 945, d2) /* Carbon, tur 4: altyazı (y 1372) panoların alt çerçeve çizgilerinin içinden geçiyordu ve 1320'de üst panodaki figürün başı kesiliyordu → üst pano 585→520, alt pano 1320→1250: altyazı panonun içinde, çizgiler altında */, z = lerp(1.22, .99, d2) + .03 * ramp(t, tU - .2, st.end, E.sine);
    camAt(ctx, 540 + 8 * Math.sin(t * .4), cy, z);
    const gece = ramp(t, tU - .2, tU + .8, E.io2);
    // üst pano: sikke sayan (masada; tabak kenara itilmiş, el sürülmemiş); pencere solda, kandil sağda (başın arkasında değil)
    pano(ctx, ...PA, c => {
      const fl = 840;
      odaGece(c, PA[1], PA[3], { pencere: [130, 320, 110, 140], seed: 4, fl });
      const say = ramp(t, tP, W('S09', 'için') + .2, E.lin), wob = Math.sin(t * 7) * 8 * (say > 0 && say < 1 ? 1 : .3), x = 330, k = .66, DY = fl - 236;
      oturan(c, t, x, fl, k, { write: 0, up: .15, nod: .14, lk: O.LK.MAN2, pen: false, ink: false, scroll: false,
        hN: [x + 190 + wob, DY - 34], hF: [x + 150, DY - 22], handN: 'fist', handF: 'flat',
        onDesk: (cc, D0, D1, DY2) => { sikkeler(cc, D0 + 70, DY2 - 30, say); tabak(cc, D1 - 50, DY2 - 24, .9); } });
      MAR.oilLamp(c, 800, fl - 236 * k - 18, .9, t, { br: 1, R: 160 });
      if (gece > 0) { c.fillStyle = `rgba(20,24,44,${(.28 * gece).toFixed(3)})`; c.fillRect(-200, 0, 1500, 1000); }
    }, 401);
    // alt pano: şöhret meraklısı alçak kürsüde ayakta, çenesi kalkık, boş basamaklara bakar; yanında el sürülmemiş tabak (buharı söner)
    pano(ctx, ...PB, c => {
      const y0 = PB[1], fl = 1560;
      const g = c.createLinearGradient(0, y0, 0, fl); g.addColorStop(0, '#2E3450'); g.addColorStop(1, '#6C6276'); c.fillStyle = g; c.fillRect(-200, y0 - 100, 1500, 800);
      for (let i = 0; i < 6; i++) { c.fillStyle = mixCol('#8E8068', '#5A5044', i / 6); c.fillRect(-200, fl - 70 - i * 70, 520 - i * 40, 70); c.fillStyle = 'rgba(30,24,20,.35)'; c.fillRect(-200, fl - 70 - i * 70, 520 - i * 40, 8); }
      c.fillStyle = '#7A6A54'; c.fillRect(-200, fl, 1500, 200);
      c.fillStyle = '#9A8A6E'; c.fillRect(560, fl - 46, 300, 46); c.fillStyle = '#6E604C'; c.fillRect(560, fl - 46, 300, 8);
      const look = ramp(t, tS - .1, tS + .6, E.io2);
      const f = O.stand(c, 700, fl - 46, 4.4, -1, { ...O.LK.MAN3, robeCol: '#3A2C26', himCol: '#6A3A26', headgear: 'wreath' }, { seed: 12, idle: .5, torso: -.04, neck: -.08 - .06 * look, head: -.16 - .08 * look, hN: [4, 22], hF: [-1, 24] });
      figure(c, f);
      // Neon turu 1: 'şöhret meraklısı' görüntüden okunmuyordu → başında altın defne çelengi (filmin tek vurgu rengi MAR.gold; figürün kendi kırmızı çelengi bu boyda görünmüyordu)
      { const hp = O.headOf(c, f), s = 4.4, d = -1, tilt = -.16 - .08 * look; c.save(); c.translate(hp[0], hp[1]); c.rotate(tilt * d);
        for (let i = 0; i < 9; i++) { const u = i / 8, x = lerp(4.4, -5.6, u) * s * d, y = (lerp(-11.2, -10.2, u) - Math.sin(u * PI) * 1.9) * s;
          for (const sg of [-1, 1]) { c.fillStyle = sg < 0 ? '#E3AE3C' : '#C89428'; c.beginPath(); c.ellipse(x, y + sg * 2.4, 3.2, 7.5, (-.6 + u * 1.2) * d + sg * .9, 0, TAU); c.fill(); } }
        c.restore(); }
      c.fillStyle = '#5A4434'; c.fillRect(900, fl - 70, 70, 70); tabak(c, 935, fl - 74, .8, { buhar: 1 - d2 });
      if (gece > 0) { c.fillStyle = `rgba(20,24,44,${(.28 * gece).toFixed(3)})`; c.fillRect(-200, y0, 1500, 800); }
    }, 411);
  });

  // ───────────────────────────── ordugâh, sabah işi ─────────────────────────────
  function gokSafak(ctx, t, ufuk, k) { // şafak: üst soluk mavi-gri, ufukta yatay sıcak şerit (yuvarlak güneş yok: başın arkasında ışık olmasın)
    const g = ctx.createLinearGradient(0, -200, 0, ufuk); g.addColorStop(0, mixCol('#3A4058', '#8FA2AE', k)); g.addColorStop(.7, mixCol('#8A7C84', '#D8CDB4', k)); g.addColorStop(1, mixCol('#C99A70', '#EFC98E', k));
    ctx.fillStyle = g; ctx.fillRect(-600, -600, 2300, ufuk + 600);
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.translate(200, ufuk); ctx.scale(1, .18); glow(ctx, 0, 0, 900, `rgba(255,190,110,${(.16 + .22 * k).toFixed(3)})`); ctx.restore();
    const r = rng(71); ctx.fillStyle = `rgba(246,240,226,${(.25 + .3 * k).toFixed(3)})`;
    for (let i = 0; i < 6; i++) { const cx = ((r() * 1600 + t * (8 + r() * 6)) % 1600) - 300, cy = 120 + r() * 300; ctx.beginPath(); ctx.ellipse(cx, cy, 120 + r() * 100, 11 + r() * 8, 0, 0, TAU); ctx.fill(); }
  }
  // ── P09 · geniş · S10 · Tuna kıyısında ordugâh, şafak: önde Marcus açık havada masada, karşısında tek davacı; 'insanlar'da davacı tableti masaya bırakır;
  //    arkada dağınık sabah işi (ip çeken, at tımarı, kazan karıştıran; farklı yönler, sıra yok); 'ucuz'da Marcus başını kaldırır, şafak ışığı ordugâha yayılır ──
  KAYIT(KS(9), 'P09', 'geniş', 'Ordugâhta sabah işi; Marcus davacıyı dinler', (ctx, st) => {
    const t = st.t, u = st.p, tI = W('S10', 'insanlar'), tU = W('S10', 'ucuz');
    baseT(ctx); camAt(ctx, lerp(545, 535, E.sine(u)), lerp(960, 985, E.sine(u)), lerp(1.0, 1.05, E.sine(u)));
    const k = ramp(t, st.at, st.end + .5, E.sine) * .6 + .4 * ramp(t, tU - .2, tU + 1.2, E.io2);
    const ufuk = 620;
    gokSafak(ctx, t, ufuk, k);
    karsiKiyi(ctx, ufuk + 6, mixCol('#3C4438', '#5E6A4E', k), 9);
    irmak(ctx, t, ufuk + 18, ufuk + 190, { col: mixCol('#5A6470', '#9AAAAE', k), parilti: `rgba(250,220,170,${(.4 + .3 * k).toFixed(2)})` });
    ctx.fillStyle = mixCol('#6A5638', '#C4A878', k); ctx.beginPath(); ctx.moveTo(-600, ufuk + 196); ctx.bezierCurveTo(200, ufuk + 186, 800, ufuk + 210, 1700, ufuk + 194); ctx.lineTo(1700, 2600); ctx.lineTo(-600, 2600); ctx.fill();
    ctx.fillStyle = mixCol('#3E3024', '#6A5038', k);
    for (let x = -40; x < 1120; x += 15) { const yb = ufuk + 214, hh = 36 + noise1(x * .2, 9) * 5; ctx.beginPath(); ctx.moveTo(x - 6, yb); ctx.lineTo(x - 6, yb - hh); ctx.lineTo(x, yb - hh - 8); ctx.lineTo(x + 6, yb - hh); ctx.lineTo(x + 6, yb); ctx.closePath(); ctx.fill(); }
    [[-20, 900, 86, 62], [560, 880, 70, 52], [930, 920, 96, 70]].forEach(([x, y, w, h]) => MAR.rTent(ctx, x, y, w, h, .3 - .3 * k));
    MAR.pennant(ctx, 50, 905, 140, t, '#9A3426'); // başlardan uzakta (sol arka)
    // arka sağ: at tımarı (at durur; seyis yanında, el atın böğründe)
    { O.horse(ctx, 880, 1000, 1.4, 1, 0, 0, { col: '#4A3426' }); const br = Math.sin(t * 3); // at sağa bakar, başı görünür (seyis önünde, boynunu fırçalar)
      const f = O.stand(ctx, 975, 1008, 2.0, -1, O.LK.MAN1, { seed: 35, torso: .08, hN: [12 + 3 * br, 22], hF: [6, 26] }); figure(ctx, f); }
    // arka orta: kazan karıştıran (kollar aşağıda, çubuk kazana iner); küçük ateş taşların arasında; duman yukarı, başlardan uzak
    { const x = 500, fl = 975, stir = Math.sin(t * 2.6);
      MAR.flame(ctx, x - 62, fl - 4, 30, t, .8, 5); ctx.fillStyle = '#5A4A3A'; for (const dx of [-90, -62, -34]) { ctx.beginPath(); ctx.ellipse(x + dx, fl - 2, 12, 7, 0, 0, TAU); ctx.fill(); }
      ctx.fillStyle = '#3A2A20'; ctx.fillRect(x - 86, fl - 44, 48, 22); ctx.beginPath(); ctx.ellipse(x - 62, fl - 44, 24, 7, 0, 0, TAU); ctx.fill();
      MAR.smoke(ctx, x - 62, fl - 60, t, .5, 4);
      const f = O.stand(ctx, x, fl, 2.0, -1, O.LK.MAN2, { seed: 31, torso: .22, neck: .1, head: .1, hN: [12 + 3 * stir, 26], hF: [9 - 2 * stir, 28] }); figure(ctx, f);
      ctx.strokeStyle = '#3B2A1E'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(f.ik.hN[0], f.ik.hN[1]); ctx.lineTo(x - 64 + 5 * stir, fl - 46); ctx.stroke(); }
    // ön: Marcus açık havada küçük masada (oturur, sağa bakar); karşısında tek davacı ayakta; 'insanlar'da tablet masaya
    { const fl = 1270, x = 150, kk = .72, DY = fl - 236;
      const giv = ramp(t, tI - .3, tI + .5, E.io2), put = ramp(t, tI + .5, tI + 1.1, E.io2), look = ramp(t, st.at + .1, tI, E.io2); // Neon turu 1: 'ucuz'a dek başı eğikti, davacıyı umursamıyor gibi okunuyordu → 'Sana'dan 'insanlar'a başını kaldırır
      const fP = O.stand(ctx, 790, fl, 5.0, -1, O.LK.MAN2, { seed: 41, torso: .08 + .06 * giv * (1 - put), neck: .05, head: .08 - .06 * look, hN: [lerp(3, 11, giv * (1 - put)), lerp(25, 20, giv * (1 - put))], hF: [-1, 24] });
      figure(ctx, fP);
      const deskX = x + 345 * kk, deskY = fl - (236 + 30) * kk, tab = lerp2(fP.ik.hN, [deskX, deskY], put);
      oturan(ctx, t, x, fl, kk, { write: 0, up: .35 + .65 * look, nod: .1 * (1 - look), lk: MAR.LK_MAR, pen: false, ink: true, lines: 1, hN: [x + 126, DY - 40], hF: [x + 116, DY - 18] });
      ctx.save(); ctx.translate(tab[0], tab[1]); ctx.rotate(-.06); ctx.fillStyle = '#6A4A2E'; ctx.fillRect(-26, -16, 52, 30); ctx.fillStyle = '#3A2E24'; ctx.fillRect(-20, -11, 40, 20); ctx.restore(); }
  });

  // ── P10 · ayrıntı · S11 · defter kapanır: 'Kendine'de rulo sola sarılır, kandil kısılır ──
  KAYIT(KS(10), 'P10', 'ayrıntı', 'Defter sarılır, kandil kısılır', (ctx, st) => {
    const t = st.t, u = st.p, tK = W('S11', 'kendine'), roll = ramp(t, tK - .1, W('S11', 'söylemediği') - .1, E.io2);
    const c = toW([lerp(560, 240, roll), 330]);
    baseT(ctx); camAt(ctx, c[0] - 20, c[1] + 90, lerp(1.7, 1.8, E.sine(u))); // Neon turu 2: altyazı son Yunanca satıra değiyordu → +40 yerine +90
    defter(ctx, t, lerp(PW, 110, roll), { br: 1 - .4 * roll });
  });
  // Neon turu 2: kapanış yazısı (sart.js, KURGU.kapanis) duvarın frizi ve çerçeve çizgisiyle çakışıyordu → arkasına yumuşak koyu bant (ekran koordinatında)
  const KAP = window.KURGU.kapanis;
  const kapBant = (ctx, st) => { const a = E.out3(clamp((st.t - KAP.t0) / .35)); if (a <= 0) return;
    ctx.save(); ctx.setTransform(RS, 0, 0, RS, 0, 0); ctx.globalAlpha = a; // üstten inen koyu geçiş (leke değil: ekranın tepesi kararır)
    const g = ctx.createLinearGradient(0, 0, 0, KAP.y + 150); g.addColorStop(0, 'rgba(14,8,6,.82)'); g.addColorStop(.62, 'rgba(14,8,6,.62)'); g.addColorStop(1, 'rgba(14,8,6,0)');
    ctx.fillStyle = g; ctx.fillRect(0, 0, 1080, KAP.y + 150); ctx.restore(); };
  SHOTS[SHOTS.length - 1].over = kapBant;
  // ── P11 · orta · S11 'söylemediği' → son · duvar 1'e dönüş (döngü): imza çizgisiz, kamera ilk karenin kadrajına (CAM_A) varır ──
  KAYIT(W('S11', 'söylemediği'), 'P11', 'orta', 'Duvar 1 (döngü): son kare ilk kare', (ctx, st) => {
    const t = st.t, u = ramp(t, st.at, SZ.DUR, E.out2);
    baseT(ctx); camAt(ctx, CAM_A[0], lerp(900, CAM_A[1], u), lerp(1.22, CAM_A[2], u));
    duvar1(ctx, t);
  });
  SHOTS[SHOTS.length - 1].over = kapBant;
})();
