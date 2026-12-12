// Theodora kancası: sessiz animatik P001-P010 (0:00-0:39,1). Zamanlar cekim.md'nin modelinden (94 sözcük/dk); seslendirmeden sonra sözcük zamanlarıyla yeniden hizalanır.
// Ön sınama 1 (P001), 2 (P003 kapak karesi), 13 (damga), 20 (P007b izi), 22 (P005 kadın silueti) bu animatikte bakılır. Karar noktası 20'nin yedeği uygulanmıştır (iz = taban izi).
'use strict';
const fT = t => (RESSAM && RESSAM.pozT ? RESSAM.pozT(t) : t);
// pa(id, başlangıç, ölçek, çiz, {eylem: [plan içi sn, roiW]}, kam [[plan içi sn, {x,y,z}, eğri]], tr)
function pa(id, at, olcek, ciz, ey = {}, kam, tr, ust) { plan(id, at, olcek, ciz, { eylem: Object.entries(ey).map(([ad, [s, roiW]]) => ({ at: at + s, ad, roiW })), kam: kam && kam.map(([s, v, e]) => ['lt:' + s, v, e]), tr, ust }); }
const ey = (st, ad, d = .5, e) => EY({ ...st, t: fT(st.t) }, ad, d, e);
const V_TAM = 'rgb(124,58,150)', V_YARI = 'rgb(62,42,68)';   // VURGU tam / yarı değer (doymaz; P003-P006 açılışı)
const vMix = u => { const a = [62, 42, 68], b = [124, 58, 150]; return `rgb(${a.map((x, i) => Math.round(lerp(x, b[i], u))).join(',')})`; };
const THEO = { cins: 'k', yas: .5, donem: '532', imza: 'manto', sac: 'topuz' };
const JUST = { cins: 'e', yas: .62, donem: '532', sapka: 'tac532' };
const DAN = { cins: 'e', yas: .7, donem: '532' };
// Theodora: v (0 yarı .. 1 tam değer manto), taki (yaka + diadem görünür); yaka incileri seyrek (3) ve VURGU tonunda (Tur 13 kural 3)
function theo(R, o, v = 0, taki = false) { const k = KISI.yap({ ...THEO, ...o, sapka: taki || o.bant ? 'tac532' : null, yaka: taki });
  const eski = R.VURGU; R.VURGU = vMix(v);
  R.koyu(k.koyu); if (k.ic.l.length) R.ic(k.ic, Math.max(1.6, k.boy * .0042));
  const vl = k.vurgu.l, tas = (taki || o.bant) ? vl[0] : null; R.vurgu({ l: tas ? vl.slice(1) : vl });
  if (k.ic2.l.length) { const e = R.IC_RENK; R.IC_RENK = 'rgba(30,16,12,.55)'; R.ic(k.ic2, Math.max(1.4, k.boy * .0036)); R.IC_RENK = e; }
  if (taki) { if (k.ust.l.length) R.ustKoyu(k.ust); R.acik({ l: [k.ustAcik.l[0]] }, Math.max(1.5, k.boy * .003)); R.VURGU = V_TAM; R.vurgu({ l: [tas, k.ustAcik.l[2], k.ustAcik.l[4], k.ustAcik.l[6]].filter(Boolean) }); }
  else if (o.bant) R.acik({ l: [k.ustAcik.l[0]] }, Math.max(1.5, k.boy * .003));
  R.VURGU = eski; return k; }
// Jüstinyen: koyu, doygunluksuz VURGU tonlu chlamys (merkez kararı 1), yanda yamuk tablion (bel-kalça), koyu taşlı diadem
function just(R, o, isik = 0) { const k = KISI.yap({ ...JUST, ...o });
  R.koyu(k.koyu, { renk: 'rgb(40,30,44)' }); if (k.ic.l.length) R.ic(k.ic, Math.max(1.4, k.boy * .004));
  if (k.ustAcik.l.length) R.ton(k.ustAcik.l[0], .42, 1, { kenar: false });   // diadem bandı koyu (ışığa çıkmaz)
  const f = o.f || 1, S = k.boy, x = o.x + f * S * .05, y = o.y - S * (o.poz === 'otur' ? .36 : .46);
  R.ton(YOL.poly([[x, y], [x + f * S * .07, y + S * .01], [x + f * S * .065, y + S * .1], [x + f * S * .005, y + S * .085]]), lerp(.44, .62, isik), 1, { kw: 2 });   // tablion: yanda yamuk pano
  return k; }
// pencere: yanan şehir (solmuş) + limanda üç küçük gemi; sis; x0..x1, y0..y1 dünya
function pencere(R, t, x0, y0, x1, y1, o = {}) { const w = x1 - x0, h = y1 - y0, kl = YOL.P(q => { q.moveTo(x0, y1); q.lineTo(x0, y0 + w / 2); q.arc(x0 + w / 2, y0 + w / 2, w / 2, Math.PI, 0); q.lineTo(x1, y1); q.closePath(); });
  R.kat(o.kat ?? 1, o.p ?? .9, 0); R.klipYol(kl);
  R.tonGrad(YOL.rect(x0 - 50, y0 - 50, w + 100, h + 100), .5, .72, y0, y1);
  const zy = y0 + h * .62; for (const [a, b, hh, tt] of [[x0 + w * .02, x0 + w * .3, h * .2, 4], [x0 + w * .6, x0 + w * .85, h * .15, 5]]) yanginY(R, a, b, zy - h * .04, hh, t, tt, o.atesA ?? .5);
  { const r = rng(3); R.koyu(YOL.P(q => { q.moveTo(x0 - 60, y1); let x = x0 - 60; while (x < x1 + 60) { const bw = w * (.08 + r() * .12), bh = h * (.05 + r() * .12); q.lineTo(x, zy - bh); if (r() < .5) q.lineTo(x + bw * .5, zy - bh - bw * .12); q.lineTo(x + bw, zy - bh); x += bw; } q.lineTo(x1 + 60, y1); q.closePath(); }), { pay: 2, payA: .3 }); }
  R.ton(YOL.rect(x0 - 50, zy + h * .06, w + 100, h), .3, 1, { kenar: false });
  if (o.gemi !== false) for (const [gx, gs] of [[x0 + w * .25, .16], [x0 + w * .5, .2], [x0 + w * .74, .17]]) GEMI.ciz(R, gx, zy + h * .2, w * gs / 1.0 * .5, t, { pay: 2, f: -1 });
  BIZ.duman(R, x0 + w * .3, zy, .45, t, 7);
  R.klipBitir(); R.sis(o.sis ?? .62, '214,200,176');
  R.kat(o.katCer ?? 1, o.p ?? .9, 0); }

// ═══ A. Gemiler, kanca ═══
// P001 (0,0-2,7) geniş: gündüz, dumanla kararmış gök; yangın binaların arkasında; eski bazilikanın tüten yıkıntısı; iki alçak kalabalık kademesi (meşale yok); `yanıyor`da ortadaki yapının çatı kirişi içe çöker
pa('P001', 0, 'genis', (R, st) => { const t = st.t, c = ey(st, 'yaniyor', .45);
  R.havuz(1100, 420, 1300, { kar: .4, isi: .18, renk: '255,190,110', kat: 3 }); R.kenarIsik({ katlar: [2, 4, 5], d: 4, r: 1500, a: .85, x: 1100, y: 380 });
  R.kat(0, .2, 0); R.tonGrad(YOL.rect(-800, -600, 3600, 1600), .2, .42, -100, 720); R.resim('gok', null, YOL.rect(-800, -600, 3600, 1400), [-800, -400, 3600, 1300], { mod: 'multiply', a: .35 });
  BIZ.duman(R, 300, 600, 1.4, t, 11); BIZ.duman(R, 1500, 560, 1.6, t, 12);
  SEHIR532.ciz(R, t, { zy: 720, cok: c });
  R.kat(4, .85, .7); KALABALIK.serit(R, { y: 840, x0: -300, x1: 2200, s: 18, tohum: 61, t, yj: .5 });
  R.kat(5, 1.05, .8); KALABALIK.serit(R, { y: 1010, x0: -300, x1: 2200, s: 30, tohum: 62, t, yj: .4 });
}, { yaniyor: [1.9, [980, 360, 420, 300]] }, [[0, { x: 960, y: 600, z: 1.0 }], [1.6, { x: 1080, y: 520, z: 1.07 }], [2.7, { x: 1100, y: 500, z: 1.08 }]]);

// P002 (2,7-5,0) orta: liman; sağ yarıda öndeki geminin pruvası, iskele `hazır`da iner ve kıyıya oturur; arkada iki gemi; ufukta binaların arkasında alçak yangın, tüten yıkıntı
pa('P002', 2.7, 'orta', (R, st) => { const t = st.t, h = ey(st, 'hazir', .5);
  R.havuz(1330, 880, 900, { kar: .45, isi: .22, renk: '255,190,110', parla: { x: 1330, y: 880, r: 90, a: .5 * h } });
  R.kat(0, .2, 0); R.tonGrad(YOL.rect(-800, -600, 3600, 1300), .22, .44, -100, 560); R.resim('gok', null, YOL.rect(-800, -600, 3600, 1200), [-800, -400, 3600, 1100], { mod: 'multiply', a: .3 });
  R.kat(1, .35, 0); for (const [a, b, hh, tt] of [[-200, 500, 110, 7], [900, 1500, 130, 8]]) yanginY(R, a, b, 560, hh, t, tt);
  { const r = rng(9); R.koyu(YOL.P(q => { q.moveTo(-800, 640); let x = -800; while (x < 2800) { const bw = 60 + r() * 120, bh = 20 + r() * 60; q.lineTo(x, 580 - bh); if (r() < .5) q.lineTo(x + bw * .5, 580 - bh - bw * .14); q.lineTo(x + bw, 580 - bh); x += bw; } q.lineTo(2800, 640); q.closePath(); }), { pay: 2, payA: .3 }); }
  BIZ.duman(R, 640, 560, .6, t, 3); R.sis(.35, '190,170,140');
  R.kat(2, .6, 0); R.tonGrad(YOL.rect(-800, 600, 3600, 900), .5, .36, 600, 1100); for (const [x, s2] of [[300, .8], [1200, .9]]) for (let i = 0; i < 12; i++) R.ates(YOL.ell(x + Math.sin(t * 2 + i) * 14, 620 + i * 22 + i * i, Math.max(6, (80 - i * 4) * s2), 2.6), .5, { a: Math.max(0, .7 - i * .05) });
  R.kat(3, .75, .5); GEMI.ciz(R, 380, 640, 80, t, { f: 1 }); GEMI.ciz(R, 820, 650, 95, t, { f: 1 });
  R.kat(4, 1, .6); R.ton(YOL.poly([[1180, 900], [2400, 900], [2400, 1400], [1100, 1400]]), .3, 1, { kw: 5 }); R.ton(YOL.rect(1180, 900, 1300, 16), .46, 1, { kenar: false });   // taş rıhtım
  R.kat(5, 1, .7); GEMI.ciz(R, 1040, 840, 210, t, { f: 1, iskele: h, iskeleX: 130, iskeleL: 260 });
}, { hazir: [1.5, [1300, 480, 560, 420]] }, [[0, { x: 900, y: 560, z: 1.0 }], [2.3, { x: 1020, y: 560, z: 1.02 }]]);

// P003 (5,0-11,8) geniş → orta: konsey odası, kapak A
const P3 = { jx: 560, tx0: 1470, tx1: 1380 };
pa('P003', 5.0, 'genis', (R, st) => { const t = st.t, k = ey(st, 'kacis', .5), b = ey(st, 'bir', .8, E.out2), s = ey(st, 'soz', .3), ka = ey(st, 'karisi', .8);
  const tx = lerp(P3.tx0, P3.tx1, b);
  R.havuz(lerp(1300, 1050, ka), 470, lerp(520, 980, ka), { kar: .62, isi: .18, renk: '255,222,170', kat: 2, parla: { x: tx - 20, y: 470, r: 110, a: .45 * b } }); R.kenarIsik({ katlar: [3], d: 4, r: 900, a: .2 + .7 * b, x: 1250, y: 300 });
  R.kat(0, .6, 0); BIZANS.oda(R, t, { zy: 900, tohum: 9 });
  pencere(R, t, 1060, 230, 1440, 780, { kat: 1, p: .6 });
  R.kat(2, .85, .5); BIZANS.sutun(R, 1000, 905, 190, 110); BIZANS.sutun(R, 1500, 905, 190, 110); BIZANS.perde(R, 1560, 1900, 200, 900, t, { bag: 1620, v: .66 });
  // taht ve Jüstinyen (derinde, küçük), iki danışman
  const JS = 420, oy = 870 - .3 * JS * KISI.yt('boyK', JUST.yas) + 10; BIZANS.taht(R, P3.jx, 900, .75, oy, 1);
  R.kat(3, .85, .7); just(R, { x: P3.jx, y: 870, boy: JS, f: 1, poz: 'otur', basEgim: s > .5 ? -.06 : .06 }, ka);
  for (const [x, i] of [[360, 0], [790, 1]]) R.kisi({ ...DAN, yas: .6 + i * .15, x, y: 900, boy: 440 - i * 16, f: s > .5 ? 1 : (i ? -1 : 1), basEgim: .05, golge: false });
  // alçak sehpa: kapalı sandık + katlı harita (üst kıvrımı `kaçış`ta ışık alır)
  R.kat(4, 1, .8); R.ton(YOL.rect(820, 930, 300, 18), .4, 1, { kw: 3 }); R.ton(YOL.rect(840, 948, 14, 70), .34, 1, { kenar: false }); R.ton(YOL.rect(1086, 948, 14, 70), .34, 1, { kenar: false });
  R.ton(YOL.rect(850, 872, 110, 58), .3, 1, { kw: 3 }); R.ton(YOL.poly([[990, 930], [1100, 930], [1092, 912], [998, 912]]), .62, 1, { kw: 3 }); R.ton(YOL.poly([[998, 912], [1092, 912], [1086, 904], [1004, 904]]), lerp(.6, .8, k), 1, { kenar: false });
  R.kat(5, 1, .9); theo(R, { x: tx, y: 905, boy: 640, f: -1, poz: b > 0 && b < 1 ? 'yuru' : 'dur', faz: b * .5, go: Math.sin(b * Math.PI), ruzgar: .2 * Math.sin(t * .9) }, 0, false);
}, { kacis: [.8, [990, 890, 120, 50]], bir: [2.5, [1300, 260, 260, 660]], soz: [3.7, [300, 380, 560, 520]], karisi: [6.0, [400, 380, 400, 520]] },
  [[0, { x: 960, y: 560, z: .98 }], [3.4, { x: 1130, y: 520, z: 1.3 }], [3.7, { x: 1140, y: 520, z: 1.32 }, E.out3], [6.8, { x: 1140, y: 520, z: 1.33 }]]);

// P005 (11,8-14,0) geniş: iki sütunun arasından; vela panoları iki yanı örter; pencere önünde küçük, arkadan ışıklı Theodora; `sahne`de velalar perde gibi açılır
pa('P005', 11.8, 'genis', (R, st) => { const t = st.t, s = ey(st, 'sahne', .6);
  R.havuz(960, 760, lerp(420, 900, s), { kar: .7, isi: .22, renk: '255,226,180', kat: 3 }); R.kenarIsik({ katlar: [3], d: 5, r: 700, a: 1, x: 960, y: 380 });
  R.kat(0, .5, 0); BIZANS.oda(R, t, { zy: 900, tohum: 9 }); pencere(R, t, 760, 160, 1160, 860, { kat: 1, p: .5, sis: .55 });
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
  R.kat(0, .5, 0); BIZANS.oda(R, t, { zy: 1300, tohum: 4 }); pencere(R, t, 1180, 40, 1720, 980, { kat: 1, p: .55, gemi: false, sis: .5 });
  R.kat(2, .8, .4); BIZANS.perde(R, 1760, 2200, 0, 1300, t, { bag: 1800, v: .64 });
  R.kat(3, 1, .9); theo(R, { x: 980, y: 1460, boy: 1150, f: iki > .5 ? -1 : 1, basEgim: .04, ruzgar: .15 * Math.sin(t * .8) }, th, th > 0);
}, { theodora: [.8, [660, 120, 640, 900]], iki: [4.4, [800, 120, 360, 320]] }, [[0, { x: 960, y: 560, z: 1.0 }], [5.2, { x: 980, y: 560, z: 1.06 }]], undefined,
  (ctx, st) => { const ta = st.at + 1.8; if (st.t < ta || st.t > ta + 3.0) return; const u = clamp((st.t - ta) / .18), a = clamp((ta + 3.0 - st.t) / .2), sc = lerp(1.35, 1, E.out2(u));
    ctx.save(); ctx.globalAlpha = a; ctx.translate(700, 170); ctx.rotate(-.04); ctx.scale(sc, sc); const s = 'KONSTANTİNOPOLİS · 532'; ctx.font = '400 112px "Bebas Neue"'; ctx.letterSpacing = '4px'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    const w = ctx.measureText(s).width + 80; ctx.strokeStyle = 'rgba(236,226,204,.92)'; ctx.lineWidth = 5; ctx.strokeRect(-w / 2, -85, w, 170); ctx.lineWidth = 2; ctx.strokeRect(-w / 2 + 12, -73, w - 24, 146);
    ctx.fillStyle = 'rgba(236,226,204,.95)'; ctx.shadowColor = 'rgba(0,0,0,.5)'; ctx.shadowBlur = 18; ctx.fillText(s, 0, 4); ctx.restore(); });

// P007a (19,2-24,6) geniş, tepeden: Hipodrom; `Hipodrom'da` duman çekilir; `binlerce` sıralar dolar; `ölecek` tek küme kaldırılır (taban izi)
const KUMELER = (() => { const r = rng(5), out = []; for (let i = 0; i < 16; i++) { const x = 420 + (i % 8) * 140 + (r() - .5) * 60, y = 470 + Math.floor(i / 8) * 190 + (r() - .5) * 30; out.push({ ...HIPO.kume(x, y, 5 + Math.floor(r() * 4), 7, 50 + i), x }); } return out; })();
const ORTA = HIPO.kume(560, 690, 7, 7.5, 777);
const IZ = { solar: true, cik: 380, izKat: 1, izP: .55, ustKat: 6, vIz: .88, izA: .9, izBlur: 2, pay: 2 };
pa('P007a', 19.2, 'genis', (R, st) => { const t = st.t, h = ey(st, 'hipodrom', .8), b = ey(st, 'binlerce', .6), o = ey(st, 'olecek', 1.1, E.lin);
  R.havuz(760, 420, 1100, { kar: .35, isi: .12, renk: '255,226,180' }); R.kenarIsik({ katlar: [2, 4, 6], d: 3, r: 1400, a: .6, x: 300, y: -300 });
  HIPO.tepe(R, t, { tribun: 'dolu', ekSira: b });
  R.kat(4, .62, .7); for (const K of KUMELER.slice(0, 5)) R.koyu({ l: K.paths }, { pay: 2, payA: .4 });
  if (o <= 0) { R.kat(4, .62, .7); R.koyu({ l: ORTA.paths }, { pay: 2, payA: .4 }); } else KAGIT.kaldir(R, ORTA.paths, ORTA.taban, o, { ...IZ, izYol: ORTA.iz });
  R.kat(5, .7, 0); HIPO.dumanPerde(R, t, 380, 820, 1 - h * .85);
}, { hipodrom: [1.5, [300, 380, 1300, 460]], binlerce: [2.8, [400, 260, 1200, 120]], olecek: [4.0, [480, 560, 160, 160]] },
  [[0, { x: 900, y: 520, z: .9 }], [1.1, { x: 900, y: 540, z: .96 }], [3.7, { x: 880, y: 560, z: 1.02 }], [5.4, { x: 870, y: 570, z: 1.04 }]]);
// P007b (24,6-27,6) ayrıntı: aynı kadraj içeri itilmiş; `ölenlere`de duman şeridi çekilir, iz açılır
pa('P007b', 24.6, 'ayrinti', (R, st) => { const t = st.t, d = ey(st, 'olenlere', .8);
  R.havuz(560, 640, 600, { kar: .3, isi: .1, renk: '255,226,180' });
  HIPO.tepe(R, t, { tribun: 'dolu', p1: true });
  KAGIT.kaldir(R, ORTA.paths, ORTA.taban, 1, { ...IZ, izP: 1, izYol: ORTA.iz });
  R.kat(5, 1, 0); HIPO.dumanPerde(R, t * .4, 630, 720, 1 - d, 9);
}, { olenlere: [1.5, [500, 620, 120, 100]] }, [[0, { x: 560, y: 668, z: 3.6 }], [3, { x: 560, y: 668, z: 3.9 }]]);

// P008 (27,6-31,3) yakın, nesne: iskele ucu, pruva, direk, eğik serende sarılı yelken; `gemiye`de bağ çözülür; `biner`de iskele dalgayla kalkıp iner; sonda 0,6 sn sessizlik
pa('P008', 27.6, 'yakin', (R, st) => { const t = st.t, g = ey(st, 'gemiye', .5), b = ey(st, 'biner', .7, E.lin), bk = Math.sin(b * Math.PI);
  R.havuz(1100, 500, 1100, { kar: .45, isi: .18, renk: '255,196,130' });
  R.kat(0, .2, 0); R.tonGrad(YOL.rect(-800, -600, 3600, 1300), .24, .46, -100, 700); R.resim('gok', null, YOL.rect(-800, -600, 3600, 1300), [-800, -400, 3600, 1100], { mod: 'multiply', a: .3 });
  R.kat(1, .35, 0); yanginY(R, -100, 600, 700, 100, t, 9); { const r = rng(2); R.koyu(YOL.P(q => { q.moveTo(-800, 760); let x = -800; while (x < 2800) { const bw = 60 + r() * 120, bh = 20 + r() * 50; q.lineTo(x, 720 - bh); if (r() < .5) q.lineTo(x + bw * .5, 720 - bh - bw * .14); q.lineTo(x + bw, 720 - bh); x += bw; } q.lineTo(2800, 760); q.closePath(); }), { pay: 2, payA: .3 }); }
  for (const [gx, gs] of [[300, 60], [560, 70], [760, 55]]) GEMI.ciz(R, gx, 760, gs, t, { pay: 2 }); R.sis(.45, '190,170,140');
  R.kat(2, .6, 0); R.tonGrad(YOL.rect(-800, 760, 3600, 800), .5, .38, 760, 1100); for (let i = 0; i < 10; i++) R.ates(YOL.ell(400 + Math.sin(t * 2 + i) * 14, 780 + i * 20 + i * i, Math.max(6, 60 - i * 4), 2.6), .5, { a: Math.max(0, .7 - i * .06) });
  R.kat(4, 1, .8); GEMI.ciz(R, 1180, 1030, 290, t, { f: 1, gevsek: g, iskele: 1, iskeleKalk: bk, iskeleX: -60, iskeleL: 190 });
}, { gemiye: [1.5, [880, 0, 900, 420]], biner: [2.1, [960, 760, 620, 320]] }, [[0, { x: 1000, y: 560, z: 1.0 }], [3.7, { x: 1040, y: 580, z: 1.05 }]]);

// ═══ B. Kumda üç kız ═══
// P009 (sayfa çevrilir 30,85-31,3; 31,3-34,3) geniş, tepeden: tribün dolu ama soluk; boş kum; üç küçük oturan figür; `yıl`da gölgeler uzar; `önce`de kamera onlara iter
const UC = [[850, 712], [905, 718], [960, 712]];
const KIZ = { cins: 'k', yas: 0, donem: 'cocuk' };
pa('P009', 30.85, 'genis', (R, st) => { const t = st.t, g = ey(st, 'yil', .8);
  R.havuz(905, 600, 900, { kar: .3, isi: .12, renk: '255,230,190' }); R.kenarIsik({ katlar: [4], d: 2, r: 900, a: .7, x: 500, y: 300 });
  HIPO.tepe(R, t, { tribun: 'soluk' });
  R.kat(4, .62, .4); const gr = R.g(); gr.save(); gr.fillStyle = 'rgba(40,26,14,.55)'; for (const [x, y] of UC) { const L = 64 * (.3 + 2.4 * g); gr.beginPath(); gr.ellipse(x + L * .55, y + 4, L * .62, 6.4, .12, 0, TAU); gr.fill(); } gr.restore();
  for (const [x, y] of UC) R.kisi({ ...KIZ, x, y, boy: 110, f: x < 900 ? 1 : -1, poz: 'otur', golge: false });
}, { yil: [1.25, [860, 690, 260, 50]], once: [2.55, [780, 600, 260, 160]] },
  [[0, { x: 900, y: 560, z: .95 }], [.9, { x: 902, y: 600, z: 1.0 }], [2.2, { x: 905, y: 640, z: 1.06 }], [2.55, { x: 905, y: 690, z: 1.9 }, E.out3], [3.45, { x: 905, y: 700, z: 2.2 }]], { type: 'zaman', dur: .45 });
// P010 (34,3-39,1) orta, kum düzeyi: üç kız kumda oturuyor (bacaklar kumun önünde), çelenk kuşakları; dolu ama soluk tribün; `üç`te alçak güneş, `kız`da çelenkler ışık alır
function celenk(R, k, a) { const [bx, by] = k.bas, r = k.boy * .066, q = []; for (let i = 0; i < 9; i++) { const u = i / 8, x = bx + (u - .5) * r * 1.6, y = by - r * .55 + Math.pow(Math.abs(u - .5), 1.5) * r * .7; q.push(YOL.ell(x, y, r * .2, r * .11, (u - .5) * 1.4)); }
  R.ton({ l: q }, lerp(.34, .74, a), 1, { kenar: false }); for (const p of q) R.ton(p, lerp(.34, .74, a), 1, { kenar: false }); }
pa('P010', 34.3, 'orta', (R, st) => { const t = st.t, u = ey(st, 'uc', .6), k2 = ey(st, 'kiz', .5);
  R.havuz(700, 520, 1100, { kar: lerp(.62, .35, u), isi: lerp(.05, .2, u), renk: '255,214,160' }); R.kenarIsik({ katlar: [2], d: 5, r: 1500, a: lerp(.1, .95, u), x: -200, y: 560 });
  HIPO.kumDuzey(R, t, { tribun: 'soluk', zy: 600 });
  R.kat(2, 1, .8); const ks = [[680, 1, .02], [960, -1, -.05], [1240, -1, .04]].map(([x, f, be]) => R.kisi({ ...KIZ, x, y: 980, boy: 620, f, poz: 'otur', basEgim: be, golge: false }));
  R.kat(3, 1, 0); for (const p of ks) { const [bx, by] = p.bas, r = p.boy * .066; const q = []; for (let i = 0; i < 9; i++) { const v = i / 8; q.push(YOL.ell(bx + (v - .5) * r * 1.9, by - r * .55 + Math.pow(Math.abs(v - .5), 1.5) * r * .8, r * .3, r * .16, (v - .5) * 1.4)); } for (const e of q) R.ton(e, lerp(.3, .86, k2), 1, { kenar: false }); }
  R.kat(4, 1.05, .5); R.ton(YOL.sp([[-400, 900], [300, 885], [900, 895], [1500, 882], [2400, 896], [2400, 1400], [-400, 1400]], true, .8), .72, 1, { kw: 4 });   // ön kum (bacaklar kumun önündeki tümseğin arkasında değil: düz kum şeridi)
  R.kat(5, 1.1, 0); HIPO.kumTozu(R, t, 760, 980, .5);
}, { uc: [2.1, [520, 560, 860, 360]], kiz: [3.4, [560, 460, 820, 180]] }, [[0, { x: 960, y: 600, z: 1 }], [4.8, { x: 960, y: 610, z: 1.06 }]]);
