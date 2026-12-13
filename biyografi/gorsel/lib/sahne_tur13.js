// sahne_tur13.js: Theodora üslup kapısı (Fable ikinci okuması, merkezin Tur 13 isteği). 15 sn, sessiz.
// T1 orta: Bizans saray odasında Theodora ayakta; bir adım atar, öndeki kol mantonun altından çıkar (konuşma jesti).
// T2 yakın: baş ve omuz; stemma (diadem) alnın üstünde, tek merkez taş, kısa pendilia, geniş mücevher yaka; "başını kaldırır".
// T3 geniş: konsey (Prokopios, Savaşlar I.24: kaçma tartışması). Justinianus tahtta oturur (oturak altında, ayak taburede), iki danışman ayakta; Theodora öne çıkar, danışmanlar ona döner.
// Kurallar: tek doygun renk = Theodora'nın mantosu (vurgu); tek parlak nokta Theodora'da (havuz.parla); oda doygunluksuz; kesim payı ince (R.PAY_W), mimaride kenar yok.
'use strict';
const fT = t => (RESSAM && RESSAM.pozT ? RESSAM.pozT(t) : t);
const THEO = { cins: 'k', yas: .5, donem: '532', sapka: 'tac532', imza: 'manto', yaka: true, sac: 'topuz', vurgu: true };
const JUST = { cins: 'e', yas: .62, donem: '532', sapka: 'tac532', baston: false };
const DAN = { cins: 'e', yas: .7, donem: '532', baston: false };

plan('T1', 0, 'orta', (R, st) => {
  const t = st.t, ft = fT(t), s2 = { ...st, t: ft };
  const ad = EY(s2, 'adim', 1.3, E.io3), kc = EY(s2, 'kol', .6);
  const x = 1060 - ad * 90;
  R.PAY_W = 5; R.havuz(x, 520, 640, { kar: .5, isi: .2, renk: '255,222,170', kat: 1, t, parla: { x: x - 30, y: 400, r: 120, a: .4 } });
  R.kenarIsik({ katlar: [2], d: 4, r: 900, renk: '255,226,180', a: .8, x: x + 200, y: 200 });
  R.kat(0, .6, 0); BIZANS.oda(R, t, { zy: 900 });
  R.kat(1, .85, .6); BIZANS.sutun(R, 420, 905, 180, 120); BIZANS.sutun(R, 1640, 905, 180, 120); BIZANS.perde(R, 250, 600, 200, 900, t, { bag: 470, v: .72 });
  R.kat(2, 1, .9); BSET.parca(R, KISI.yap({ ...THEO, x, y: 900, boy: 640, f: -1, poz: ad > 0 && ad < 1 ? 'yuru' : 'dur', faz: ad * .5, go: Math.sin(ad * Math.PI), ruzgar: .3 * Math.sin(t * .9) }));   // v5b: kol mantonun altında kalır (çıkan ön kol 'sosis' okunuyordu)
  R.kat(3, 1.25, .5); BIZANS.sutun(R, 2010, 1000, -80, 170, { koyu: true });
}, { eylem: [{ at: 1.1, ad: 'adim', roiW: [880, 300, 300, 620] }, { at: 3.6, ad: 'kol', roiW: [880, 480, 220, 200] }],
  kam: [['lt:0', { x: 980, y: 560, z: 1.0 }], ['lt:5.4', { x: 940, y: 540, z: 1.08 }]] });

plan('T2', 5.4, 'yakin', (R, st) => {
  const t = st.t, ft = fT(t), s2 = { ...st, t: ft };
  const kal = EY(s2, 'bas', .8, E.io3);
  R.PAY_W = 7; R.havuz(980, 330, 700, { kar: .55, isi: .22, renk: '255,222,170', kat: 1, t, parla: { x: 860, y: 560, r: 200, a: .4 } });
  R.kenarIsik({ katlar: [2], d: 6, r: 1100, renk: '255,226,180', a: .85, x: 760, y: 80 });
  R.kat(0, .3, 0); R.ton(YOL.rect(-500, -400, 2900, 1900), .58, 1, { kenar: false }); for (let i = -1; i < 4; i++) { R.ton(YOL.rect(i * 620 + 40, 120, 580, 900), .64, 1, { kenar: false }); } R.sis(.25, '214,200,176');   // odanın levhaları yakında flu
  R.kat(1, .6, 0); BIZANS.sutun(R, 1560, 1300, 0, 260);
  R.kat(2, 1, .9); BSET.parca(R, KISI.yap({ ...THEO, x: 1000, y: 3300, boy: 3000, f: -1, basEgim: lerp(.16, -.04, kal), ruzgar: .2 * Math.sin(t) }));
}, { eylem: [{ at: 7.0, ad: 'bas', roiW: [700, 0, 560, 560] }],
  kam: [['lt:0', { x: 980, y: 520, z: 1.0 }], ['lt:4.6', { x: 980, y: 500, z: 1.06 }]] });

plan('T3', 10.0, 'genis', (R, st) => {
  const t = st.t, ft = fT(t), s2 = { ...st, t: ft };
  const one = EY(s2, 'one', 1.1, E.io3), don = EY(s2, 'don', .6), tx = 1460 - one * 120;
  R.PAY_W = 4; R.havuz(tx, 480, 560, { kar: .58, isi: .22, renk: '255,222,170', kat: 1, t, parla: { x: tx - 30, y: 400, r: 110, a: .4 } });
  R.kenarIsik({ katlar: [2, 3], d: 4, r: 900, renk: '255,226,180', a: .8, x: tx, y: 200 });
  R.kat(0, .6, 0); BIZANS.oda(R, t, { zy: 900, tohum: 9 });
  R.kat(1, .85, .5); BIZANS.sutun(R, 260, 905, 180, 110); BIZANS.sutun(R, 1840, 905, 180, 110); BIZANS.perde(R, 1700, 2100, 200, 900, t, { bag: 1830, v: .7 });
  // taht: arkalık → Justinianus → oturak önü + ayak taburesi (figür tahtta oturur, önünde asılı durmaz)
  const JX = 520, JS = 560, oy = 870 - .3 * JS * KISI.yt('boyK', JUST.yas) + 14;   // ayaklar taburede (y 870), oturak üstü kalça hizasında
  R.kat(2, 1, .9); BIZANS.taht(R, JX, 910, 1, oy, 1);
  BSET.parca(R, KISI.yap({ ...JUST, x: JX, y: 870, boy: JS, f: 1, poz: 'otur', basEgim: lerp(.06, -.06, don) }));
  for (const [x, k] of [[840, 0], [1060, 1]]) BSET.parca(R, KISI.yap({ ...DAN, yas: .6 + k * .15, x, y: 900, boy: 600 - k * 20, f: don > .5 ? 1 : -1, basEgim: .05 }));   // danışmanlar (aralıklı: değmez); don'da Theodora'ya döner
  R.kat(3, 1, 1); BSET.parca(R, KISI.yap({ ...THEO, x: tx, y: 900, boy: 620, f: -1, poz: one > 0 && one < 1 ? 'yuru' : 'dur', faz: one * .7, go: Math.sin(one * Math.PI), ruzgar: .25 }));
}, { eylem: [{ at: 10.6, ad: 'one', roiW: [1240, 280, 340, 640] }, { at: 12.2, ad: 'kol', roiW: [1240, 480, 200, 200] }, { at: 13.4, ad: 'don', roiW: [780, 300, 320, 620] }],
  kam: [['lt:0', { x: 960, y: 540, z: 1.0 }], ['lt:5', { x: 1000, y: 540, z: 1.05 }]] });
