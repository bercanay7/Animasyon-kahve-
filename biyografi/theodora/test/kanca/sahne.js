// Theodora kancası: sessiz animatik P001-P010 (0:00-0:39,1). Zamanlar cekim.md'nin modelinden (94 sözcük/dk); seslendirmeden sonra sözcük zamanlarıyla yeniden hizalanır.
// Ön sınama 1 (P001), 2 (P003 kapak karesi), 13 (damga), 20 (P007b izi), 22 (P005 kadın silueti) bu animatikte bakılır. Karar noktası 20'nin yedeği uygulanmıştır (iz = taban izi).
'use strict';
const fT = t => (RESSAM && RESSAM.pozT ? RESSAM.pozT(t) : t);
// pa(id, başlangıç, ölçek, çiz, {eylem: [plan içi sn, roiW]}, kam [[plan içi sn, {x,y,z}, eğri]], tr)
// Sesli animatik (13 Aralık): window.ZAMAN varsa (zaman/planlar.js, gerçek sözcük zamanları) plan başı ve eylemler oradan; kamera anahtarları süre oranıyla ölçeklenir.
const katla = w => String(w).toLocaleLowerCase('tr').replace(/ç/g, 'c').replace(/ğ/g, 'g').replace(/ı/g, 'i').replace(/ö/g, 'o').replace(/ş/g, 's').replace(/ü/g, 'u').replace(/[^a-z]/g, '');
const KESME_SOZ = { P005: 'sahne' };   // Neon sesli kanca: kesme sözcüğün kendisinde (0,25 sn önce)
function pa(id, at, olcek, ciz, ey = {}, kam, tr, ust) {
  const Z0 = window.ZAMAN && ZAMAN[id]; let r = 1, Z = Z0;
  if (Z0 && KESME_SOZ[id]) { const w = (window.WORDS || []).find(x => x.s >= Z0.bas && katla(x.w).startsWith(KESME_SOZ[id])), b = w.s - .25; Z = { ...Z0, bas: b, sure: Z0.bas + Z0.sure - b, capa: Z0.capa.map(([k, v]) => [k, v + Z0.bas - b]) }; }
  if (Z) { r = Z.sure / Z.msure; at = Z.bas - (tr ? tr.dur : 0);
    for (const ad of Object.keys(ey)) { const k = katla(ad), c = Z.capa.find(([w]) => katla(w).startsWith(k.slice(0, 4)) || k.startsWith(katla(w).slice(0, 4)));
      if (c) ey[ad] = [c[1] + (tr ? tr.dur : 0), ey[ad][1]];
      else { const w = (window.WORDS || []).find(x => x.s >= Z.bas && x.s < Z.bas + Z.sure && katla(x.w).startsWith(k.slice(0, 4))); if (w) ey[ad] = [w.s - at, ey[ad][1]]; else console.log('çapa yok ' + id + '@' + ad); } } }
  plan(id, at, olcek, ciz, { eylem: Object.entries(ey).map(([ad, [s, roiW]]) => ({ at: at + s, ad, roiW })), kam: kam && kam.map(([s, v, e]) => ['lt:' + (s * r), v, e]), tr, ust }); }
const ey = (st, ad, d = .5, e) => EY({ ...st, t: fT(st.t) }, ad, d, e);
// Banana açılış levhaları (merkez kararı, 15 Aralık): yardımcılar film/ortak.js'te (levha, LV, LV_*); o dosyayı yüklemeyen sayfalarda (kolaj, sesli) eski zemin
const LV_VAR = () => typeof levha === 'function';
const lvTepe = (R, st, t, o) => LV_VAR() ? LV_tepe(R, st, t, o) : HIPO.tepe(R, t, o);
// ═══ A. Gemiler, kanca ═══
// P001 (0,0-2,7) geniş: gündüz, dumanla kararmış gök; yangın binaların arkasında; eski bazilikanın tüten yıkıntısı; iki alçak kalabalık kademesi (meşale yok); `yanıyor`da ortadaki yapının çatı kirişi içe çöker
pa('P001', 0, 'genis', (R, st) => { const t = st.t, c = ey(st, 'yaniyor', .45);
  R.havuz(1100, 420, 1300, { kar: .4, isi: .1, renk: '255,200,140', kat: 3 }); R.kenarIsik({ katlar: [2, 4, 5], d: 4, r: 1500, a: .85, x: 1100, y: 380 });
  if (LV_VAR() && levha(R, st, 'sehir', LV.P001)) LV_sehir(R, t, LV.P001, c);   // levha: gök ve şehir; yangın, duman ve çöküş motorda
  else { R.kat(0, .2, 0); R.tonGrad(YOL.rect(-800, -600, 3600, 1600), .2, .42, -100, 720); R.resim('gok', null, YOL.rect(-800, -600, 3600, 1400), [-800, -400, 3600, 1300], { mod: 'multiply', a: .35 });
  BIZ.duman(R, 300, 600, 1.4, t, 11); BIZ.duman(R, 1500, 560, 1.6, t, 12);
  SEHIR532.ciz(R, t, { zy: 720, cok: c }); }
  R.kat(4, .85, .7); KALABALIK.serit(R, { y: 840, x0: -300, x1: 2200, s: 18, tohum: 61, t, yj: .5 });
  R.kat(5, 1.05, .8); KALABALIK.serit(R, { y: 1010, x0: -300, x1: 2200, s: 30, tohum: 62, t, yj: .4 });
}, { yaniyor: [1.9, [980, 360, 420, 300]] }, [[0, { x: 960, y: 600, z: 1.0 }], [1.6, { x: 1080, y: 520, z: 1.07 }], [2.7, { x: 1100, y: 500, z: 1.08 }]]);

// P002 (2,7-5,0) orta: liman; sağ yarıda öndeki geminin pruvası, iskele `hazır`da iner ve kıyıya oturur; arkada iki gemi; ufukta binaların arkasında alçak yangın, tüten yıkıntı
pa('P002', 2.7, 'orta', (R, st) => { const t = st.t, h = ey(st, 'hazir', .5);
  R.havuz(1330, 880, 900, { kar: .45, isi: .22, renk: '255,190,110', parla: { x: 1330, y: 880, r: 90, a: .5 * h } });
  const lv = LV_VAR() && levha(R, st, 'liman', LV.P002);   // levha: gök, deniz surları, kıyı, deniz ve taş rıhtım; yangın, duman, yansıma ve gemiler motorda
  if (lv) LV_limanYangin(R, t, LV.P002, [[-200, 500, 110, 7], [900, 1500, 130, 8]], [[640, .6, 3]]);
  else { R.kat(0, .2, 0); R.tonGrad(YOL.rect(-800, -600, 3600, 1300), .22, .44, -100, 560); R.resim('gok', null, YOL.rect(-800, -600, 3600, 1200), [-800, -400, 3600, 1100], { mod: 'multiply', a: .3 });
  R.kat(1, .35, 0); for (const [a, b, hh, tt] of [[-200, 500, 110, 7], [900, 1500, 130, 8]]) yanginY(R, a, b, 560, hh, t, tt);
  { const r = rng(9); R.koyu(YOL.P(q => { q.moveTo(-800, 640); let x = -800; while (x < 2800) { const bw = 60 + r() * 120, bh = 20 + r() * 60; q.lineTo(x, 580 - bh); if (r() < .5) q.lineTo(x + bw * .5, 580 - bh - bw * .14); q.lineTo(x + bw, 580 - bh); x += bw; } q.lineTo(2800, 640); q.closePath(); }), { pay: 2, payA: .3 }); }
  BIZ.duman(R, 640, 560, .6, t, 3); R.sis(.35, '190,170,140'); }
  R.kat(2, .6, 0); if (!lv) R.tonGrad(YOL.rect(-800, 600, 3600, 900), .5, .36, 600, 1100); for (const [x, s2] of [[300, .8], [1200, .9]]) for (let i = 0; i < 12; i++) okre(R, YOL.ell(x + Math.sin(t * 2 + i) * 14, 620 + i * 22 + i * i, Math.max(6, (80 - i * 4) * s2), 2.6), Math.max(0, .7 - i * .05));   // Neon sesli: okre
  R.kat(3, .75, .5); GEMI.ciz(R, 380, 640, 80, t, { f: 1 }); GEMI.ciz(R, 820, 650, 95, t, { f: 1 });
  if (!lv) { R.kat(4, 1, .6); R.ton(YOL.poly([[1180, 900], [2400, 900], [2400, 1400], [1100, 1400]]), .3, 1, { kw: 5 }); R.ton(YOL.rect(1180, 900, 1300, 16), .46, 1, { kenar: false }); }   // taş rıhtım (levhada var)
  R.kat(5, 1, .7); GEMI.ciz(R, 1040, 840, 210, t, { f: 1, iskele: h, iskeleX: 130, iskeleL: 260 });
}, { hazir: [1.5, [1300, 480, 560, 420]] }, [[0, { x: 900, y: 560, z: 1.0 }], [2.3, { x: 1020, y: 560, z: 1.02 }]]);

// P003 (5,0-11,8) geniş → orta: konsey odası, kapak A
const P3 = { jx: 560, tx0: 1470, tx1: 1380 };
pa('P003', 5.0, 'genis', (R, st) => { const t = st.t, k = ey(st, 'kacis', .5), b = ey(st, 'bir', .8, E.out2), s = ey(st, 'soz', .35), adim = ey(st, 'soz', .55, E.io2),   /* Neon sesli: `söz`de yarım adım öne, başlar ona döner */ al = window.ZAMAN ? 0 : ey(st, 'aliyor', .9, E.io2), ka = ey(st, 'karisi', .8);
  const tx = lerp(P3.tx0, P3.tx1, b) - 150 * adim;
  R.havuz(lerp(1300, 1050, ka), 470, lerp(520, 980, ka), { kar: .62, isi: .18, renk: '255,222,170', kat: 2, parla: { x: tx - 20, y: 470, r: 110, a: .45 * b } }); R.kenarIsik({ katlar: [3], d: 4, r: 900, a: .2 + .7 * b, x: 1250, y: 300 });
  if (LV_VAR() && levha(R, st, 'oda', LV.P003)) LV_pencere(R, t, LV.P003, { atesA: .32, duman: true, dumanX: .12 });   // levha: oda, iki sütun, kemerli pencere, perde
  else { R.kat(0, .6, 0); BIZANS.oda(R, t, { zy: 900, tohum: 9 });
  pencere(R, t, 1060, 230, 1440, 780, { kat: 1, p: .6, atesA: .32, duman: true, dumanX: .12 });
  R.kat(2, .85, .5); BIZANS.sutun(R, 1000, 905, 190, 110); BIZANS.sutun(R, 1500, 905, 190, 110); BIZANS.perde(R, 1560, 1900, 200, 900, t, { bag: 1620, v: .66 }); }
  // taht ve Jüstinyen (derinde, küçük), iki danışman
  const JS = 420, oy = 870 - .3 * JS * KISI.yt('boyK', JUST.yas) + 10; BIZANS.taht(R, P3.jx, 900, .75, oy, 1);
  R.kat(3, .85, .7); just(R, { x: P3.jx, y: 870, boy: JS, f: 1, poz: 'otur', basEgim: s > .5 ? -.06 : .06 }, ka);
  for (const [x, i] of [[360, 0], [790, 1]]) R.kisi({ ...DAN, yas: .6 + i * .15, x: x + s * 30 + (i ? al * 130 : 0), y: 900, boy: 440 - i * 16, f: s > .5 ? 1 : (i ? -1 : 1), basEgim: .05, golge: false });
  // alçak sehpa: kapalı sandık + katlı harita (üst kıvrımı `kaçış`ta ışık alır)
  R.kat(4, 1, .8); R.ton(YOL.rect(820, 930, 300, 18), .4, 1, { kw: 3 }); R.ton(YOL.rect(840, 948, 14, 70), .34, 1, { kenar: false }); R.ton(YOL.rect(1086, 948, 14, 70), .34, 1, { kenar: false });
  R.ton(YOL.rect(850, 872, 110, 58), .3, 1, { kw: 3 }); R.ton(YOL.poly([[990, 930], [1100, 930], [1092, 912], [998, 912]]), .62, 1, { kw: 3 }); R.ton(YOL.poly([[998, 912], [1092, 912], [1086, 904], [1004, 904]]), lerp(.6, .8, k), 1, { kenar: false });
  R.kat(5, 1, .9); theo(R, { x: tx, y: 905, boy: 640, f: -1, poz: (b > 0 && b < 1) || (adim > 0 && adim < 1) ? 'yuru' : 'dur', faz: b * .5 + adim * .5, go: Math.max(Math.sin(b * Math.PI), Math.sin(adim * Math.PI)), ruzgar: .2 * Math.sin(t * .9) }, 0, false);
}, { kacis: [.8, [990, 890, 120, 50]], bir: [2.5, [1300, 260, 260, 660]], soz: [3.7, [300, 380, 1500, 560]], ...(window.ZAMAN ? {} : { aliyor: [4.3, [700, 380, 220, 520]] }), karisi: [6.0, [400, 380, 400, 520]] },
  [[0, { x: 960, y: 560, z: .98 }], [3.4, { x: 1130, y: 520, z: 1.3 }], [3.7, { x: 1140, y: 520, z: 1.32 }, E.out3], [6.8, { x: 1230, y: 500, z: 1.46 }]]);

// P005 (11,8-14,0) geniş: iki sütunun arasından; vela panoları iki yanı örter; pencere önünde küçük, arkadan ışıklı Theodora; `sahne`de velalar perde gibi açılır
pa('P005', 11.8, 'genis', (R, st) => { const t = st.t, s = ey(st, 'sahne', .6);
  R.havuz(960, 760, lerp(420, 900, s), { kar: .7, isi: .22, renk: '255,226,180', kat: 3 }); R.kenarIsik({ katlar: [3], d: 5, r: 700, a: 1, x: 960, y: 380 });
  if (LV_VAR() && levha(R, st, 'oda', LV.P005)) LV_pencere(R, t, LV.P005, { gemi: false });
  else { R.kat(0, .5, 0); BIZANS.oda(R, t, { zy: 900, tohum: 9 }); pencere(R, t, 760, 160, 1160, 860, { kat: 1, p: .5, sis: .55, gemi: false }); }   // gemi direği küçük figürün başının arkasında mızrak gibi kesişiyordu
  R.kat(2, .7, 0); const g = R.g(); g.save(); g.globalAlpha = .35 * s; g.fillStyle = 'rgb(255,236,200)'; g.beginPath(); g.moveTo(760, 900); g.lineTo(1160, 900); g.lineTo(1500, 1200); g.lineTo(420, 1200); g.closePath(); g.fill(); g.restore(); R.ton(YOL.rect(0, 0, 1, 1), .5, 0);
  R.kat(3, .8, .6); theo(R, { x: 1010, y: 900, boy: 400, f: -1, ruzgar: .1 * Math.sin(t) }, 0, false);
  // vela panoları (iki yan): `sahne`de iki yana açılır
  R.kat(4, .9, .7); const aç = s * 330; for (const [x0, sg] of [[300 - aç, -1], [1620 + aç, 1]]) { const w = 520, sw = Math.sin(t * .8 + x0) * 8; const pts = [[x0 - w / 2, 120]]; for (let i = 0; i <= 8; i++) pts.push([x0 - w / 2 + i * w / 8, 120 + (i % 2) * 14]); pts.push([x0 + w / 2 + sw, 950]); for (let i = 8; i >= 0; i--) pts.push([x0 - w / 2 + i * w / 8 + sw * (i / 8), 950 + (i % 2) * 22]); R.ton(YOL.sp(pts, true, .5), .46, 1, { kw: 3 }); for (let i = 1; i < 8; i++) R.cizgi(YOL.sp([[x0 - w / 2 + i * w / 8, 130], [x0 - w / 2 + i * w / 8 + sw * .5 + Math.sin(i) * 10, 540], [x0 - w / 2 + i * w / 8 + sw * (i / 8), 940]], false, .8), 4, .3, .7); }
  R.kat(6, 1.3, .9); BIZANS.sutun(R, -40, 1100, -60, 200, { koyu: true }); BIZANS.sutun(R, 1960, 1100, -60, 200, { koyu: true });
}, { sahne: [.8, [0, 100, 1920, 900]] }, [[0, { x: 940, y: 540, z: 1.0 }], [2.2, { x: 990, y: 540, z: 1.03 }]]);

// P006 (14,0-19,2) orta: pencerenin yanı, diz üstü, arkadan ışıklı; `Theodora`da yan ışık açılır, yaka + diadem + manto tam değer (tek açılış); damga; `iki`de baş odaya döner
pa('P006', 14.0, 'orta', (R, st) => { const t = st.t, th = ey(st, 'theodora', .45), iki = ey(st, 'iki', .2);
  R.havuz(lerp(1350, 760, th), 420, lerp(500, 900, th), { kar: lerp(.75, .5, th), isi: lerp(.06, .22, th), renk: '255,222,170', kat: 2, parla: { x: 940, y: 440, r: 120, a: .5 * th } });
  R.kenarIsik({ katlar: [3], d: lerp(3, 6, th), r: 1100, a: lerp(.5, 1, th), x: lerp(1500, 500, th), y: 300 });
  if (LV_VAR() && levha(R, st, 'oda', LV.P006)) LV_pencere(R, t, LV.P006, { gemi: false });
  else { R.kat(0, .5, 0); BIZANS.oda(R, t, { zy: 1300, tohum: 4 }); pencere(R, t, 1180, 40, 1720, 980, { kat: 1, p: .55, gemi: false, sis: .5 });
  R.kat(2, .8, .4); BIZANS.perde(R, 1760, 2200, 0, 1300, t, { bag: 1800, v: .64 }); }
  R.kat(3, 1, .9); theo(R, { x: 980, y: 1460, boy: 1150, f: iki > .5 ? -1 : 1, basEgim: .04, ruzgar: .15 * Math.sin(t * .8) }, th, th > 0);
}, { theodora: [.8, [660, 120, 640, 900]], iki: [4.4, [800, 120, 360, 320]] }, [[0, { x: 960, y: 560, z: 1.0 }], [5.2, { x: 980, y: 560, z: 1.06 }]], undefined,
  (ctx, st) => { const ta = st.at + 1.8; if (st.t < ta || st.t > ta + 3.0) return; const u = clamp((st.t - ta) / .18), a = clamp((ta + 3.0 - st.t) / .2), sc = lerp(1.35, 1, E.out2(u));
    ctx.save(); ctx.globalAlpha = a; ctx.translate(700, 170); ctx.rotate(-.04); ctx.scale(sc, sc); const s = 'KONSTANTİNOPOLİS · 532'; ctx.font = '400 112px "Bebas Neue"'; ctx.letterSpacing = '4px'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    const w = ctx.measureText(s).width + 80; ctx.strokeStyle = 'rgba(236,226,204,.92)'; ctx.lineWidth = 5; ctx.strokeRect(-w / 2, -85, w, 170); ctx.lineWidth = 2; ctx.strokeRect(-w / 2 + 12, -73, w - 24, 146);
    ctx.fillStyle = 'rgba(236,226,204,.95)'; ctx.shadowColor = 'rgba(0,0,0,.5)'; ctx.shadowBlur = 18; ctx.fillText(s, 0, 4); ctx.restore(); });

// P007a (19,2-24,6) geniş, tepeden: Hipodrom; `Hipodrom'da` duman çekilir; `binlerce` sıralar dolar; `ölecek` tek küme kaldırılır (taban izi)
const KUMELER = (() => { const r = rng(5), out = []; for (let i = 0; i < 12; i++) { const x = 440 + (i % 6) * 190 + (r() - .5) * 60, y = 470 + Math.floor(i / 6) * 270 + (r() - .5) * 30; if (Math.abs(x - 900) < 120 && y > 650) continue; out.push({ ...HIPO.kume(x, y, 5 + Math.floor(r() * 4), 10, 50 + i), x }); } return out; })();
const ORTA = HIPO.kume(900, 730, 7, 10.5, 777), ORTA_IZ = HIPO.tabanIz(900, 742, 62, 13, 8);
const IZ = { solar: true, cik: 380, izKat: 1, izP: .55, ustKat: 6, vIz: .88, izA: .9, izBlur: 2, pay: 2 };
pa('P007a', 19.2, 'genis', (R, st) => { const t = st.t, h = ey(st, 'hipodrom', .8), b = ey(st, 'binlerce', .6), o = ey(st, 'olecek', .9, E.out2);
  R.havuz(760, 420, 1100, { kar: .35, isi: .12, renk: '255,226,180' }); R.kenarIsik({ katlar: [2, 4, 6], d: 3, r: 1400, a: .6, x: 300, y: -300 });
  lvTepe(R, st, t, { tribun: 'dolu', ekSira: b, p1: true });   // Neon v5: tek dünya koordinatı (paralaks farkı kümeleri planlar arasında kaydırıyordu)
  R.kat(4, 1, .7); for (const K of KUMELER) R.koyu({ l: K.paths }, { pay: 2, payA: .4 });   // Neon v4: süreklilik, P007b ile aynı kümeler (alt sıra genişte de dolu)
  R.kat(4, .62, .7); R.koyu({ l: ORTA.paths }, { pay: 2, payA: .4 });
  R.kat(5, 1, 0); HIPO.dumanPerde(R, t, 380, 820, 1 - h * .85); HIPO.dumanPerde(R, t * 1.3 + 4, 300, 560, .55 * (1 - .9 * clamp((st.t - st.at - 1) / 3)), 17);   // üst duman kamera yaklaştıkça çekilir (ton kesmede sıçramasın)   // şehrin yangınından arenaya akan duman (merkez kararı, tur 02 bulgu 3)
}, { hipodrom: [1.5, [300, 380, 1300, 460]], binlerce: [2.8, [400, 260, 1200, 120]], olecek: [4.0, [900, 680, 460, 140]] },
  [[0, { x: 900, y: 520, z: .9 }], [1.1, { x: 900, y: 540, z: .96 }], [3.7, { x: 900, y: 580, z: 1.02 }], [4.0, { x: 900, y: 600, z: 1.04 }], [5.4, { x: 900, y: 660, z: 1.18 }, E.io2]]);
// P007b (24,6-27,6) ayrıntı: aynı kadraj içeri itilmiş; `ölenlere`de duman şeridi çekilir, iz açılır
pa('P007b', 24.6, 'orta', (R, st) => { const t = st.t, d = ey(st, 'olenlere', .5, E.lin);   // yatma 0,5 sn (Sabit 4)
  R.havuz(900, 720, 520, { kar: .28, isi: .08, renk: '255,226,180' });
  lvTepe(R, st, t, { tribun: 'dolu', p1: true });
  R.kat(4, 1, .7); for (const K of KUMELER) R.koyu({ l: K.paths }, { pay: 2, payA: .4 });   // bağlam: öteki kümeler dolu, yalnız biri iz
  // Neon sesli: `ölenlere`de tek okunur kayıp. Küme kâğıdı tabanına doğru yatar (net, saydamsız) ve yerinde açık iz kalır; bulanık kaldırma ve kum örtüsü kalktı
  KAGIT.yat(R, ORTA.paths, ORTA.taban, d, { izKat: 1, ustKat: 4 });   // Sabit 4: yatma; iz kümenin kendi siluetinin boşluğu (merkez, 13 Aralık)
}, { olenlere: [1.5, [800, 650, 220, 150]] }, [[0, { x: 900, y: 690, z: 1.3 }], [1.2, { x: 900, y: 715, z: 1.75 }, E.io2], [3, { x: 900, y: 718, z: 1.9 }]]);

// P008 (27,6-31,3) yakın, nesne: iskele ucu, pruva, direk, eğik serende sarılı yelken; `gemiye`de bağ çözülür; `biner`de iskele dalgayla kalkıp iner; sonda 0,6 sn sessizlik
pa('P008', 27.6, 'yakin', (R, st) => { const t = st.t, g = ey(st, 'gemiye', .5), b = window.ZAMAN ? 0 : ey(st, 'biner', .7, E.lin), bk = Math.sin(b * Math.PI);   // sesli: `gemiye biner` 0,3 sn arayla; tek eylem (yelken)
  R.havuz(1100, 500, 1100, { kar: .45, isi: .18, renk: '255,196,130' });
  R.kat(0, .2, 0); R.tonGrad(YOL.rect(-800, -600, 3600, 1300), .24, .46, -100, 700); R.resim('gok', null, YOL.rect(-800, -600, 3600, 1300), [-800, -400, 3600, 1100], { mod: 'multiply', a: .3 });
  const lv = LV_VAR() && levha(R, st, 'liman', LV.P008);   // levha (gökyüzüne yumuşak geçer): deniz surları, kıyı, deniz
  if (lv) LV_limanYangin(R, t, LV.P008, [[-100, 600, 100, 9]]);
  else { R.kat(1, .35, 0); yanginY(R, -100, 600, 700, 100, t, 9); { const r = rng(2); R.koyu(YOL.P(q => { q.moveTo(-800, 760); let x = -800; while (x < 2800) { const bw = 60 + r() * 120, bh = 20 + r() * 50; q.lineTo(x, 720 - bh); if (r() < .5) q.lineTo(x + bw * .5, 720 - bh - bw * .14); q.lineTo(x + bw, 720 - bh); x += bw; } q.lineTo(2800, 760); q.closePath(); }), { pay: 2, payA: .3 }); }
  R.sis(.45, '190,170,140');
  R.kat(2, .6, 0); R.tonGrad(YOL.rect(-800, 760, 3600, 800), .5, .38, 760, 1100); }
  R.kat(3, .62, .3); for (const [gx, gs] of [[300, 60], [560, 70], [760, 55]]) GEMI.ciz(R, gx, 790, gs, t, { pay: 2 }); R.sis(.35, '190,170,140'); for (let i = 0; i < 10; i++) okre(R, YOL.ell(400 + Math.sin(t * 2 + i) * 14, 780 + i * 20 + i * i, Math.max(6, 60 - i * 4), 2.6), Math.max(0, .7 - i * .06));
  R.kat(4, 1, .8); GEMI.ciz(R, 1480, 1030, 290, t, { f: 1, gevsek: g, iskele: 1, iskeleKalk: bk, iskeleX: -60, iskeleL: 190 });
}, { gemiye: [1.5, [1100, 0, 820, 420]], ...(window.ZAMAN ? {} : { biner: [2.1, [1260, 760, 620, 320]] }) }, [[0, { x: 1000, y: 560, z: 1.0 }], [3.7, { x: 1040, y: 580, z: 1.05 }]]);

// ═══ B. Kumda üç kız ═══
// P009 (sayfa çevrilir 30,85-31,3; 31,3-34,3) geniş, tepeden: tribün dolu ama soluk; boş kum; üç küçük oturan figür; `yıl`da gölgeler uzar; `önce`de kamera onlara iter
const UC = [[1056, 730], [1150, 752], [1205, 744]];
const KIZ = { cins: 'k', yas: 0, donem: 'cocuk' };
pa('P009', 30.85, 'genis', (R, st) => { const t = st.t, g = ey(st, 'otuz', .8);   // sesli: `yıl` ile `önce` 0,48 sn; gölge `otuz`da
  R.havuz(1100, 700, 900, { kar: .3, isi: .12, renk: '255,230,190' }); R.kenarIsik({ katlar: [4], d: 2, r: 900, a: .7, x: 700, y: 400 });
  lvTepe(R, st, t, { tribun: 'dolu', tribunV: .3, ekSira: 0 });   // Neon v5: kızlar halkın önüne çıkarıldı; kalabalık seyrek ve soluk ama görünür
  R.kat(4, .62, .4); const gr = R.g(); gr.save(); gr.fillStyle = 'rgba(40,26,14,.55)'; for (const [x, y] of UC) { const L = 64 * (.3 + 2.4 * g); gr.beginPath(); gr.ellipse(x + L * .55, y + 4, L * .62, 6.4, .12, 0, TAU); gr.fill(); } gr.restore();
  R.ton(YOL.rect(1030, 728, 52, 16), .5, 1, { kw: 2 });   // alçak taş
  R.kisi({ ...KIZ, x: 1056, y: 730 + .3 * 100 * .6, boy: 100, f: 1, poz: 'otur', golge: false }); temasGolge(R, 1056, 734, 26, 5); temasGolge(R, 1135, 754, 24, 5); temasGolge(R, 1222, 747, 22, 5); kurdele(R, dizKalkik(R, 1118, 752, 72, 1, t, { pay: 2 }), 1); dizKarin(R, 1222, 748, 70, -1, t, { pay: 2 });   // merkez: Theodora ortada   // merkez (Neon sesli): üçü de oturur; Theodora yana bacaklı, kurdele onda   // Neon 2 (kritik): yan yana diz çökme okunmasın
}, { otuz: [1.25, [1040, 720, 260, 60]], once: [2.55, [980, 640, 300, 200]] },
  [[0, { x: 900, y: 560, z: .95 }], [.9, { x: 960, y: 620, z: 1.0 }], [3.0, { x: 1000, y: 660, z: 1.07 }], [3.4, { x: 1105, y: 730, z: 1.9 }, E.out3], [3.75, { x: 1105, y: 735, z: 2.0 }]], { type: 'zaman', dur: .45 },
  (ctx, st) => { const t0 = st.at + .12, t1 = st.at + 2.2; if (st.t < t0 || st.t > t1) return; const u = clamp((st.t - t0) / .15), a = clamp((t1 - st.t) / .25), sc = lerp(1.25, 1, E.out2(u));   // merkez: köşede küçük damga, 532 damgasıyla simetrik (kesin yıl yok)
    ctx.save(); ctx.globalAlpha = a; ctx.translate(250, 120); ctx.rotate(-.04); ctx.scale(sc, sc); const s = 'OTUZ YIL ÖNCE'; ctx.font = '400 64px "Bebas Neue"'; ctx.letterSpacing = '3px'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    const w = ctx.measureText(s).width + 50; ctx.strokeStyle = 'rgba(236,226,204,.92)'; ctx.lineWidth = 3.5; ctx.strokeRect(-w / 2, -48, w, 96); ctx.lineWidth = 1.5; ctx.strokeRect(-w / 2 + 8, -40, w - 16, 80);
    ctx.fillStyle = 'rgba(236,226,204,.95)'; ctx.shadowColor = 'rgba(0,0,0,.5)'; ctx.shadowBlur = 12; ctx.fillText(s, 0, 3); ctx.restore(); });
// P010 (34,3-39,1) orta, kum düzeyi: üç kız kumda oturuyor (bacaklar kumun önünde), çelenk kuşakları; dolu ama soluk tribün; `üç`te alçak güneş, `kız`da çelenkler ışık alır
function celenk(R, k, a) { const [bx, by] = k.bas, r = k.boy * .066, q = []; for (let i = 0; i < 9; i++) { const u = i / 8, x = bx + (u - .5) * r * 1.6, y = by - r * .55 + Math.pow(Math.abs(u - .5), 1.5) * r * .7; q.push(YOL.ell(x, y, r * .2, r * .11, (u - .5) * 1.4)); }
  R.ton({ l: q }, lerp(.34, .74, a), 1, { kenar: false }); for (const p of q) R.ton(p, lerp(.34, .74, a), 1, { kenar: false }); }
pa('P010', 34.3, 'orta', (R, st) => { const t = st.t, u = ey(st, 'uc', .6), k2 = ey(st, 'kiz', .5);
  R.havuz(700, 520, 1100, { kar: lerp(.62, .35, u), isi: lerp(.05, .2, u), renk: '255,214,160' }); R.kenarIsik({ katlar: [2], d: 5, r: 1500, a: lerp(.1, .95, u), x: -200, y: 560 });
  LV_VAR() ? LV_kumDuzey(R, st, t, { tribun: 'soluk', zy: 600 }) : HIPO.kumDuzey(R, t, { tribun: 'soluk', zy: 600 });
  R.kat(2, 1, .8); R.ton(YOL.rect(520, 905, 260, 95), .5, 1, { kw: 3 }); R.ton(YOL.rect(510, 896, 280, 16), .6, 1, { kw: 2 });   // alçak taş (spina kenarı)
  const ks = [R.kisi({ ...KIZ, x: 630, y: 905 + .3 * 560 * .6, boy: 560, f: 1, poz: 'otur', basEgim: .1 + .08 * Math.sin(t * 1.1), ruzgar: .15 * Math.sin(t * 1.9), golge: false }),
    (() => { temasGolge(R, 630, 1004, 140, 16); temasGolge(R, 1120, 1004, 170, 14); temasGolge(R, 1530, 1004, 150, 16); const k = dizKalkik(R, 1020, 1002, 420, 1, t); kurdele(R, k, 1); return k; })(),   // merkez: Theodora ortada
    dizKarin(R, 1530, 1002, 400, -1, t)];   // merkez (Neon sesli): "oturuyor… oturtulmuşlar": üçü de oturur; Theodora yana bacaklı, kurdele onda; ayağa P019a'da adıyla kalkar   // Neon 1 bulgu 4: üç ayrı duruş, sürekli kıpırtı
  R.kat(3, 1, 0); for (const p of ks) { const [bx, by] = p.bas, r = p.boy * .066; const q = []; for (let i = 0; i < 9; i++) { const v = i / 8; q.push(YOL.ell(bx + (v - .5) * r * 1.9, by - r * .55 + Math.pow(Math.abs(v - .5), 1.5) * r * .8, r * .3, r * .16, (v - .5) * 1.4)); } for (const e of q) R.ton(e, lerp(.3, .86, k2), 1, { kenar: false }); }
  // (ön kum şeridi kalktı: taşı ve bacakları örtüp diz çökme okutuyordu; Neon 1)
  R.kat(5, 1.1, 0); HIPO.kumTozu(R, t, 700, 1000, .9); HIPO.kumTozu(R, t * 1.4 + 3, 820, 1040, .7);
}, { uc: [2.1, [460, 520, 1000, 420]], kiz: [3.4, [460, 380, 1300, 260]] }, [[0, { x: 960, y: 600, z: 1 }], [4.8, { x: 960, y: 610, z: 1.06 }]]);
