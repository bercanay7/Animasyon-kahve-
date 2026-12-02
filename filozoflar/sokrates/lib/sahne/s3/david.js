// DAVID seti, SAHİP-3: P093, P094, P095. Bu dosyayı yalnız bu sahip değiştirir.
// Gerçek görsel: J.-L. David, Sokrates'in Ölümü (1787, Met 31.45, kamu malı; kaynak/gorsel/david1787_met31.45.jpg, 2400 px).
// Tablo dünyada 1920 genişliğe oturur (yükseklik 1278); noktalar tablo oranı (0..1). Doku ve gren yok (sok.js post: id 'E').
'use strict';
(() => {
  const AD = 'david1787_met31.45.jpg', POST = { id: 'E', tex: 0, vig: .25, grain: .03 };
  const dims = () => { const im = gorsel(AD); return im ? [1920, 1920 * im.height / im.width] : [1920, 1278]; };
  const P = (u, v) => { const [w, h] = dims(); return [u * w, v * h]; };
  function paint(ctx, c, o = {}) {
    const im = gorsel(AD); baseT(ctx); ctx.fillStyle = '#050403'; ctx.fillRect(0, 0, W, H);
    if (!im) return;
    camAt(ctx, c[0], c[1], c[2]);
    const [w, h] = dims(); ctx.imageSmoothingQuality = 'high'; ctx.drawImage(im, 0, 0, w, h);
    if (o.light) { // bir figürün çevresi aydınlanır: geri kalan hafif kararır, odakta sıcak hafif ışık (hale değil: geniş, yumuşak, figürün arkasında değil)
      const L = o.light; ctx.save(); ctx.globalCompositeOperation = 'multiply'; const g = ctx.createRadialGradient(L.x, L.y, L.r * .2, L.x, L.y, L.r * 1.6);
      g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(1, `rgba(${Math.round(255 - 150 * L.a)},${Math.round(255 - 150 * L.a)},${Math.round(255 - 140 * L.a)},1)`);
      ctx.fillStyle = g; ctx.fillRect(-2000, -2000, 6000, 6000); ctx.restore(); }
  }
  // küçük kırmızı ok: from → to, a (0..1) kendini çizer; z kamera yakınlığı (çizgi ekranda sabit kalınlık)
  function arrow(ctx, from, to, a, z, alpha = 1) {
    if (a <= 0 || alpha <= 0) return; const tip = lerp2(from, to, a);
    ctx.save(); ctx.globalAlpha *= alpha; ctx.strokeStyle = '#D8392B'; ctx.fillStyle = '#D8392B'; ctx.lineWidth = 6 / z * 1.6; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(...from); ctx.lineTo(...tip); ctx.stroke();
    if (a > .6) { const d = sub(to, from), n = scl(d, 1 / len(d)), k = 16 / z * 1.6, o = [-n[1], n[0]];
      ctx.beginPath(); ctx.moveTo(...tip); ctx.lineTo(...add(tip, add(scl(n, -k * 1.6), scl(o, k)))); ctx.lineTo(...add(tip, add(scl(n, -k * 1.6), scl(o, -k)))); ctx.closePath(); ctx.fill(); }
    ctx.restore();
  }

  // P093 · geniş · F12 · David'in tablosunun tamamı (kısa); 'resmetti' çok yavaş yaklaşır; 'orada' kamera tablonun soluna (yaşlı adama) kayar
  plan('P093', (ctx, st) => {
    const t = st.t, tR = Wd('F12', 'resmetti'), tO = Wd('F12', 'orada'), [w, h] = dims();
    const c0 = [w / 2, h / 2, H / h], c1 = [w / 2, h / 2 - 10, H / h * 1.05], c2 = [...P(.3, .5), 1.55];
    const c = camMix(camMix(c0, c1, ramp(t, st.at, tR + 2, E.lin), E.lin), c2, ramp(t, tO - .2, st.end, E.io3), E.lin);
    paint(ctx, c);
  }, { mb: 4, post: POST, over: (ctx, st) => kunye(ctx, 'J.-L. David, Sokrates’in Ölümü, 1787 (Met)', st.lt, st.d) });

  // P094 · ayrıntı · F13 · Ayak ucundaki yaşlı adam; kırmızı ok ('ucunda' çizilir, 'Platon' bir kez nabız atar, 'değildi' söner); 'yirmili' çevresi hafif kararır
  //   Kadraj zinciri dışarıda bırakır (yatağın kenarındaki zincir x ≈ 0,37).
  plan('P094', (ctx, st) => {
    const t = st.t, W2 = w => Wd('F13', w), tU = W2('ucunda'), tPl = W2('platon'), tY = W2('yirmili'), tD = W2('değildi');
    const [w, h] = dims(), z = lerp(3.7, 4.05, E.sine(st.p)), c = [.236 * w, .53 * h, z];
    const dim = ramp(t, tY - .2, tY + .8, E.io2) * (1 - ramp(t, tD + .3, tD + 1.2, E.io2));
    paint(ctx, c, dim > 0 ? { light: { x: .276 * w, y: .55 * h, r: 120, a: .55 * dim } } : {});
    const hp = P(.282, .487), from = [hp[0] + 105, hp[1] - 83], to = [hp[0] + 36, hp[1] - 28]; // K4: uç başa değmesin
    const pulse = t > tPl && t < tPl + .6 ? 1 + .25 * Math.sin((t - tPl) / .6 * PI) : 1;
    ctx.save(); ctx.translate(...to); ctx.scale(pulse, pulse); ctx.translate(-to[0], -to[1]);
    arrow(ctx, from, to, ramp(t, tU - .1, tU + .45, E.out3), z, 1 - ramp(t, tD, tD + .6, E.io2)); ctx.restore();
  }, { mb: 4, post: POST });

  // P095 · yakın · F14 · Merdivende geri dönüp bakan kadın (Ksanthippe); 'sabah' çevresi aydınlanır
  //   Tablodaki kalkık açık el yüzün hemen yanında: kırpmayla ayrılamıyor (görselin çözünürlüğü); ışık yüz ve gövdeye odaklı.
  plan('P095', (ctx, st) => {
    const t = st.t, tB = Wd('F14', 'bakan'), tS = Wd('F14', 'sabah'), [w, h] = dims();
    const c = camMix([.208 * w, .43 * h, 4.0], [.206 * w, .425 * h, 4.3], st.p, E.sine); // sağdaki duvara kalkık kol kadraj dışında
    const lit = ramp(t, tS - .2, tS + 1.0, E.io2);
    paint(ctx, c, { light: { x: .224 * w, y: .425 * h, r: 70 + 30 * lit, a: lerp(.25, .6, lit) } });
    if (lit > 0) { ctx.save(); ctx.globalCompositeOperation = 'soft-light'; ctx.globalAlpha = .45 * lit; const g = ctx.createRadialGradient(.224 * w, .425 * h, 0, .224 * w, .425 * h, 110);
      g.addColorStop(0, 'rgba(255,214,160,1)'); g.addColorStop(1, 'rgba(255,214,160,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, w, h); ctx.restore(); }
  }, { mb: 4, post: POST });
})();
