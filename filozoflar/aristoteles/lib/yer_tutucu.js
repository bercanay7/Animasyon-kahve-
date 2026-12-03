// Animatik yer tutucusu: henüz çizilmemiş plan için set renginde basit vazo zemini (yavaş yaklaşır) + plan kartı (kimlik, ölçek, set, 'ne', eylemler).
// ORTAK DOSYA (başkan). Aristoteles: zemin motifleri setlere göre yeniden yazıldı (açık zemin). Set dosyaları yer tutucuyu şöyle kaydeder:  plan('P035', yt('P035'), { over: ytYazi('P035') });
// Gerçek çizim gelince yt(...) ve ytYazi(...) yerine planın kendi çizimi ve yazısı konur.
// Eylem anlarında (planlar.json 'eylem') küçük bir kil halka çakar: animatikte "sözcüğe bağlı eylem" görünsün.
'use strict';
// Aristoteles: bütün setler açık zeminde (seri kararı); LEKYTHOS ve SON'un sol yarısı beyaz zemin. Motifler lib/ari.js ilkelleriyle, kaba.
function ytBeyaz(id) { const p = PL(id); return p.set === 'LEKYTHOS' || /beyaz zemin/i.test(p.ne || ''); }
// zemin motifi (sahne koordinatı); t film zamanı
function ytZemin(ctx, id, t) {
  const p = PL(id), set = p.set, sd = parseInt(id.slice(1), 10) || 1;
  if (ytBeyaz(id)) whiteGround(ctx); else lightGround(ctx, { x: 960, y: 460, r: 1300 });
  if (set === 'LYKEION' || set === 'ROMA') { skyLight(ctx, 760); stoa(ctx, -200, 2200, 820, 520, 70, 10); ctx.fillStyle = '#D6B286'; ctx.fillRect(-400, 843, 2800, 600); }
  else if (set === 'ATINA' || set === 'KACIS') { skyLight(ctx, 720); acropolis(ctx, 760, 700, 1.4); ctx.fillStyle = '#D2AC80'; ctx.fillRect(-400, 700, 2800, 600);
    if (set === 'KACIS') { ctx.fillStyle = '#E2C8A0'; ctx.beginPath(); ctx.moveTo(900, 700); ctx.lineTo(1100, 700); ctx.lineTo(1500, 1100); ctx.lineTo(400, 1100); ctx.closePath(); ctx.fill(); } }
  else if (set === 'SARAY') { skyLight(ctx, 620); ctx.fillStyle = '#9DB0B0'; ctx.fillRect(-400, 620, 2800, 120); ctx.fillStyle = '#D2AC80'; ctx.fillRect(-400, 740, 2800, 600); for (let i = 0; i < 6; i++) stoaColumn(ctx, 400 + i * 220, 300, 740, 60); }
  else if (set === 'SIIR' || set === 'SON') { meander(ctx, -400, 2400, 120, 40, 'rgba(176,120,40,.75)'); meander(ctx, -400, 2400, 840, 40, 'rgba(176,120,40,.75)');
    if (set === 'SON') { ctx.save(); ctx.beginPath(); ctx.rect(-400, -400, 1360, 2000); ctx.clip(); whiteGround(ctx); ctx.restore(); } }
  else if (set === 'EL' || set === 'POLITIKA' || set === 'DERLEYICI') { ctx.save(); ctx.translate(560, 420); ctx.fillStyle = SK.papyrus; ctx.strokeStyle = SK.sepia; ctx.lineWidth = 3; ctx.fillRect(0, 0, 800, 230); ctx.strokeRect(0, 0, 800, 230);
    dipinto(ctx, set === 'POLITIKA' ? 'ΠΟΛΙΤΙΚΑ' : 'ΔΙΑΘΗΚΗ', 400, 115, 60, { col: 'rgba(58,36,22,.6)', w: .1, seed: sd }); ctx.restore();
    if (set === 'DERLEYICI') { ctx.fillStyle = '#7A4A2C'; ctx.fillRect(300, 700, 1320, 40); } }
  else if (set === 'VASIYET') { meander(ctx, -400, 2400, 64, 40, 'rgba(122,58,34,.6)'); ctx.fillStyle = SK.clayD; ctx.fillRect(966, 142, 248, 570); ctx.fillStyle = '#6E331B'; ctx.fillRect(990, 170, 200, 542);
    ctx.fillStyle = SK.clayD; ctx.fillRect(90, 927, 1440, 36); }
  else if (set === 'LEKYTHOS') { ctx.save(); ctx.strokeStyle = 'rgba(74,48,32,.6)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(500, 760); ctx.lineTo(1420, 760); ctx.stroke(); ctx.restore(); }
}
// yer tutucu çizimi: yavaş yaklaşma (1,00 → 1,05) + eylem çakmaları
function yt(id) {
  return (ctx, st) => {
    const ev = (PL(id).eylem || []).map(e => A(e.at));
    // ölçeğe göre kadraj (animatikte ölçek değişimi görünsün): geniş uzak, ayrıntı çok yakın, ters açı baş aşağı
    const ol = PL(id).olcek, z = { 'geniş': .78, 'orta': 1.0, 'orta-yakın': 1.3, 'yakın': 1.6, 'ayrıntı': 2.3, 'ters açı': 1.2 }[ol] || 1;
    const fy = H / 2;
    baseT(ctx); ctx.save();
    if (ol === 'ters açı') { ctx.translate(0, H); ctx.scale(1, -1); }
    slowZoom(ctx, st, W / 2, fy, z, z * 1.05);
    ytZemin(ctx, id, st.t);
    ctx.restore();
    ev.forEach((te, k) => { const u = (st.t - te) / .8; if (u < 0 || u > 1) return; // eylem çakması
      const x = 300 + ((k * 397 + parseInt(id.slice(1), 10) * 131) % 1320), y = 520 + ((k * 173) % 200);
      ctx.save(); ctx.strokeStyle = `rgba(232,160,104,${(1 - u).toFixed(3)})`; ctx.lineWidth = 6 * (1 - u) + 1; ctx.beginPath(); ctx.ellipse(x, y, 30 + 160 * u, (30 + 160 * u) * .45, 0, 0, TAU); ctx.stroke(); ctx.restore(); });
  };
}
// yer tutucu yazısı (üst katman; notext'te görünmez): kimlik, ölçek, set, çapa, 'ne', eylem sırası ve planın yazı alanı
function ytYazi(id) {
  return (ctx, st) => {
    if (NOTEXT) return;
    const p = PL(id), col = YAZI.sepya, pr = '236,226,206'; // açık zemin: sepya yazı, açık panel
    txt(ctx, `${id} · ${(p.olcek || '').toLocaleUpperCase('tr')} · ${p.set} · ${p.at}`, 120, 120, { px: 40, align: 'left', col, font: FONT.baslik(40, 700), ls: 3, panel: .6, panelRGB: pr });
    ctx.save(); ctx.font = FONT.metin(38); ctx.fillStyle = col; ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.globalAlpha = .92;
    let y = 196; for (const l of wrapLines(ctx, p.ne || '', 1660).slice(0, 5)) { ctx.fillText(l, 120, y); y += 46; }
    ctx.restore();
    // şimdiki ya da son eylem (2,4 sn görünür)
    const ev = (p.eylem || []).map(e => ({ t: A(e.at), ne: e.ne })).filter(e => st.t >= e.t && st.t < e.t + 2.4);
    if (ev.length) { const e = ev[ev.length - 1]; txt(ctx, '→ ' + e.ne, 960, 690, { px: 44, font: FONT.alinti(44), col, a: clamp((st.t - e.t) / .25) * clamp((e.t + 2.4 - st.t) / .3), panel: .7, panelRGB: pr }); }
    if (p.yazi) txt(ctx, 'yazı: ' + p.yazi.slice(0, 110), 120, 800, { px: 32, align: 'left', font: FONT.alinti(32), col, a: .75 });
  };
}
// kayıtsız kalan planlar için (set dosyalarından SONRA yüklenir: lib/eksik.js) — film her an baştan sona oynar
function ytEksikleriKaydet() {
  const done = new Set(SHOTS.map(s => s.id).filter(Boolean));
  for (const id of Object.keys(window.PLAN || {})) if (!done.has(id)) { console.log('yer tutucu (set dosyasında yok): ' + id); plan(id, yt(id), { over: ytYazi(id) }); }
}
