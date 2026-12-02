// KAYNAK seti, SAHİP-2: P052. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Fable düzeltmesi (izleyici sentezi D3): tam ekran sayfa yerine P051'in odası yakın planda sürer,
// şerhin sayfası sol üstte küçük bir pano olarak açılır (süssüz kodeks: haç, süs, baş harf bezemesi yok; satırlar okunmaz).
'use strict';
(() => {
  // ── P052 · (yakın + pano) · F11 · Dört yüz yıl sonraki şerhin sayfası. F11@dört: pano açılır; F11@yorumcudan: sayfa çevrilir ──
  plan('P052', (ctx, st) => {
    const S2E = window.S2E, t = st.t, tD = Wd('F11', 'dört'), tY = Wd('F11', 'yorumcudan');
    ctx.save();
    S2E.ev51(ctx, st, { cam: [[560, 585, 1.9], [552, 578, 1.98]] }); // bebek Epiktetos'un kucağında, yakın plan
    ctx.restore();
    // köşe panosu (ekran koordinatı, y ≤ 880): krem çerçeve, içinde açık kodeks
    baseT(ctx);
    const op = ramp(t, tD - .2, tD + .5, E.out3), px = 110, py = 100, pw = 500, ph = 340;
    if (op <= 0) return;
    ctx.save(); ctx.translate(px + pw / 2, py + ph / 2); ctx.scale(lerp(.85, 1, op), lerp(.85, 1, op)); ctx.translate(-(px + pw / 2), -(py + ph / 2));
    ctx.globalAlpha = 1; ctx.beginPath(); ctx.rect(px, py, pw, ph * op); ctx.clip();
    ctx.fillStyle = '#E8D2AE'; ctx.fillRect(px, py, pw, ph); ctx.strokeStyle = SK.dil; ctx.lineWidth = 5; ctx.strokeRect(px + 3, py + 3, pw - 6, ph - 6);
    const cx = px + pw / 2, top = py + 40, h = ph - 80, w = 200;
    ctx.fillStyle = '#5E2C18'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.fillRect(cx - w - 12, top - 8, 2 * w + 24, h + 16); ctx.strokeRect(cx - w - 12, top - 8, 2 * w + 24, h + 16);
    const page = (x0, ww, seed) => { if (Math.abs(ww) < 2) return; const xa = Math.min(x0, x0 + ww), aw = Math.abs(ww);
      ctx.fillStyle = '#EDE0C2'; ctx.strokeStyle = SK.sepia; ctx.lineWidth = 1.6; ctx.fillRect(xa, top, aw, h); ctx.strokeRect(xa, top, aw, h);
      ctx.save(); ctx.beginPath(); ctx.rect(xa, top, aw, h); ctx.clip(); ctx.translate(x0, 0); ctx.scale(ww / w, 1); ctx.strokeStyle = 'rgba(74,48,32,.55)'; ctx.lineWidth = 2;
      for (let i = 0; i < 10; i++) { const y = top + 26 + i * 24, L = (w - 50) * (.75 + .25 * hash(i * 7.7 + seed)); ctx.beginPath(); for (let q = 0; q <= 1; q += .04) ctx.lineTo(24 + q * L, y + Math.sin(q * 30 + i + seed) * 2); ctx.stroke(); }
      ctx.restore(); };
    page(cx, -w, 3); page(cx, w, 9);
    const u = ramp(t, tY - .15, tY + .75, E.io2);
    if (u > 0 && u < 1) page(cx, w * Math.cos(u * PI), u < .5 ? 9 : 21);
    if (u >= 1) page(cx, -w, 21);
    ctx.strokeStyle = 'rgba(74,48,32,.7)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(cx, top); ctx.lineTo(cx, top + h); ctx.stroke();
    ctx.restore();
  }, { post: window.S2E.POST });
})();
