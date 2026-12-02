// KAYNAK seti, SAHİP-2: P052. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Şerhin sayfası: süssüz kodeks (haç, süs, baş harf bezemesi yok), satırlar okunmaz.
'use strict';
(() => {
  // ── P052 · ayrıntı · F11 · Dört yüz yıl sonraki şerhin sayfası (kodeks; süssüz). F11@yorumcudan: sayfa çevrilir ──
  // ara: @dört: kamera yavaşça yaklaşır; @yorumcudan: sağ sayfa kalkar, sola döner (yatay ölçek), arkasından yeni sayfa
  plan('P052', (ctx, st) => {
    const S2E = window.S2E, t = st.t, tY = Wd('F11', 'yorumcudan'), tB = Wd('F11', 'biliyoruz');
    S2E.cam(ctx, st, [960, 540, 1.0], [960, 530, 1.08]);
    epkGlaze(ctx, { x: 960, y: 480, r: 1100 });
    ctx.fillStyle = '#B4835A'; ctx.fillRect(-300, 760, 2600, 600);
    const cx = 960, top = 230, ph = 560, pw = 520;
    // kapak (koyu deri, süssüz) sayfaların altında
    ctx.fillStyle = '#5E2C18'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 3; ctx.beginPath(); ctx.rect(cx - pw - 24, top - 16, pw * 2 + 48, ph + 34); ctx.fill(); ctx.stroke();
    const page = (x0, w, seed, a = 1) => { if (Math.abs(w) < 2) return; ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = '#EDE0C2'; ctx.strokeStyle = SK.sepia; ctx.lineWidth = 2.5;
      const xa = Math.min(x0, x0 + w), ww = Math.abs(w); ctx.beginPath(); ctx.rect(xa, top, ww, ph); ctx.fill(); ctx.stroke();
      ctx.save(); ctx.beginPath(); ctx.rect(xa, top, ww, ph); ctx.clip(); ctx.translate(x0, 0); ctx.scale(w / pw, 1);
      ctx.strokeStyle = 'rgba(74,48,32,.55)'; ctx.lineWidth = 2.6;
      for (let i = 0; i < 16; i++) { const y = top + 60 + i * 29, L = (pw - 120) * (.75 + .25 * hash(i * 7.7 + seed)); ctx.beginPath(); for (let q = 0; q <= 1; q += .02) ctx.lineTo(60 + q * L, y + Math.sin(q * 50 + i + seed) * 2.6 + (hash(Math.floor(q * 40) + i * 13 + seed) - .5) * 3); ctx.stroke(); }
      ctx.restore(); ctx.restore(); };
    page(cx, -pw, 3); page(cx, pw, 9);
    // çevrilen sayfa: 'yorumcudan'da sağdan sola (genişlik cos ile), arkada yeni satırlar
    const u = ramp(t, tY - .15, tY + .75, E.io2);
    if (u > 0 && u < 1) { const w = pw * Math.cos(u * PI); ctx.save(); ctx.shadowColor = 'rgba(60,30,15,.25)'; ctx.shadowBlur = 18; page(cx, w, u < .5 ? 9 : 21); ctx.restore(); }
    if (u >= 1) page(cx, -pw, 21);
    // cilt sırtı (orta çizgi)
    ctx.strokeStyle = 'rgba(74,48,32,.7)'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(cx, top); ctx.lineTo(cx, top + ph); ctx.stroke();
  }, { post: window.S2E.POST });
})();
