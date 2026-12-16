// kapaklar.js (Ölümsüzlük): kapak hunisi. Filmin motoru ve setleri (sahneler.js); filmde olmayan çizim dili yok.
// Kare film kapısının (4:3) ortasından 16:9 kesit (y 135–945) → 1920×1080; yazı 2D, keskin, Bebas, fildişi #F3EAD7, tek vurgu = kehribar (görüntüdeki tek renkli nesne).
// Düzen (kanal/KAPAK_SISTEMI.md): yazı sol üstte, figür/nesne sağda; sağ alt süre rozeti bölgesi (x 1440–1874, y 829–1034) düz zemin.
'use strict';
const KQ = new URLSearchParams(location.search).get('k') || 'A', FIL = '#F3EAD7', KEH = 'rgb(214,140,48)';
const KARART = (G, x1 = 900, a = .75) => { const g = G.g; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); const lg = g.createLinearGradient(0, 0, x1, 0); lg.addColorStop(0, G.gri(.05, a)); lg.addColorStop(1, G.gri(.05, 0)); g.fillStyle = lg; g.fillRect(0, 0, 1440, 1080); g.restore(); };
const KP = {
  A: { t: 4, yazi: [['337 YIL.', FIL], ['HİÇBİR ŞEY.', KEH]], fn: (G, st) => { const o = ayna(G, st, { tara: 1, yakin: 1.3, yakinX: 230 }); KARART(G, 760, .85); return o; } },
  B: { t: 6, yazi: [['BİR GÜN', FIL], ['DOKUNACAK.', KEH]], fn: (G, st) => { const o = salyangoz(G, st, { u: .55, ayak: true, ufuk: .16, x0: 700, yol: 200, fx: 1250, kam: [760, 560, 1.0, 1.0], kx: 0 }); KARART(G, 900, .7); return o; } },
  C: { t: 9, yazi: [['KİMSE', FIL], ['İSTEMEDİ.', KEH]], fn: (G, st) => { const o = buro(G, st, { koyu: true, kam: [640, 560, 1.05, 1.05], kx: 0, kisiler: G2 => { const r = .6 * 40;
      adam(G2, { x: 760, y: 840, s: 400, f: 1, kol: 'yan', lean: -.05, t: st.t, v: .1 }); adam(G2, { x: 880, y: 842, s: 360, f: 1, lean: .1, kol: 'onde', baston: true, t: st.t, v: .12 }); adam(G2, { x: 990, y: 840, s: 420, f: 1, kol: 'yan', lean: -.05, t: st.t, v: .08 });
      kadin(G2, { x: 1250, y: 840, s: 460, f: -1, kol: -1.5, kol2: -1.55, tut: true, tutA: .1, sac: 'diva', elbise: .5, v: .08 }); const p = G2.ell([1112, 528], 18, 13); G2.g.fillStyle = G2.gri(.92); G2.g.fill(p); G2.kirmizi(p, .9); } }); KARART(G, 820, .9); return o; } },
  E: { t: 20, pre: G => KARART(G, 700, .9), yazi: [['ONUN YERİNE', FIL], ['YAKTI.', KEH]], fn: (G, st) => { const o = parsomen(G, st, { eller: true, yan: .75, z0: .95, kamX: 420 }); G.g.save(); G.g.setTransform(1, 0, 0, 1, 0, 0); G.g.restore(); return o; } },
  F: { t: 4, yazi: [['ÖLÜMDEN', FIL], ['KORKUYORDU.', KEH]], fn: (G, st) => { const o = ayna(G, st, { tara: 0, yakin: 1.6, egik: .3, yakinX: 280 }); KARART(G, 700, .9); return o; } },
};
window.initSahne = () => { const k = KP[KQ]; plan('K' + KQ, -100, k.fn); };
window.kapakCiz = () => { const k = KP[KQ]; const cv = renderFrame(k.t), o = document.getElementById('k').getContext('2d');
  o.drawImage(cv, 240, 135, 1440, 810, 0, 0, 1920, 1080);
  o.font = '300px "Bebas Neue"'; o.letterSpacing = '4px'; o.textBaseline = 'alphabetic'; o.shadowColor = 'rgba(0,0,0,.75)'; o.shadowBlur = 24;
  window.GENISLIK = k.yazi.map(([s, c], i) => { o.fillStyle = c; o.fillText(s, 70, 330 + i * 285); return Math.round(o.measureText(s).width); }); };
