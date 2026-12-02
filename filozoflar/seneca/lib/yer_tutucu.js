// Animatik yer tutucusu (Seneca; Sokrates yer_tutucu.js'in fresk sürümü): henüz çizilmemiş plan için set'e göre basit fresk zemini
// (yavaş yaklaşır) + plan kartı (kimlik, ölçek, set, çapa, 'ne', eylemler). ORTAK DOSYA (başkan).
// Set dosyaları yer tutucuyu şöyle kaydeder:  plan('P035', yt('P035'), { over: ytYazi('P035') });
// Gerçek çizim gelince yt(...) ve ytYazi(...) yerine planın kendi çizimi ve yazısı konur.
// Eylem anlarında (planlar.json 'eylem') küçük bir okra halka çakar: animatikte "sözcüğe bağlı eylem" görünsün.
// Zemin parçaları yalnız SEN (lib/sen.js) yardımcılarıyla çizilir; duvarlar set başına önbellekli (SEN.frescoWall).
'use strict';
// set → duvar modülü (pano dizisi): her set kendi ritmiyle okunsun
const YT_MOD = {
  SARAY: [['red', 560], ['vista', 160], ['red', 560], ['ochre', 220]],
  SERVET: [['ochre', 420], ['vista', 130], ['red', 300], ['vista', 130]],
  KITAP: [['ochre', 360], ['vista', 120], ['ochre', 360], ['red', 240]],
  BANYO: [['green', 420], ['vista', 120], ['ochre', 300], ['vista', 120]],
  TACITUS: [['red', 380], ['ochre', 380], ['vista', 140]],
  YUNAN: [['red', 470], ['vista', 130], ['ochre', 300], ['vista', 130]],
  SON: [['red', 470], ['vista', 130], ['ochre', 300], ['vista', 130]],
};
// zemin motifi (sahne koordinatı); t film zamanı
function ytZemin(ctx, id, t, st) {
  const p = PL(id), set = p.set, F = SEN.FR, sd = parseInt(id.slice(1), 10) || 1;
  // duvar: aynı anahtar = aynı önbellek; DERSLIK ve SOFRA gerçek sahnelerin duvarını (aynı anahtar ve ölçüler) kullanır
  const duvar = (key, dado = 800, base = 905, top = 130, mod, phase = -60) => { SEN.frescoWall(ctx, key, { dado, base, top, phase, mod }); SEN.mosaicFloor(ctx, base, 1100, 5); };
  if (set === 'DERSLIK') {
    duvar('K', SEN.K_DADO, SEN.K_FL, 150, undefined, -120); SEN.cathedra(ctx, 790, SEN.K_FL, 1.15);
  } else if (set === 'SOFRA') {
    duvar('D2', SEN.D_DADO, SEN.D_FL, 90, [['red', 430], ['vista', 120], ['red', 430], ['ochre', 260], ['vista', 120]], 40);
    SEN.door(ctx, 1560, 240, SEN.D_FL, 170, 0);
    SEN.couch(ctx, 1200, 1780, 760, { dx: -70, dy: -40, leg: 80, pillow: 1240, k: .85 }); SEN.roundTable(ctx, 1010, 905, 92, t); SEN.couch(ctx, 170, 930, 930, { dx: 80, dy: -50, leg: 100, pillow: 880 });
  } else if (set === 'KIREVI' || set === 'KIR') {
    ctx.fillStyle = F.red; ctx.fillRect(-600, -600, 3200, 2400);
    SEN.landscape(ctx, t, { ev: set === 'KIR' ? .2 : .5, lit: set === 'KIREVI' ? 1 : 0, birds: set === 'KIR' });
  } else if (set === 'ADA') { // sürgün adası: gök, deniz şeritleri (fırça), çıplak kaya; pano çerçevesi yok
    SEN.brushRect(ctx, -400, -400, 2800, 1000, '#BCC7C0', 701, { dens: .4 });
    SEN.brushRect(ctx, -400, 560, 2800, 700, '#6F8C8E', 702, { dens: .6 });
    ctx.strokeStyle = 'rgba(236,228,206,.55)'; ctx.lineWidth = 3; ctx.lineCap = 'round';
    for (let i = 0; i < 16; i++) { const y = 600 + i * 26, ph = t * (14 + i) + i * 90; ctx.beginPath(); for (let x = -400; x <= 2400; x += 30) ctx.lineTo(x, y + Math.sin((x + ph) * .012) * 4); ctx.stroke(); }
    ctx.fillStyle = '#7A6A52'; ctx.beginPath(); spline(ctx, [[-300, 1100], [-100, 760], [300, 690], [620, 740], [860, 860], [1000, 1100]], false, .8); ctx.lineTo(-300, 1100); ctx.fill();
  } else if (set === 'TABLET') {
    SEN.tablet(ctx, t, st.p, { reach: 0, hand: false, left: [], cam: 'kanat', z: [1.3, 1.36] });
  } else if (set === 'RAF') { // bugünün kitapçı rafı: tahta raflar, düz renkli kitap sırtları (yazı yok, telifli kapak yok)
    SEN.brushRect(ctx, -400, -400, 2800, 1900, '#5A4030', 801, { dens: .4 });
    const r = rng(sd);
    for (let k = 0; k < 4; k++) { const y = 140 + k * 230; ctx.fillStyle = '#3A2A1E'; ctx.fillRect(-400, y + 190, 2800, 22);
      for (let x = -300; x < 2300;) { const w = 26 + r() * 30, h = 130 + r() * 55; ctx.fillStyle = [F.red, F.ochre, F.green, F.cream, F.redD, F.blue][Math.floor(r() * 6)]; ctx.fillRect(x, y + 190 - h, w, h); x += w + 3; } }
  } else if (set === 'BANYO') {
    duvar('yt_BANYO', 820, 920, 110, YT_MOD.BANYO);
    SEN.brushRect(ctx, 520, 930, 900, 70, '#6F8C8E', 811, { dens: .5 }); // sıcak su havuzu (taş kenarlı)
    steam(ctx, t, 300, 1700, 200, 1000, .7, sd);
  } else if (set === 'YUNAN') { // fresk duvarında küçük çerçeveli pinaks (kırmızı figür vazo resmi; Sokrates bölümüne bağ)
    duvar('yt_YUNAN', 800, 905, 130, YT_MOD.YUNAN);
    ctx.fillStyle = '#0E0907'; ctx.fillRect(720, 300, 480, 340); SEN.frameLines(ctx, 700, 280, 520, 380, 0, F.ochre, 6, 821);
    ctx.fillStyle = '#C9703F'; ctx.fillRect(740, 600, 440, 10); // pinaksın meander bandının yeri
  } else if (set === 'TACITUS') {
    duvar('yt_TACITUS', 800, 905, 130, YT_MOD.TACITUS); SEN.lampStand(ctx, 420, 905, 300, t);
  } else {
    duvar('yt_' + set, 800, 905, 130, YT_MOD[set]);
  }
}
// yer tutucu çizimi: yavaş yaklaşma (1,00 → 1,05) + eylem çakmaları
function yt(id) {
  return (ctx, st) => {
    const ev = (PL(id).eylem || []).map(e => A(e.at));
    // ölçeğe göre kadraj (animatikte ölçek değişimi görünsün): geniş uzak, ayrıntı çok yakın, ters açı baş aşağı
    const ol = PL(id).olcek, z = { 'geniş': .9, 'orta-geniş': .95, 'orta': 1.0, 'orta-yakın': 1.3, 'yakın': 1.6, 'ayrıntı': 2.3, 'ters açı': 1.2 }[ol] || 1;
    baseT(ctx); ctx.save();
    if (PL(id).set !== 'TABLET') { // tablet kendi kamerasını kurar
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
