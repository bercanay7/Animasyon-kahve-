// Animatik yer tutucusu (Marcus; Seneca'nın Sokrates yer_tutucu.js'in fresk sürümü): henüz çizilmemiş plan için set'e göre basit fresk zemini
// (yavaş yaklaşır) + plan kartı (kimlik, ölçek, set, çapa, 'ne', eylemler). ORTAK DOSYA (başkan).
// Set dosyaları yer tutucuyu şöyle kaydeder:  plan('P035', yt('P035'), { over: ytYazi('P035') });
// Gerçek çizim gelince yt(...) ve ytYazi(...) yerine planın kendi çizimi ve yazısı konur.
// Eylem anlarında (planlar.json 'eylem') küçük bir okra halka çakar: animatikte "sözcüğe bağlı eylem" görünsün.
// Zemin parçaları yalnız MAR (lib/marcus.js) yardımcılarıyla çizilir; duvarlar set başına önbellekli (MAR.frescoWall).
'use strict';
// set → duvar modülü (pano dizisi): her set kendi ritmiyle okunsun
const YT_MOD = {
  ROMA: [['red', 560], ['vista', 160], ['red', 560], ['ochre', 220]],
  SENATO: [['ochre', 420], ['vista', 130], ['red', 300], ['vista', 130]],
  DIO: [['red', 380], ['ochre', 380], ['vista', 140]],
  ATINA: [['ochre', 360], ['vista', 120], ['ochre', 360], ['red', 240]],
  HERKUL: [['red', 470], ['vista', 130], ['ochre', 300], ['vista', 130]],
  YOLCULUK: [['green', 420], ['vista', 120], ['ochre', 300], ['vista', 120]],
};
// zemin motifi (sahne koordinatı); t film zamanı. Kapıdan gelen gerçek sahneler (MAR.sceneC1, sceneY, sceneE, sceneR) yer tutucuda da kullanılır.
function ytZemin(ctx, id, t, st) {
  const p = PL(id), set = p.set, F = MAR.FR;
  const duvar = (key, dado = 800, base = 905, top = 130, mod, phase = -60) => { MAR.frescoWall(ctx, key, { dado, base, top, phase, mod }); MAR.mosaicFloor(ctx, base, 1100, 5); };
  if (set === 'CADIR' || set === 'OLUM' || set === 'KONUSMA') MAR.cadir(ctx, t, { br: set === 'OLUM' ? .5 : 1, write: 0, lines: .6 });
  else if (set === 'DEFTER') { ctx.restore(); ctx.save(); MAR.sceneY(ctx, t, st.p, st.at); }
  else if (set === 'MANGAL' || set === 'SON') MAR.mangal(ctx, t, { heat: .6, smoke: .3, fire: set === 'SON' ? 0 : .6, char: .3 });
  else if (set === 'ORDUGAH' || set === 'ISYAN') { ctx.fillStyle = F.red; ctx.fillRect(-600, -600, 3200, 2400); MAR.campLandscape(ctx, t, { soldiers: set === 'ORDUGAH' ? MAR.campSoldiers(t) : [] }); }
  else duvar('yt_' + set, 800, 905, 130, YT_MOD[set]);
}
// yer tutucu çizimi: yavaş yaklaşma (1,00 → 1,05) + eylem çakmaları
function yt(id) {
  return (ctx, st) => {
    const ev = (PL(id).eylem || []).map(e => A(e.at));
    // ölçeğe göre kadraj (animatikte ölçek değişimi görünsün): geniş uzak, ayrıntı çok yakın, ters açı baş aşağı
    const ol = PL(id).olcek, z = { 'geniş': .9, 'orta-geniş': .95, 'orta': 1.0, 'orta-yakın': 1.3, 'yakın': 1.6, 'ayrıntı': 2.3, 'ters açı': 1.2 }[ol] || 1;
    baseT(ctx); ctx.save();
    if (PL(id).set !== 'DEFTER') { // defter kendi kamerasını kurar
      if (ol === 'ters açı') { ctx.translate(W, 0); ctx.scale(-1, 1); } // ters açı: yatay ayna (fresk dünyasında baş aşağı kadraj yok)
      slowZoom(ctx, st, W / 2, H * .55, z, z * 1.05);
    }
    ytZemin(ctx, id, st.t, st);
    ctx.restore();
    baseT(ctx);
    ev.forEach((te, k) => { const u = (st.t - te) / .8; if (u < 0 || u > 1) return; // eylem çakması
      const x = 300 + ((k * 397 + parseInt(id.slice(1), 10) * 131) % 1320), y = 520 + ((k * 173) % 200);
      ctx.save(); ctx.strokeStyle = `rgba(215,168,81,${(1 - u).toFixed(3)})`; ctx.lineWidth = 6 * (1 - u) + 1; ctx.beginPath(); ctx.ellipse(x, y, 30 + 160 * u, (30 + 160 * u) * .45, 0, 0, TAU); ctx.stroke(); ctx.restore(); });
  };
}
// yer tutucu yazısı (üst katman; notext'te görünmez): kimlik, ölçek, set, çapa, 'ne', eylem sırası ve planın yazı alanı
function ytYazi(id) {
  return (ctx, st) => {
    if (NOTEXT) return;
    const p = PL(id), col = YAZI.krem, pr = '8,4,2';
    txt(ctx, `${id} · ${(p.olcek || '').toLocaleUpperCase('tr')} · ${p.set} · ${p.at}`, 120, 120, { px: 40, align: 'left', col, font: FONT.baslik(40, 700), ls: 3, panel: .6, panelRGB: pr });
    ctx.save(); ctx.font = FONT.metin(38); const L = wrapLines(ctx, p.ne || '', 1660).slice(0, 5);
    softPanel(ctx, 960, 196 + (L.length - 1) * 23, 980, 40 + L.length * 30, .55, pr);
    ctx.fillStyle = col; ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.globalAlpha = .95;
    let y = 196; for (const l of L) { ctx.fillText(l, 120, y); y += 46; }
    ctx.restore();
    // şimdiki ya da son eylem (2,4 sn görünür)
    const ev = (p.eylem || []).map(e => ({ t: A(e.at), ne: e.ne })).filter(e => st.t >= e.t && st.t < e.t + 2.4);
    if (ev.length) { const e = ev[ev.length - 1]; txt(ctx, '→ ' + e.ne, 960, 690, { px: 44, font: FONT.alinti(44), col, a: clamp((st.t - e.t) / .25) * clamp((e.t + 2.4 - st.t) / .3), panel: .7, panelRGB: pr }); }
    if (p.yazi) txt(ctx, 'yazı: ' + p.yazi.slice(0, 110), 120, 800, { px: 32, align: 'left', font: FONT.alinti(32), col, a: .85, panel: .5, panelRGB: pr });
  };
}
// kayıtsız kalan planlar için (main.js READY'den önce çağırır) — film her an baştan sona oynar
function ytEksikleriKaydet() {
  const done = new Set(SHOTS.map(s => s.id).filter(Boolean));
  for (const id of Object.keys(window.PLAN || {})) if (!done.has(id)) { console.log('yer tutucu (set dosyasında yok): ' + id); plan(id, yt(id), { over: ytYazi(id) }); }
}
