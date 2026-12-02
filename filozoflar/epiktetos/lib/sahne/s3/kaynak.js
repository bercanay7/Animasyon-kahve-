// KAYNAK seti, SAHİP-3: P055, P056, P057, P058, P059, P060, P061, P062. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Ortak yardımcılar epk.js'ten (kDraw, grabArm, bracelet, clayLamp, stool, epkGlaze…) ödünç; değiştirilmez.
// SAHİP-3'ün set dosyaları arasında paylaşılan yardımcılar window.S3 altında (bu dosyada tanımlanır; çizim anında kullanılır).
// Görüntü kuralı: bacak her anlatıda başka çizilir: Kelsos = efendinin elleri ve altın halka; şerhçi = değnekli topal yürüyüş; sözlük = hasta yatağı.
'use strict';
(() => {
  const S3 = window.S3 = window.S3 || {};
  const INK = SK.ink, SEP = '#4A3020', PAGE = '#F1E4C6', PAGE_D = '#D9C29A';

  // ── zaman: epk.js sahneleri (sceneB/C/D) kapı düzeninin ZAMAN.planId'sini okur; filmde planın kendi aralığını veririz ──
  S3.zaman = (t0, t1, fn) => { const z0 = window.ZAMAN; window.ZAMAN = { planId: () => ({ t0, t1 }) }; try { fn(); } finally { window.ZAMAN = z0; } };

  // ── organik beliriş / çözülme: içerik ayrı katmanda çizilir, düşük frekanslı gürültü eşiğiyle kesilir (saydam karışım yok) ──
  const MK = makeCanvas(480, 270), MX = MK.getContext('2d');
  S3.reveal = (ctx, p, draw, o = {}) => {
    if (p <= 0) return; if (p >= 1) { draw(ctx); return; }
    const T = ctx.getTransform(), lx = layer('s3rv'); lx.setTransform(T); draw(lx);
    const nm = noiseMask(), id = MX.createImageData(480, 270), d = id.data, soft = o.soft ?? .06, th = lerp(1 + soft, -soft, p), ox = (o.seed || 0) * 37 % 480;
    for (let k = 0; k < nm.length; k++) { const x = k % 480, y = (k / 480) | 0; const v = nm[y * 480 + (x + ox) % 480]; d[k * 4 + 3] = clamp((v - th) / soft + .5) * 255; }
    MX.putImageData(id, 0, 0);
    lx.setTransform(1, 0, 0, 1, 0, 0); lx.globalCompositeOperation = 'destination-in'; lx.imageSmoothingQuality = 'high'; lx.drawImage(MK, 0, 0, CW, CH); lx.globalCompositeOperation = 'source-over';
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(LY.s3rv, 0, 0); ctx.restore();
  };
  // kenardan silme: bölgeyi zemin rengiyle örter (dalgalı kenar, saydam karışım değil). dir: 1 soldan sağa, -1 sağdan sola
  S3.wipeCover = (ctx, x, y, w, h, m, col, dir = 1, seed = 3) => {
    if (m <= 0) return; ctx.save(); ctx.beginPath(); ctx.rect(x, y, w, h); ctx.clip(); ctx.fillStyle = col; ctx.beginPath();
    const ex = dir > 0 ? x + (w + 80) * m - 40 : x + w - (w + 80) * m + 40, x0 = dir > 0 ? x - 10 : x + w + 10;
    ctx.moveTo(x0, y - 10); for (let k = 0; k <= 24; k++) { const yy = y - 10 + (h + 20) * k / 24; ctx.lineTo(ex + noise1(yy * .012, seed) * 46 * dir, yy); } ctx.lineTo(x0, y + h + 10); ctx.closePath(); ctx.fill(); ctx.restore();
  };

  // ── toz: ufalanan papirüs kırıntıları (küçük düzensiz pullar, aşağı ve sağa savrulur) ──
  S3.dust = (ctx, t, t0, x0, x1, y0, y1, n, seed, col = '150,112,72') => {
    const u = t - t0; if (u < 0 || u > 3) return; const r = rng(seed); ctx.save();
    for (let i = 0; i < n; i++) { const sx = lerp(x0, x1, r()), sy = lerp(y0, y1, r()), d = r() * .9, uu = u - d; const sz = 2 + r() * 6, vx = 40 + r() * 120, vy = 20 + r() * 90, sp = r() * 6;
      if (uu < 0 || uu > 2) continue; ctx.globalAlpha = .8 * (1 - uu / 2); ctx.fillStyle = `rgb(${col})`;
      ctx.save(); ctx.translate(sx + vx * uu, sy + vy * uu * uu * .6 - 30 * uu); ctx.rotate(sp + uu * 3); ctx.fillRect(-sz, -sz * .45, sz * 2, sz * .9); ctx.restore(); }
    ctx.restore();
  };
  // ── kanca sahnesi (Kelsos'un anlatısı): kapı D'nin ilk çekiminin dünyası; bend 0..1 bacağın zorlanması ──
  S3.kP = (bend, sm = .5) => ({ bend, kn: lerp(.5, -.14, bend), sm, sp: 0 });
  S3.kancaWorld = (ctx, t, bend = .3, o = {}) => {
    epkGlaze(ctx, { x: 1300, y: 420, r: 1300 }); wallBand(ctx, 150); epkFloor(ctx, KD.fl);
    if (o.lamp !== false) clayLamp(ctx, 1760, KD.fl - 8, 2.2, t);
    return kDraw(ctx, t, S3.kP(bend, o.sm ?? .5), { still: o.still });
  };
  // altın halkanın dünyadaki yeri (kDraw ile aynı hesap: incikteki elin ön kolu, u = .62)
  S3.braceletPt = R => { const sh = [R.ank[0] - 250, R.ank[1] - 290], tg = [R.shin[0] - 6, R.shin[1] - 14], r = ik2(sh, tg, BL.up * 13.5, BL.fo * 13.5, 1); return lerp2(r.j, r.e, .62); };
  S3.ringGlow = (ctx, R, a, t) => { if (a <= 0) return; const b = S3.braceletPt(R); ctx.save(); ctx.globalAlpha = a; glow(ctx, b[0], b[1], 150, `rgba(255,205,110,${(.55 + .1 * Math.sin(t * 5)).toFixed(3)})`);
    ctx.globalCompositeOperation = 'lighter'; glow(ctx, b[0], b[1], 46, 'rgba(255,220,150,.45)'); ctx.restore(); };

  // ── pano (vazo metopu): dünya (fx, fy) kare ortasına, z yakınlıkla; çerçeve koyu kontur + iç kil çizgi ──
  S3.panel = (ctx, x, y, w, h, fx, fy, z, draw, o = {}) => {
    ctx.save(); ctx.beginPath(); ctx.rect(x, y, w, h); ctx.clip();
    ctx.translate(x + w / 2, y + h / 2); const k = z * w / 1920; ctx.scale(k, k); ctx.translate(-fx, -fy);
    draw(ctx); ctx.restore();
    if (o.dim > 0) { ctx.save(); ctx.fillStyle = `rgba(${o.dimRGB || '214,186,150'},${o.dim.toFixed(3)})`; ctx.fillRect(x, y, w, h); ctx.restore(); }
    if (o.frame !== false) { ctx.save(); ctx.strokeStyle = INK; ctx.lineWidth = 4; ctx.strokeRect(x, y, w, h); ctx.strokeStyle = 'rgba(122,58,34,.55)'; ctx.lineWidth = 2; ctx.strokeRect(x + 10, y + 10, w - 20, h - 20); ctx.restore(); }
  };

  // ── yazı satırları (okunmaz el yazısı: sözcük öbekleri). p: yazılma oranı ──
  S3.rows = (ctx, x, y, w, n, lh, seed, o = {}) => {
    const r = rng(seed), p = o.p ?? 1, A0 = ctx.globalAlpha; ctx.save(); ctx.strokeStyle = o.col || SEP; ctx.lineWidth = o.lw || 3; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    for (let i = 0; i < n; i++) {
      const yy = y + i * lh, wEnd = i === n - 1 && o.lastShort !== false ? w * (.45 + r() * .3) : w; let xx = x;
      if (o.skip && o.skip.includes(i)) { for (let k = 0; k < 12; k++) r(); continue; }
      ctx.globalAlpha = A0 * (o.a ?? 1) * (o.rowA ? o.rowA(i) : 1);
      while (xx < x + wEnd) {
        const ww = (18 + r() * 52) * (o.k || 1); if ((xx - x) / w > p * n - i) break;
        ctx.beginPath(); for (let u = 0; u <= ww; u += 6 * (o.k || 1)) ctx.lineTo(xx + u, yy + Math.sin(u * .55 + i + xx) * 2.6 * (o.k || 1) - (u % 18 < 6 ? 3 * (o.k || 1) : 0)); ctx.stroke();
        xx += ww + (10 + r() * 8) * (o.k || 1);
      }
    }
    ctx.restore();
  };
  // ── rulo (açık papirüs): x0..x1, y üst, h yükseklik; uçlarda sarılı silindir ──
  S3.scroll = (ctx, x0, x1, y, h, o = {}) => {
    ctx.save();
    ctx.fillStyle = 'rgba(60,30,16,.18)'; ctx.fillRect(x0 + 8, y + 12, x1 - x0, h); // gölge
    const g = ctx.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, PAGE_D); g.addColorStop(.12, PAGE); g.addColorStop(.88, PAGE); g.addColorStop(1, PAGE_D);
    ctx.fillStyle = g; ctx.fillRect(x0, y, x1 - x0, h); ctx.strokeStyle = 'rgba(74,48,32,.55)'; ctx.lineWidth = 2; ctx.strokeRect(x0, y, x1 - x0, h);
    for (const [xe, side] of [[x0, -1], [x1, 1]]) { if (o.ends === false) continue; if (side < 0 && o.noLeft) continue; if (side > 0 && o.noRight) continue;
      const rw = 22 * (h / 160); ctx.fillStyle = '#E3CDA4'; ctx.beginPath(); ctx.ellipse(xe, y + h / 2, rw, h / 2 + 6, 0, 0, TAU); ctx.fill(); ctx.strokeStyle = SEP; ctx.lineWidth = 2.4; ctx.stroke();
      ctx.beginPath(); ctx.ellipse(xe, y + h / 2, rw * .45, h / 2 - 8, 0, 0, TAU); ctx.strokeStyle = 'rgba(74,48,32,.45)'; ctx.lineWidth = 1.6; ctx.stroke(); }
    ctx.restore();
  };
  // ── kodeks: açık kitap (iki sayfa, kıvrık sayfa kenarları, sayfa katmanları), süssüz; open 0..1: kapak sırttan açılır. Haç, süs, hale, başlık yok ──
  const pagePath = (c, cx, y0, y1, w, side, bend) => { // side -1 sol, 1 sağ
    const xo = cx + side * w; c.moveTo(cx, y0 + bend); c.quadraticCurveTo(cx + side * w * .45, y0 - bend * .6, xo, y0); c.lineTo(xo, y1); c.quadraticCurveTo(cx + side * w * .45, y1 - bend * .9, cx, y1 + bend * .6); c.closePath(); };
  S3.codex = (ctx, cx, cy, w, h, open = 1, o = {}) => {
    const hw = w / 2, y0 = cy - h / 2, y1 = cy + h / 2, bend = h * .045, cov = o.cover || '#6E3A22'; ctx.save();
    ctx.fillStyle = 'rgba(50,24,12,.22)'; ctx.beginPath(); ctx.ellipse(cx + 10, y1 + 22, hw * 1.08, 22, 0, 0, TAU); ctx.fill(); // gölge
    const page = (side, k) => { // k: sayfa genişlik oranı (açılırken)
      ctx.beginPath(); pagePath(ctx, cx, y0 - 12, y1 + 16, hw * k + 14, side, bend); ctx.fillStyle = cov; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 2.4; ctx.stroke(); // kapak
      for (let i = 3; i >= 1; i--) { ctx.beginPath(); pagePath(ctx, cx, y0 + i * 2.5, y1 + i * 3, hw * k + i * 1.5, side, bend); ctx.fillStyle = i % 2 ? '#E3CFA8' : PAGE_D; ctx.fill(); ctx.strokeStyle = 'rgba(74,48,32,.45)'; ctx.lineWidth = 1.2; ctx.stroke(); } // sayfa katmanları
      ctx.beginPath(); pagePath(ctx, cx, y0, y1, hw * k, side, bend); ctx.fillStyle = PAGE; ctx.fill(); ctx.strokeStyle = 'rgba(74,48,32,.6)'; ctx.lineWidth = 1.6; ctx.stroke();
      const fn = side > 0 ? o.right : o.left; if (fn && k > .92) { ctx.save(); ctx.beginPath(); pagePath(ctx, cx, y0, y1, hw * k, side, bend); ctx.clip(); fn(ctx, side > 0 ? cx : cx - hw, y0 + bend, hw, h - bend); ctx.restore(); }
    };
    const c = Math.cos(PI * clamp(open)), k = Math.abs(c);
    page(1, 1);
    if (open < .5) { ctx.beginPath(); pagePath(ctx, cx, y0 - 12, y1 + 16, hw * k + 14, 1, bend * k); ctx.fillStyle = cov; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 2.4; ctx.stroke(); }
    else page(-1, k);
    if (open >= .5) { const g = ctx.createLinearGradient(cx - 50, 0, cx + 50, 0); g.addColorStop(0, 'rgba(120,80,50,0)'); g.addColorStop(.5, 'rgba(120,80,50,.32)'); g.addColorStop(1, 'rgba(120,80,50,0)'); ctx.fillStyle = g; ctx.fillRect(cx - 50, y0 + bend * .5, 100, h); } // sırt gölgesi (çizgi değil)
    ctx.restore();
  };
  // ── ostrakon (kapak B'nin kırığı; bu filmde pişmiş toprak renginde, koyu kazıma). k ölçek, p: harflerin kazınma oranı ──
  const OST_P = [[-430, -50], [-350, -150], [-250, -138], [-150, -196], [-20, -170], [120, -205], [250, -168], [330, -190], [420, -96], [380, -10], [440, 70], [300, 150], [170, 128], [40, 176], [-110, 150], [-250, 168], [-330, 100], [-400, 72]];
  S3.ostrakon = (ctx, cx, cy, ang, k = 1, p = 1) => {
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(ang); ctx.scale(k, k);
    ctx.save(); ctx.translate(16, 22); ctx.beginPath(); poly(ctx, OST_P); ctx.fillStyle = 'rgba(60,28,12,.35)'; ctx.fill(); ctx.restore(); // gölge
    ctx.beginPath(); poly(ctx, OST_P.map(([x, y]) => [x, y + 18])); ctx.fillStyle = SK.clayD; ctx.fill(); // kırık kesit (kalınlık)
    ctx.beginPath(); poly(ctx, OST_P); const g = ctx.createLinearGradient(-400, -200, 300, 180); g.addColorStop(0, SK.clayL); g.addColorStop(1, SK.clay); ctx.fillStyle = g; ctx.fill();
    ctx.lineWidth = 3.2; ctx.strokeStyle = INK; ctx.stroke();
    // üst kenarda vazonun sır bandından kalan dar şerit (kırığın bir vazodan koptuğu okunsun)
    ctx.save(); ctx.beginPath(); poly(ctx, OST_P); ctx.clip(); ctx.fillStyle = '#2A1A12'; ctx.beginPath(); ctx.moveTo(-460, -150); for (let x = -460; x <= 470; x += 30) ctx.lineTo(x, -150 - 40 * Math.max(0, (x + 150) / 600) + noise1(x * .02, 4) * 8); ctx.lineTo(470, -260); ctx.lineTo(-460, -260); ctx.fill();
    meander(ctx, -460, 470, -205, 22, 'rgba(201,112,63,.8)'); ctx.restore();
    // kil yüzeyde ince çark izleri
    ctx.strokeStyle = 'rgba(140,64,32,.35)'; ctx.lineWidth = 2; for (let i = 0; i < 5; i++) { ctx.beginPath(); ctx.moveTo(-380, -60 + i * 44); ctx.quadraticCurveTo(0, -48 + i * 44 + 10, 400, -64 + i * 44); ctx.stroke(); }
    // Suda: ὑπὸ ῥεύματος, büyük harf, kile kazınmış (koyu)
    dipinto(ctx, 'ΥΠΟ', -290, -92, 86, { col: '#2A140A', align: 'left', p: clamp(p * 2), w: .085, ls: .3, seed: 3 });
    dipinto(ctx, 'ΡΕΥΜΑΤΟΣ', -340, 28, 86, { col: '#2A140A', align: 'left', p: clamp(p * 2 - 1), w: .085, ls: .25, seed: 4 });
    ctx.restore();
  };

  // ── topal yürüyüş (şerhçinin anlatısı): genç, zayıf Epiktetos, değnek yakın elde. Ayak kaymaz: basan ayak dünyada sabit.
  // Yakın (N) bacak sakat: kısa, alçak, sert adım; değnek onunla birlikte ilerler. Uzak (F) bacak uzun adım; o salınırken ağırlık sakat bacak + değnekte, kalça düşer.
  // o: {x0, fl, s, dir, t0 (yürümeye başlar), t1 (durur), rate (adım/sn), lk, seed, look (baş öne eğilir 0..1), alpha}
  S3.limpState = (t, o) => {
    const rate = o.rate || 1.35; if (o.free) return (t * rate) % 24; // sürekli yürüyüş (pano içinde; 24 adımda bir başa sarar, adım evresi aynı)
    const a = o.t0, b = o.t1, g = u => ramp(u, a, a + .35, E.io2) * (1 - ramp(u, b - .45, b, E.io2));
    let q = 0; if (t > a) { const t2 = Math.min(t, b), n = Math.max(2, Math.ceil((t2 - a) * 90)), dt = (t2 - a) / n; for (let i = 0; i < n; i++) q += g(a + (i + .5) * dt) * dt * rate; }
    return q;
  };
  S3.limp = (ctx, t, o) => {
    const s = o.s, dir = o.dir || 1, fl = o.fl, S = 11.5 * s, D = 2 * S, q = S3.limpState(t, o);
    const c = Math.floor(q / 2), sub = q - 2 * c, uN = clamp(sub), uF = clamp(sub - 1);
    const N0 = o.x0 + dir * 5 * s, F0 = o.x0 - dir * 4 * s;
    const Nx = N0 + dir * (c * D + D * E.io2(uN)), Fx = F0 + dir * (c * D + D * E.io2(uF));
    const liftN = Math.sin(uN * PI) * 2.6 * s * (sub < 1 ? 1 : 0), liftF = Math.sin(uF * PI) * 5.5 * s * (sub >= 1 ? 1 : 0);
    const fN = [Nx, fl - 3 * s - liftN, -.05 * Math.sin(uN * PI) * (sub < 1 ? 1 : 0)], fF = [Fx, fl - 3 * s - liftF, (sub >= 1 ? -.25 * Math.sin(uF * PI) : 0)];
    const x = (Nx + Fx) / 2 + dir * 1.2 * s, L = 43.4 * s * .972;
    let py = -1e9; for (const [fx, fy] of [fN, fF]) { const dx = Math.min(Math.abs(fx - x), L * .97); py = Math.max(py, fy - Math.sqrt(L * L - dx * dx)); }
    const dip = sub >= 1 ? Math.sin(uF * PI) : 0; py += dip * 2.2 * s;
    const tip = [Nx + dir * 10 * s, fl - liftN * 1.1 - 1], hand = [tip[0] - dir * 3.2 * s, py - 3 * s + dip * 1.2 * s];
    const look = o.look || 0;
    const f = { x, y: py, s, dir, sty: STY_EPK, lk: o.lk || LK_KOLE, seed: o.seed || 9, idle: .4, noFarArm: false, alpha: o.alpha,
      p: { torso: .09 + .07 * dip + .1 * look, neck: .06 + .12 * look, head: .05 + .22 * look, shF: -Math.sin(q * PI) * .22, elF: .35, handN: 'fist', handF: 'flat', mouthFlat: true, ankN: 0, ankF: 0 },
      ik: { fN, fF, hN: hand } };
    figure(ctx, f);
    // değnek: tek düz çubuk, üstte küçük kıvrık sap (yatay kiriş yok: haç/darağacı okunmasın)
    ctx.save(); ctx.globalAlpha *= o.alpha ?? 1; ctx.lineCap = 'round'; const top = [hand[0] + dir * .2 * s, hand[1] - 2.2 * s];
    for (const [w, col] of [[1.9 * s + 3, INK], [1.9 * s, '#5A2C16']]) { ctx.strokeStyle = col; ctx.lineWidth = w; ctx.beginPath(); ctx.moveTo(...tip); ctx.lineTo(...top); ctx.quadraticCurveTo(top[0] + dir * 1.6 * s, top[1] - 2.4 * s, top[0] + dir * 3.0 * s, top[1] - .6 * s); ctx.stroke(); }
    ctx.restore();
    return { x, py, q };
  };

  // ── hasta yatağı (sözlüğün anlatısı): genç sırtüstü, baş yastıkta kalkık, yüz açık, gözler açık; örtü göğüste, kol örtünün üstünde.
  // Kefen okunmasın: örtü yatağın yanından sarkar (yatak takımı), baş ve omuz açık, yatak ayaklı (sedye/tabut değil), kandil ayak ucunda (başın arkasında ışık yok).
  S3.bedWorld = (ctx, t, o = {}) => {
    const fl = 900;
    if (o.ground !== false) { epkGlaze(ctx, { x: 1000, y: 460, r: 1300 }); wallBand(ctx, 150); epkFloor(ctx, fl); }
    const bx0 = 690, bx1 = 1560, bt = 690; // yatak: çerçeve, ayaklar, şilte
    ctx.save();
    ctx.fillStyle = SK.clayD; ctx.fillRect(bx0 + 18, bt + 40, 22, fl - bt - 40); ctx.fillRect(bx1 - 40, bt + 40, 22, fl - bt - 40);
    ctx.strokeStyle = INK; ctx.lineWidth = 2; ctx.strokeRect(bx0 + 18, bt + 40, 22, fl - bt - 40); ctx.strokeRect(bx1 - 40, bt + 40, 22, fl - bt - 40);
    ctx.fillStyle = SK.clay; ctx.fillRect(bx0, bt + 22, bx1 - bx0, 26); ctx.strokeRect(bx0, bt + 22, bx1 - bx0, 26);
    ctx.beginPath(); ctx.moveTo(bx0 - 6, bt + 30); ctx.lineTo(bx0 - 6, bt - 70); ctx.quadraticCurveTo(bx0 + 10, bt - 96, bx0 + 34, bt - 74); ctx.lineTo(bx0 + 26, bt + 22); ctx.closePath(); ctx.fill(); ctx.stroke(); // baş ucu (yuvarlak tepeli tahta)
    ctx.fillStyle = '#E8D3AE'; ctx.beginPath(); ctx.roundRect(bx0 + 4, bt - 6, bx1 - bx0 - 8, 32, 12); ctx.fill(); ctx.strokeStyle = SEP; ctx.stroke(); // şilte
    ctx.restore();
    // figür: ctx pelvis etrafında -90° döner (baş solda, yüz yukarı); gövde .3 kalkık (yastığa yaslı), sırt şiltede
    const s = o.s || 7.2, px = 1180, py = bt - 4.2 * s, lift = o.lift || 0;
    const f = { x: 0, y: 0, s, dir: 1, sty: STY_EPK, lk: o.lk || LK_KOLE, seed: o.seed || 17, idle: .35, noFarArm: true,
      p: { torso: .36 + .04 * lift, neck: -.02 + .06 * lift, head: .06 + .08 * lift + .04 * Math.sin(t * .6), hipN: .32, knN: .62, hipF: .05, knF: .12, ankN: 1.5, ankF: 1.3, shN: .22 + .03 * Math.sin(t * 1.3), elN: -.05 + .12 * Math.max(0, Math.sin(t * .9)), wrN: -.25 + .2 * Math.sin(t * 1.7), handN: 'flat', mouthFlat: true, blink: o.blink ?? (blinkAt(t, 17) * .9) } }; // Fable [8]: bir diz bükük, el örtüde kıpırdar, göz açık (yaşıyor)
    const toLoc = w => rot(sub(w, [px, py]), PI / 2);
    // kol: omuzdan örtünün üstüne uzanır, el kalçanın üstünde örtüde durur (göğüste değil: ölü pozu ya da dua eli okunmasın)
    ctx.save(); ctx.translate(px, py); ctx.rotate(-PI / 2); const { J, M } = joints(ctx, f); ctx.restore();
    const W = q => jointPt(ctx, M, q), sh = W(J.shoulder), hip = W(J.hip), kn = W(J.LN.knee), an = W(J.LN.ank), el = W(J.AN.elb), wr = W(J.AN.wr), nk = W(J.neckT);
    // yastık: şilteden başın altına yükselen kama (baş havada kalmasın)
    ctx.save(); ctx.fillStyle = '#EAD9B8'; ctx.strokeStyle = SEP; ctx.lineWidth = 2.2; ctx.beginPath();
    ctx.moveTo(sh[0] + 4 * s, bt); ctx.quadraticCurveTo(sh[0] - 2 * s, sh[1] + 4 * s, nk[0] - 2 * s, nk[1] + 3.2 * s); ctx.quadraticCurveTo(nk[0] - 9 * s, nk[1] + 1.5 * s, nk[0] - 13 * s, nk[1] + 5 * s);
    ctx.quadraticCurveTo(nk[0] - 15 * s, bt - 4 * s, nk[0] - 12 * s, bt); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.restore();
    ctx.save(); ctx.translate(px, py); ctx.rotate(-PI / 2); figure(ctx, f); ctx.restore();
    // örtü: koltuk altından ayak ucuna; ayaklar örtüyü kaldırır; yatağın yanından sarkar
    const ch = lerp2(sh, hip, .22);
    const top = [add(ch, [0, -8.6 * s]), add(lerp2(ch, hip, .5), [0, -8.4 * s]), add(hip, [0, -7.6 * s]), add(kn, [0, -5.2 * s]), add(an, [-2 * s, -5.6 * s]), add(an, [2 * s, -9.5 * s]), add(an, [7 * s, -8 * s]), add(an, [9.5 * s, -2.5 * s])];
    ctx.save(); ctx.beginPath(); ctx.moveTo(ch[0] - 1.5 * s, bt + 2); ctx.lineTo(...top[0]); spline(ctx, top, false, .8); ctx.lineTo(an[0] + 10.5 * s, bt + 70); ctx.quadraticCurveTo(lerp(ch[0], an[0], .5), bt + 86, ch[0] - 2 * s, bt + 62); ctx.closePath();
    ctx.fillStyle = o.coverCol || '#A2522E'; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 2.6; ctx.stroke();
    ctx.clip(); ctx.strokeStyle = 'rgba(239,221,190,.45)'; ctx.lineWidth = 3; // kıvrımlar (kazıma)
    for (let i = 0; i < 6; i++) { const u = (i + .5) / 6, a = lerp2(top[1], top[4], u); ctx.beginPath(); ctx.moveTo(a[0], a[1] + 10); ctx.quadraticCurveTo(a[0] + 18, a[1] + 50, a[0] - 6, bt + 70); ctx.stroke(); }
    ctx.restore();
    // örtünün üst kenarı: krem şerit (renkli yün örtü; kefen bezi değil)
    ctx.save(); ctx.strokeStyle = '#E8D3AE'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(top[0][0] + 3, top[0][1] + 3); ctx.lineTo(ch[0] - 1.2 * s, bt - 2); ctx.stroke(); ctx.restore();
    // kol örtünün üstünde: figürün kolu ikinci kez, yalnız kol bölgesinde
    ctx.save(); const Tm = ctx.getTransform(), lx = layer('s3arm'); lx.setTransform(Tm);
    lx.save(); lx.translate(px, py); lx.rotate(-PI / 2); figure(lx, { ...f, idle: 0, still: true, p: { ...f.p, blink: 0 } }); lx.restore();
    lx.globalCompositeOperation = 'destination-in'; lx.lineCap = 'round'; lx.lineWidth = 8.5 * s; lx.beginPath(); lx.moveTo(...lerp2(sh, el, .45)); lx.lineTo(...el); lx.lineTo(...add(wr, sub(wr, el).map(v => v * .6))); lx.stroke();
    lx.globalCompositeOperation = 'source-over'; ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(LY.s3arm, 0, 0); ctx.restore();
    if (o.lamp !== false) { const lt = [bx1 + 150, fl - 6]; stool(ctx, lt[0], fl, 120, 120); clayLamp(ctx, lt[0] - 14, fl - 132, 2.0, t, { flick: o.flick || 0 }); ctx.save(); ctx.fillStyle = SK.clayD; ctx.beginPath(); ctx.ellipse(lt[0] + 40, fl - 130, 20, 9, 0, 0, PI); ctx.fill(); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.stroke(); ctx.beginPath(); ctx.moveTo(lt[0] + 20, fl - 130); ctx.lineTo(lt[0] + 60, fl - 130); ctx.stroke(); ctx.restore(); } // sehpada kandil ve kâse
    return { head: W(J.neckT), sh, an };
  };

  // ── P055 · orta · G02 · Kelsos (adsız siluet yazıcı) yazar; bacak sahnesi onun rulosundan çıkar (efendinin elleri)
  //   G02@Kelsos: yazıcı belirir · G02@yarım: rulo uzar: aradaki yıllar (çizgiler) · ara: G02@yazıyor kalem yazar
  plan('P055', (ctx, st) => {
    const t = st.t, tK = PE('P055', 0), tY = PE('P055', 1), tW = Wd('G02', 'yazıyor'), u = E.sine(st.p);
    baseView(ctx); camAt(ctx, lerp(940, 1000, u), lerp(560, 540, u), lerp(1.0, 1.04, u));
    epkGlaze(ctx, { x: 1200, y: 420, r: 1400 }); wallBand(ctx, 130); epkFloor(ctx, 920);
    // rulo: yazıcının kucağından sağa; 'yarım'da sağa doğru uzar, üstünde yılların çentikleri belirir
    const ext = ramp(t, tY - .2, tY + 1.6, E.io2), x0 = 560, x1 = lerp(1080, 1860, ext), ry = 724, rh = 92;
    // alçak sıra: rulonun açılan kısmı üstünde yatar
    ctx.fillStyle = SK.clay; ctx.fillRect(640, ry + rh + 4, 1260, 16); ctx.strokeStyle = INK; ctx.lineWidth = 2; ctx.strokeRect(640, ry + rh + 4, 1260, 16); ctx.fillStyle = SK.clayD; for (const lx of [670, 1250, 1850]) ctx.fillRect(lx, ry + rh + 20, 14, 920 - ry - rh - 20);
    // bacak sahnesi rulodan yükselen pano olarak (P054'ün sayfası); 'yarım'da rulo uzarken sağa, yılların ucuna taşınır
    const pw = 560, ph = 330, pxl = lerp(700, x1 - pw - 30, ext), pyl = 250;
    ctx.save(); ctx.fillStyle = 'rgba(241,228,198,.9)'; ctx.beginPath(); ctx.moveTo(pxl + 40, ry); ctx.lineTo(pxl + pw - 40, ry); ctx.lineTo(pxl + pw, pyl + ph); ctx.lineTo(pxl, pyl + ph); ctx.closePath(); ctx.globalAlpha = .55; ctx.fill(); ctx.restore();
    S3.panel(ctx, pxl, pyl, pw, ph, 780, 760, 2.0, c => S3.kancaWorld(c, st.t, .35, { still: true, lamp: false }), { dim: .12 });
    S3.scroll(ctx, x0, x1, ry, rh, { noLeft: true });
    S3.rows(ctx, x0 + 40, ry + 24, Math.min(x1 - x0 - 80, 420), 3, 24, 55, { p: .6 + .4 * ramp(t, tW - .2, Se('G02'), E.lin), k: .8, lw: 2.4 });
    // yıllar: rulonun alt kenarında kısa çentikler (dikey; rulo kenarını aşmaz)
    const nT = Math.floor(ext * 50);
    ctx.save(); ctx.strokeStyle = 'rgba(74,48,32,.75)'; ctx.lineWidth = 2;
    for (let i = 0; i < nT; i++) { const xx = 1100 + i * ((1820 - 1100) / 50); if (xx > x1 - 20) break; ctx.beginPath(); ctx.moveTo(xx, ry + rh - 8); ctx.lineTo(xx, ry + rh - (i % 10 === 0 ? 34 : 18)); ctx.stroke(); }
    ctx.restore();
    // yazıcı: adsız koyu siluet (yüz ayrıntısı yok), soldaki tabureye oturmuş, rulo kucağında; 'Kelsos'ta belirir
    const sE = 6.4, ex = 440, fl = 920, ey = fl - 27 * sE, wob = t > tW - .3 && t < Se('G02') + .4 ? Math.sin(t * 11) * 5 : Math.sin(t * 2) * 1.5;
    const fW = { x: ex, y: ey, s: sE, dir: 1, sty: STY_EPK, lk: { ...LK_EFE, smooth: true }, seed: 31, idle: .5,
      p: { torso: .36, neck: .2, head: .3, hipN: 1.5, knN: 1.5, hipF: 1.45, knF: 1.5, ankN: 0, ankF: 0, handN: 'fist', handF: 'flat', mouthFlat: true },
      ik: { fN: [ex + 26 * sE, fl - 3, 0], fF: [ex + 25 * sE, fl - 3, 0], hN: [x0 + 36 + wob, ry + 22 + wob * .4], hF: [x0 + 4, ry + 70] } };
    S3.reveal(ctx, ramp(t, tK - .25, tK + .7, E.lin), c => {
      stool(c, ex - 10, fl, 150, 27 * sE - 10, 'rgba(58,34,22,.9)', 'rgba(58,34,22,.9)');
      shadedFigure(c, fW, { tint: 'rgba(58,34,22,1)', a: .92 });
      // kalem
      const h = fW.ik.hN; c.save(); c.strokeStyle = '#3A2216'; c.lineWidth = 5; c.lineCap = 'round'; c.beginPath(); c.moveTo(h[0] + 6, h[1] - 30); c.lineTo(h[0] + 22, h[1] + 4); c.stroke(); c.restore();
    }, { seed: 5 });
  }, { mb: 4 });

  // ── P056 · ayrıntı · G03 · Kelsos'un rulosu ufalanır; satırlar başka bir kitaba geçer (kodeks, süssüz). Yalnız 013–014. satırın karşılığı: iki satır.
  //   G03@kayboldu: rulo toza döner · G03@kaldı: iki satır yeni sayfada kalır · ara: G03@satırlar iki satır kalkar, G03@yazarın kodeks belirir
  plan('P056', (ctx, st) => {
    const t = st.t, tKa = PE('P056', 0), tKl = PE('P056', 1), tSa = Wd('G03', 'satırlar'), tYz = Wd('G03', 'alıntılayan');
    const pan = ramp(t, tSa, tKl - .2, E.io2), u = E.sine(st.p);
    baseView(ctx); camAt(ctx, lerp(760, 1300, pan), lerp(520, 540, pan), lerp(1.22, 1.28, u));
    epkGlaze(ctx, { x: 1100, y: 500, r: 1300 });
    // masa yüzeyi (düz koyu kil, kenar çizgisi); kodeks ve rulo üstünde
    ctx.fillStyle = '#B98C62'; ctx.fillRect(-400, 770, 2800, 600); ctx.strokeStyle = SK.dil; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-400, 770); ctx.lineTo(2400, 770); ctx.stroke();
    const ry = 390, rh = 230, x0 = 180, x1 = 1060, crumble = ramp(t, tKa - .1, tKa + 1.4, E.lin);
    const lines = [2, 3], RL = 42;
    // rulo + satırlar (2 ve 3 hariç): 'kayboldu'da gürültü eşiğiyle toza döner
    S3.reveal(ctx, 1 - crumble, c => { S3.scroll(c, x0, x1, ry, rh); S3.rows(c, x0 + 50, ry + 34, x1 - x0 - 100, 5, RL, 56, { skip: lines, lastShort: true }); }, { seed: 11, soft: .04 });
    S3.dust(ctx, t, tKa - .05, x0, x1, ry, ry + rh, 220, 21);
    // iki satır: önce rulo üstünde, 'satırlar'da kalkar, kodeksin sağ sayfasına uçar, 'kaldı'da yerine oturur
    const cx = 1420, cy = 540, cw = 860, chh = 520, fly = ramp(t, tSa - .1, tKl - .1, E.io3);
    const cxA = ramp(t, tYz - .3, tYz + .6, E.lin);
    S3.reveal(ctx, cxA, c => S3.codex(c, cx, cy, cw, chh, 1, { right: (g, x, y, w, h) => S3.rows(g, x + 40, y + 56, w - 80, 1, 40, 81, { a: .0 }) }), { seed: 23 });
    const set = ramp(t, tKl - .25, tKl + .35, E.out3);
    lines.forEach((li, j) => {
      const a = [x0 + 50, ry + 34 + li * RL], b = [cx + 44, cy - chh / 2 + 110 + j * 50], p = lerp2(a, b, fly), lift = Math.sin(fly * PI) * -90;
      ctx.save(); ctx.translate(p[0], p[1] + lift); const k = lerp(1, (cw / 2 - 90) / ((x1 - x0 - 100) * .88), fly); ctx.scale(k, k);
      if (set > 0) { ctx.fillStyle = `rgba(226,176,79,${(.28 * set).toFixed(3)})`; ctx.fillRect(-8, -16, (x1 - x0 - 100) * .95, 30); }
      S3.rows(ctx, 0, 0, (x1 - x0 - 100) * .88, 1, RL, 90 + li, { lastShort: false, col: mixCol(SEP, '#2A140A', set), lw: 3 + set });
      ctx.restore();
    });
  }, { mb: 4 });

  // ── P057 · yakın · G04 · Satırda boşluk: efendinin adının yeri boş; yalnız 'efendisi'
  //   G04@adı: boşluk parlar · G04@efendisi: kelime kalır (satırın geri kalanı silinir)
  S3.lineClose = (ctx, t, o) => { // kodeks sayfası yakın: tek satır, boş ad yeri, 'EFENDİSİ'
    ctx.fillStyle = PAGE; ctx.fillRect(-400, -400, 2800, 2000);
    const g = ctx.createLinearGradient(0, 0, 0, 1080); g.addColorStop(0, 'rgba(160,120,80,.18)'); g.addColorStop(.5, 'rgba(160,120,80,0)'); g.addColorStop(1, 'rgba(160,120,80,.22)'); ctx.fillStyle = g; ctx.fillRect(-400, -400, 2800, 2000);
    S3.rows(ctx, 140, 300, 1640, 1, 0, 71, { a: .35, k: 1.6, lw: 4, lastShort: false });
    S3.rows(ctx, 140, 780, 1640, 1, 0, 72, { a: .35, k: 1.6, lw: 4, lastShort: false });
    // satır: [yazı] [boş ad yeri] EFENDİSİ [yazı]
    const y = 540, slot = [470, 820];
    ctx.save(); ctx.globalAlpha *= o.rest ?? 1; S3.rows(ctx, 120, y, 260, 1, 0, 73, { k: 1.8, lw: 5, lastShort: false }); S3.rows(ctx, 1560, y, 270, 1, 0, 74, { k: 1.8, lw: 5, lastShort: false }); ctx.restore();
    const gl = o.glow || 0;
    if (gl > 0) { ctx.save(); ctx.globalAlpha = gl; glow(ctx, (slot[0] + slot[1]) / 2, y, 300, 'rgba(255,200,110,.5)'); ctx.restore(); }
    ctx.save(); ctx.setLineDash([16, 14]); ctx.strokeStyle = mixCol('rgba(74,48,32,.55)', 'rgba(190,120,40,.95)', gl); ctx.lineWidth = 3 + 2 * gl; ctx.strokeRect(slot[0], y - 58, slot[1] - slot[0], 116); ctx.restore();
    txtDipinto(ctx, 'EFENDİSİ', 870, y + 6, 104, 1, { align: 'left', col: mixCol(SEP, '#8E2A16', o.word || 0), w: 700, ls: 10 });
    return { slot, y };
  };
  plan('P057', (ctx, st) => {
    const t = st.t, tAd = PE('P057', 0), tEf = PE('P057', 1), u = E.sine(st.p);
    const gl = ramp(t, tAd - .1, tAd + .35, E.out3) * (1 - .55 * ramp(t, tEf, tEf + .8, E.io2)) * (.85 + .15 * Math.sin(t * 6));
    baseView(ctx); camAt(ctx, lerp(820, 980, u), 540, lerp(1.05, 1.16, u));
    const rest = 1 - ramp(t, tEf - .1, tEf + .9, E.io2), word = ramp(t, tEf - .1, tEf + .5, E.io2);
    S3.lineClose(ctx, t, { glow: gl, rest: 1, word });
    // satırın geri kalanı silinir: aynı sayfa satırsız olarak gürültü eşiğiyle üste gelir (saydam karışma değil)
    if (rest < 1) S3.reveal(ctx, 1 - rest, c => S3.lineClose(c, t, { glow: gl, rest: 0, word }), { seed: 31 });
  }, { mb: 4 });

  // ── P058 · orta · G05 · İkinci anlatı: genç, zayıf Epiktetos değnekle yürür (efendi yok)
  //   G05@yorumcu: sayfa (çevrilir) · G05@topal: topal yürüyüş · G05@nedenini: figür durur, başını bacağına eğer · ara: G05@Epiktetos'un figür belirir
  plan('P058', (ctx, st) => {
    const t = st.t, tYo = PE('P058', 0), tTo = PE('P058', 1), tNe = PE('P058', 2), tEp = Wd('G05', 'epiktetosun'), u = E.sine(st.p);
    baseView(ctx); camAt(ctx, lerp(900, 1010, u), lerp(540, 520, u), lerp(1.0, 1.05, u));
    epkGlaze(ctx, { x: 1200, y: 460, r: 1400 }); wallBand(ctx, 140); epkFloor(ctx, 900);
    // şerh sayfası (süssüz kodeks), sol üstte: 'yorumcu'da sayfa çevrilir
    const turn = ramp(t, tYo - .2, tYo + .7, E.io2), cx = 330, cy = 400;
    S3.reveal(ctx, ramp(t, st.at, st.at + .7, E.lin), c => {
      c.fillStyle = SK.clay; c.fillRect(cx - 260, cy + 168, 520, 18); c.strokeStyle = INK; c.lineWidth = 2; c.strokeRect(cx - 260, cy + 168, 520, 18); c.fillStyle = SK.clayD; for (const k of [-1, 1]) { c.beginPath(); c.moveTo(cx + k * 200, cy + 186); c.lineTo(cx + k * 200, cy + 230); c.lineTo(cx + k * 230, cy + 186); c.fill(); } // raf
      S3.codex(c, cx, cy, 440, 300, 1, { right: (g, x, y, w, h) => S3.rows(g, x + 18, y + 30, w - 36, 7, 32, 101 + (turn > .5 ? 7 : 0), { k: .55, lw: 2 }),
        left: (g, x, y, w, h) => S3.rows(g, x + 18, y + 30, w - 36, 7, 32, 99, { k: .55, lw: 2 }) });
      if (turn > 0 && turn < 1) { const c2 = Math.cos(PI * turn), pw = 220 * Math.abs(c2); c.fillStyle = PAGE; c.strokeStyle = 'rgba(74,48,32,.6)'; c.lineWidth = 1.6;
        if (turn < .5) { c.fillRect(cx, cy - 150, pw, 300); c.strokeRect(cx, cy - 150, pw, 300); } else { c.fillRect(cx - pw, cy - 150, pw, 300); c.strokeRect(cx - pw, cy - 150, pw, 300); } }
    }, { seed: 41 });
    // genç Epiktetos: 'Epiktetos'un'da belirir, 'topal'da yürür, 'nedenini'de durur ve başını eğer
    const look = ramp(t, tNe - .1, tNe + .8, E.io2);
    S3.reveal(ctx, ramp(t, tEp - .3, tEp + .6, E.lin), c => S3.limp(c, t, { x0: 820, fl: 900, s: 6.2, dir: 1, t0: tTo - .15, t1: tNe + .25, rate: 1.6, look, seed: 9 }), { seed: 43 });
  }, { mb: 4 });

  // ── P059 · ayrıntı · G06 · Bizans sözlüğünün sayfası ve ostrakon ΥΠΟ ΡΕΥΜΑΤΟΣ (kapak B; bu planda pişmiş toprak renginde, koyu kazıma)
  //   G06@sözlüğü: sayfa (kodeks) açılır · G06@hastalık: ostrakon belirir (düşer, oturur)
  plan('P059', (ctx, st) => {
    const t = st.t, tSz = PE('P059', 0), tHa = PE('P059', 1), u = E.sine(st.p);
    baseView(ctx); camAt(ctx, lerp(960, 990, u), lerp(560, 540, u), lerp(1.08, 1.16, u));
    epkGlaze(ctx, { x: 960, y: 420, r: 1300 });
    ctx.fillStyle = '#B98C62'; ctx.fillRect(-400, 860, 2800, 600); ctx.strokeStyle = SK.dil; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-400, 860); ctx.lineTo(2400, 860); ctx.stroke();
    // Fable: kapalı cilt ≤ 0,5 sn; 'Öteki'de açılır, 'sekiz' ve 'yıl'da sayfalar çevrilir (yüzyıllar), 'sözlüğü'nde durur ve bir madde satırı vurgulanır
    const open = ramp(t, st.at - .1, st.at + .45, E.io2), tSe = Wd('G06', 'sekiz'), tYi = Wd('G06', 'yıl');
    const twoCol = (g, x, y, w, h) => { S3.rows(g, x + 26, y + 40, w / 2 - 44, 12, 34, 120 + (x | 0) % 7, { k: .6, lw: 2.2 }); S3.rows(g, x + w / 2 + 10, y + 40, w / 2 - 40, 12, 34, 131 + (x | 0) % 5, { k: .6, lw: 2.2 }); };
    S3.codex(ctx, 960, 520, 1100, 560, open, { cover: '#5E301C', right: twoCol, left: twoCol });
    for (const [t0, d] of [[tSe - .1, .55], [tYi - .1, .55], [tSz - .5, .6]]) { const fu = ramp(t, t0, t0 + d, E.io2); if (fu <= 0 || fu >= 1) continue;
      const pw = 550 * Math.abs(Math.cos(PI * fu)); ctx.fillStyle = '#F1E4C6'; ctx.strokeStyle = 'rgba(74,48,32,.6)'; ctx.lineWidth = 1.6;
      if (fu < .5) { ctx.fillRect(960, 250, pw, 540); ctx.strokeRect(960, 250, pw, 540); } else { ctx.fillRect(960 - pw, 250, pw, 540); ctx.strokeRect(960 - pw, 250, pw, 540); } }
    const lem = ramp(t, tSz, tSz + .5, E.out3); if (lem > 0) { ctx.fillStyle = `rgba(226,176,79,${(.3 * lem).toFixed(3)})`; ctx.fillRect(990, 384, 500 * lem, 30); }
    // ostrakon: 'hastalık'ta yukarıdan sayfanın üstüne düşer ve oturur
    const fall = ramp(t, tHa - .35, tHa + .15, E.in2), bounce = settle(t, tHa + .15, 1, 2.2, 6);
    if (t > tHa - .35) S3.ostrakon(ctx, 1080, lerp(-200, 560, fall) - bounce * 14, -.1 + .05 * bounce, .62, ramp(t, tHa + .1, tHa + 1.6, E.lin));
  }, { mb: 4, over: (ctx, st) => { // Fable: Yunancanın Türkçe karşılığı, ostrakonun altında (y ≤ 880), oturduktan sonra planın sonuna dek (≤ 3,3 sn)
    const tHa = PE('P059', 1), a = clamp((st.t - tHa - .3) / .4);
    if (a > 0) txt(ctx, '“bir akıntı (hastalık) yüzünden”', 1090, 812, { font: FONT.alinti(58), px: 58, a, panel: .6, col: YAZI.krem });
  } });

  // ── P060 · geniş · G07 · Üçüncü anlatı: hasta yatağında genç (örtü göğüste, yüz açık), yanında kandil
  //   G07@işkence: solda bacak sahnesi silinir · G07@yatağı: yatak belirir · ara: G07@bambaşka kamera sağa kayar
  plan('P060', (ctx, st) => {
    const t = st.t, tIs = PE('P060', 0), tYa = PE('P060', 1), tBa = Wd('G07', 'bambaşka'), u = E.sine(st.p), pan = ramp(t, tBa - .2, tYa + .4, E.io2);
    baseView(ctx); camAt(ctx, lerp(900, 1180, pan), lerp(560, 580, u), lerp(.96, 1.0, u));
    epkGlaze(ctx, { x: 1100, y: 460, r: 1500 }); wallBand(ctx, 140); epkFloor(ctx, 900);
    // solda duvarda bacak sahnesi (pano); 'işkence'de silinir
    const gone = ramp(t, tIs - .1, tIs + 1.0, E.lin);
    S3.reveal(ctx, 1 - gone, c => S3.panel(c, 60, 230, 560, 520, 760, 720, 1.9, g => S3.kancaWorld(g, t, .4, { still: true, lamp: false })), { seed: 51 });
    S3.dust(ctx, t, tIs - .05, 80, 600, 250, 730, 160, 61);
    // sağda: hasta yatağı 'yatağı'nda belirir
    S3.reveal(ctx, ramp(t, tYa - .35, tYa + .6, E.lin), c => { c.save(); c.translate(120, 0); S3.bedWorld(c, t, { ground: false, s: 7.2 }); c.restore(); }, { seed: 53 });
  }, { mb: 4 });

  // ── üç anlatı panoları (P061, P068, P073 kullanır): 0 efendinin elleri, 1 topal yürüyüş, 2 hasta yatağı ──
  S3.tri = (ctx, t, k, x, y, w, h, o = {}) => {
    if (k === 0) S3.panel(ctx, x, y, w, h, o.f0 ? o.f0[0] : 720, o.f0 ? o.f0[1] : 700, o.z0 || 2.1, c => { const R = S3.kancaWorld(c, t, .42, { still: true, lamp: false }); if (o.ring) S3.ringGlow(c, R, o.ring, t); }, o);
    else if (k === 1) { const q = S3.limpState(t, { rate: 1.1, free: true }), x0 = 0, cx = x0 + q * 69 + 70; // kamera yürüyeni izler (adım 11,5 × s=6)
      S3.panel(ctx, x, y, w, h, cx, 640, o.z1 || 1.55, c => { epkGlaze(c, { x: cx, y: 460, r: 1300 }); wallBand(c, 150); epkFloor(c, 900);
        S3.limp(c, t, { x0, fl: 900, s: 6, dir: 1, rate: 1.1, free: true, seed: 9 }); }, o); }
    else S3.panel(ctx, x, y, w, h, 1140, 640, o.z2 || 1.5, c => S3.bedWorld(c, t, { s: 7.2 }), o);
  };

  // ── P061 · orta · G08 · Üç anlatı yan yana: efendinin elleri / topal yürüyüş / hasta yatağı
  //   G08@Kelsos: sol parlar · G08@hastalığa: sağ parlar (sol geri söner) · ara: G08@ikiye panolar ayrılır (aralık açılır)
  plan('P061', (ctx, st) => {
    const t = st.t, tKe = PE('P061', 0), tHa = PE('P061', 1), tIk = Wd('G08', 'ikiye'), u = E.sine(st.p);
    baseView(ctx); camAt(ctx, 960, 540, lerp(1.0, 1.035, u));
    epkGlaze(ctx, { x: 960, y: 480, r: 1400 }); wallBand(ctx, 110); epkFloor(ctx, 960);
    const sp = 28 * ramp(t, tIk - .2, tIk + .6, E.io2), L = ramp(t, tKe - .1, tKe + .4, E.out3) * (1 - ramp(t, tHa - .1, tHa + .5, E.io2)), R = ramp(t, tHa - .1, tHa + .4, E.out3);
    const W0 = 540, H0 = 600, y0 = 250, xs = [150 - sp, 690, 1230 + sp];
    S3.tri(ctx, t, 0, xs[0], y0, W0, H0, { dim: .42 * (1 - L) });
    S3.tri(ctx, t, 1, xs[1], y0, W0, H0, { dim: .42 });
    S3.tri(ctx, t, 2, xs[2], y0, W0, H0, { dim: .42 * (1 - R) });
    for (const [a, xx] of [[L, xs[0]], [R, xs[2]]]) if (a > 0) { ctx.save(); ctx.strokeStyle = `rgba(226,176,79,${a.toFixed(3)})`; ctx.lineWidth = 7; ctx.strokeRect(xx - 6, y0 - 6, W0 + 12, H0 + 12); ctx.restore(); }
  }, { mb: 4 });

  // ── P062 · yakın · G09 · Tek satır (Kelsos) ve boş ad yeri; yanında Epaphroditos'un silueti soluklaşır
  //   G09@tek: satırın altı çizilir · G09@Epaphroditos: boş yerden siluete giden ince bağ kopar, siluet soluklaşır
  plan('P062', (ctx, st) => {
    const t = st.t, tTe = PE('P062', 0), tEp = PE('P062', 1), tKs = Wd('G09', 'kelsos'), u = E.sine(st.p);
    baseView(ctx); camAt(ctx, lerp(940, 990, u), lerp(540, 530, u), lerp(1.0, 1.06, u));
    // satır solda (sayfa yakın), ölçek .64
    const LX = 30, LY = 190, LK = .64, Wp = q => [LX + LK * q[0], LY + LK * q[1]];
    ctx.fillStyle = PAGE; ctx.fillRect(-400, -400, 2800, 2000);
    ctx.save(); ctx.translate(LX, LY); ctx.scale(LK, LK);
    const { slot, y } = S3.lineClose(ctx, t, { glow: .35 + .4 * ramp(t, tKs - .1, tKs + .4, E.out3) * (1 - ramp(t, tKs + 1, tKs + 1.8, E.io2)), rest: 1, word: 1 });
    // 'tek'te satırın altı çizilir (mürekkep)
    const ul = ramp(t, tTe - .1, tTe + .7, E.io2); if (ul > 0) { ctx.strokeStyle = '#4A3020'; ctx.lineWidth = 7; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(120, y + 80); for (let x = 120; x <= lerp(120, 1830, ul); x += 20) ctx.lineTo(x, y + 80 + Math.sin(x * .03) * 3); ctx.stroke(); }
    ctx.restore();
    // sağda fresk parçası: Epaphroditos'un koyu silueti (Seneca freski dili); 'Epaphroditos'ta bağ kopar, siluet soluklaşır
    const fx = 1290, fy = 170, fw = 500, fh = 690, fade = ramp(t, tEp - .1, tEp + 2.2, E.io2);
    ctx.save(); ctx.beginPath(); ctx.rect(fx, fy, fw, fh); ctx.clip(); ctx.fillStyle = FR.red; ctx.fillRect(fx, fy, fw, fh); ctx.fillStyle = FR.ochre; ctx.fillRect(fx, fy + fh - 110, fw, 110);
    ctx.strokeStyle = FR.cream; ctx.lineWidth = 6; ctx.strokeRect(fx + 26, fy + 26, fw - 52, fh - 160);
    figure(ctx, { x: fx + 250, y: fy + fh - 110 - 41 * 6.6, s: 6.6, dir: -1, sty: STY_FR, lk: LK_EPA, seed: 13, idle: .5, alpha: 1 - .88 * fade, p: { shN: .12, elN: .35, shF: -.08, elF: .3, handN: 'flat', handF: 'flat', mouthFlat: true, hipN: .05, hipF: -.05 } });
    ctx.restore(); ctx.save(); ctx.strokeStyle = INK; ctx.lineWidth = 4; ctx.strokeRect(fx, fy, fw, fh); ctx.restore();
    // bağ: boş ad yerinden siluete noktalı ince çizgi; 'Epaphroditos'ta ortadan kopar, iki ucu geri çekilir
    const br = ramp(t, tEp - .05, tEp + .8, E.out3), a = Wp([(slot[0] + slot[1]) / 2, y - 62]), b = [fx + 190, fy + 150], m = lerp2(a, b, .5);
    ctx.save(); ctx.setLineDash([10, 12]); ctx.strokeStyle = 'rgba(142,42,22,.85)'; ctx.lineWidth = 4; ctx.beginPath();
    const arc = (p0, p1, up) => { ctx.moveTo(...p0); ctx.quadraticCurveTo(lerp(p0[0], p1[0], .5), Math.min(p0[1], p1[1]) - up, ...p1); };
    if (br <= 0) arc(a, b, 120); else { arc(a, lerp2(a, m, 1 - .75 * br), 60); arc(lerp2(b, m, 1 - .75 * br), b, 30); }
    ctx.globalAlpha = 1 - .6 * br; ctx.stroke(); ctx.restore();
  }, { mb: 4 });
})();
