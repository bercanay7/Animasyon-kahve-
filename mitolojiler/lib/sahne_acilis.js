// Açılış pilotu (sessiz, ~27 sn): 1) güvercin gider ve döner  2) kil tablet  3) kuzgun yer değiştirir. Metin geçici, seslendirme yok.
'use strict';
const P15 = t => Math.floor(t * 15 + 1e-6) / 15;
const ALT = [[.2, 2.9, 'Bir kuş bıraktılar.'], [3.3, 5.2, 'Kuş geri döndü.'], [5.5, 7, 'Sevindin mi?'], [7.3, 9.6, 'Sevinme. Konacak yer bulamamış.'],
  [10.6, 13.2, 'Bunu kile yazdılar. Önce güvercin.'], [13.3, 14.8, 'Sonra kırlangıç.'], [15, 17.6, 'Sonra kuzgun. O dönmedi.'],
  [18.4, 20.9, 'Başka bir kitapta, başka bir gemide'], [21, 23.4, 'aynı kuzgun en başta.'], [24, 26.8, 'Kuşların yerini kim değiştirdi?']];
const alt = (ctx, st) => { for (const [a, b, s] of ALT) if (st.t >= a && st.t < b) { ctx.save(); ctx.font = '700 62px "Cormorant Garamond"'; ctx.textAlign = 'center'; ctx.lineJoin = 'round'; ctx.strokeStyle = 'rgba(14,10,8,.85)'; ctx.lineWidth = 12; ctx.fillStyle = '#f4ead2'; ctx.strokeText(s, W / 2, 1000); ctx.fillText(s, W / 2, 1000); ctx.restore(); } };
function gokDeniz(R, t, o = {}) {      // gök, bulutlar ve arkadaki deniz (kat 0–3)
  const x0 = o.x0 ?? -1400, x1 = o.x1 ?? 4600, dy = o.dy || 0;
  R.kat(0, .12, 0); PR.serit(R, o.gok || 'gok_k', -700, -330, 2.3, x0, x1);
  R.kat(1, .3, .7); for (const [ad, x, y, s, v] of [['bulut_a', 300, 190, .62, 7], ['bulut_c', 1330, 170, .8, 10], ['bulut_a', 1930, 230, .5, 8], ['bulut_b', 2500, 170, .8, 12], ['bulut_c', 3000, 210, .7, 9]]) PR.koy(R, ad + (o.bulut || '_k'), x - v * t, y + dy, { s, sx: x > 1800 ? -1 : 1 });
  R.kat(2, .55, .8); PR.serit(R, 'deniz_1', 14 * Math.sin(t * 1.1) - 300, (o.ufuk ?? 610) + 5 * Math.cos(t * 1.1), .8, x0, x1);
}
function onDeniz(R, t, o = {}) { const x0 = -1400, x1 = 4600, y = o.y ?? 0;
  R.kat(5, 1, 1); PR.serit(R, 'deniz_2', 26 * Math.sin(t * 1.35 + 1) - 500, 742 + y + 11 * Math.cos(t * 1.35 + 1), .9, x0, x1);
  if (o.on !== false) { R.kat(7, 1.3, 1); PR.serit(R, 'deniz_3', 44 * Math.sin(t * 1.5 + 2.4) - 900, 872 + y * 1.3 + 15 * Math.cos(t * 1.5 + 2.4), 1.05, x0, x1); } }
// gemi: yalpalar; pencere (kapi) dünyada nerede, onu da verir
const GEM = { x: 800, y: 775, s: .5 };
function gemi(R, t, k = GEM) { const r = .022 * Math.sin(t * 1.35 + .4) - .012, y = k.y + 9 * Math.sin(t * 1.35), J = PR.J.gemi; PR.koy(R, 'gemi', k.x, y, { s: k.s, r, d: 'su' });
  const yer = ad => { const d = [(J[ad][0] - J.su[0]) * k.s, (J[ad][1] - J.su[1]) * k.s], q = rot(d, r); return [k.x + q[0], y + q[1]]; }; return { kapi: yer('kapi'), cati: yer('cati2') }; }
const bez = (a, b, c, d, u) => { const v = 1 - u; return [0, 1].map(i => v * v * v * a[i] + 3 * v * v * u * b[i] + 3 * v * u * u * c[i] + u * u * u * d[i]); };
// ── 1. Gidiş ve dönüş (tek çekim) ──
plan('A1', 0, 'genis', (R, st) => { const t = st.t, tp = P15(t);
  R.palet('krem'); R.havuz(1000 + 1500 * E.sine(clamp(t / 5)) * (1 - E.sine(clamp((t - 5.2) / 3.2))), 520, 1100, { kar: .5, isi: .16, renk: '255,214,150' }); gokDeniz(R, t); R.kat(4, 1, 1); const y = gemi(R, tp); onDeniz(R, t);
  // yol: pencereden kameraya doğru büyüyerek çıkar, açıkta süzülür, döner, çatıya konar
  const a = y.kapi, c = [2560, 380], s = kf(tp, [[0, .04], [1.1, .3, E.out2], [4.6, .36], [7.4, .26], [8.6, .13, E.io2]]); let p, yon = -1, don = 1, w = PR.cirp(tp, 3.1), r = 0;
  if (tp < 4.5) { const u = E.io2(clamp(tp / 4.5)) * .55 + .45 * clamp(tp / 4.5); p = bez(a, [a[0] + 260, a[1] - 330], [1900, 500], c, u); r = kf(tp, [[0, -.5], [1.2, -.15], [2.6, .1], [4.5, -.12]]); if (tp > 2.5 && tp < 3.5) w = .55 + .1 * Math.sin(tp * 5); }
  else { const b = [y.cati[0], y.cati[1] - 34], u = E.io2(clamp((tp - 5.2) / 3.4)); don = kf(tp, [[4.5, 1], [5.2, -1, E.io2]]); p = bez([c[0] + 40 * Math.sin(clamp((tp - 4.5) / .7) * PI), c[1]], [2100, 200], [1300, 160], b, u); r = kf(tp, [[4.5, .12], [5.2, .12], [7.6, .1], [8.6, 0]]); w = tp > 8.6 ? -.2 : tp > 7.7 ? PR.cirp(tp, 4.4) : PR.cirp(tp, 2.6); }
  R.kat(6, 1, .6); if (tp > 8.6) PR.koy(R, 'guvercin_govde', p[0], p[1], { s: .13, d: 'orta' }), PR.koy(R, 'guvercin_ust', p[0] - 8, p[1] - 4, { s: .115, d: 'kok', sy: .42, r: .12 }); else PR.guvercin(R, p[0], p[1], w, { s, yon, don, r: r * don });
}, { kam: [[0, { x: 1090, y: 520, z: 3.1 }], [1.5, { x: 1010, y: 520, z: 1.12 }, E.io2], [4.3, { x: 2330, y: 450, z: 1.15 }, E.io2], [5.3, { x: 2380, y: 430, z: 1.35 }], [8.3, { x: 900, y: 500, z: 1.5 }, E.io2], [9.8, { x: 850, y: 520, z: 1.7 }]], ust: alt });
// ── 2. Tablet ──
plan('A2', 9.8, 'yakin', (R, st) => { const t = st.t, tp = P15(t), l = st.lt;
  R.palet('gece'); gokDeniz(R, t, { gok: 'gok_t', bulut: '_t', dy: 40 }); R.havuz(960, 480, 820, { kar: .72, isi: .2, renk: '255,190,120' });
  R.kat(4, 1, 1); const n = PR.TAB || 0, k = clamp(Math.floor((tp - st.at) * 15), 0, Math.max(0, n - 1)), ty = kf(tp, [[st.at, 900], [st.at + 1.6, 0, E.out3]]) + 5 * Math.sin(t * 1.35), ad = n ? 'tab' + k : 'tablet_son', im = PR.IM[ad];
  const S0 = im ? 860 / im.height : 1, X = 960, Y = 470 + ty; if (im) PR.koy(R, ad, X, Y, { s: S0 });
  const T = PR.KUS; if (T && l > 1.6) { const c = PR.g(R); for (const [n2, a] of [['guvercin', .9 + 1], ['kirlangic', 3.7]]) for (const kt of T[n2] || []) { const u = clamp((l - a) / .35); if (u <= 0) continue; const x = X + (kt[0] - .5) * im.width * S0, y = Y + (kt[1] - .5) * im.height * S0; R.isik(x, y, 90 * (.8 + .2 * u), .75 * u * (.85 + .15 * Math.sin(t * 9 + x))); } }
  onDeniz(R, t, { y: 40 });
  R.kat(6, 1.05, .8); const uc = (a, sure, yol, kus) => { const u = (tp - st.at - a) / sure; if (u > 0 && u < 1) { const p = yol(u); kus(p[0], p[1], u); } };
  uc(1.9, 1.7, u => bez([900, 420], [500, 60], [-60, 250], [60, 560], u).map((v, i) => v), (x, y, u) => PR.guvercin(R, x, y, PR.cirp(tp, 3.2), { s: .1 + .2 * Math.sin(u * PI * .6), yon: 1, r: .1 }));
  uc(3.7, 1.35, u => bez([1050, 480], [1500, 80], [1990, 60], [1720, 560], u), (x, y, u) => PR.kirlangic(R, x, y, PR.cirp(tp, 5), { s: .1 + .28 * u, yon: -1, don: 1, r: .5 * u }));
  uc(5.3, 2.6, u => bez([960, 560], [760, 330], [900, 250], [1500, -420], E.in2(u) * .4 + u * .6), (x, y, u) => PR.kuzgun(R, x, y, PR.cirp(tp, 2.3), { s: .16 + 1.5 * u * u, r: -.12 * u }));
}, { kam: [[9.8, { x: 960, y: 560, z: 1 }], [12, { x: 960, y: 500, z: 1.12 }], [15, { x: 960, y: 480, z: 1.22 }], [17.8, { x: 960, y: 500, z: 1.1 }]], ust: alt });
// ── 3. İki deniz, bir kuzgun ──
function kutuGemi(R, t, x, y, s) { const c = PR.g(R), im = PR.IM.kutu_yuz; if (!im) return; const r = .03 * Math.sin(t * 1.3); c.save(); c.translate(x, y + 7 * Math.sin(t * 1.3 + .5)); c.rotate(r); c.scale(s, s);
  const cz = (m, kar) => { c.save(); c.transform(...m); c.drawImage(im, 0, 0, 500, 430); if (kar) { c.fillStyle = `rgba(16,10,6,${kar})`; c.fillRect(0, 0, 500, 430); } c.lineWidth = 5; c.strokeStyle = 'rgba(232,222,200,.75)'; c.strokeRect(0, 0, 500, 430); c.restore(); };
  cz([.62, -.22, 0, 1, 250, -430], .5); cz([1, 0, 0, 1, -250, -430], .06); c.fillStyle = 'rgb(120,96,70)'; c.strokeStyle = 'rgba(232,222,200,.8)'; c.lineWidth = 5; c.beginPath(); c.moveTo(-250, -430); c.lineTo(60, -540); c.lineTo(560, -540); c.lineTo(250, -430); c.closePath(); c.fill(); c.stroke(); c.restore(); }
plan('A3', 17.8, 'levha', (R, st) => { const t = st.t, tp = P15(t), l = st.lt; R.palet('sepya');
  R.kat(0, .2, 0); PR.serit(R, 'gok_t', -600, -500, 2.3, -1400, 3400);
  R.kat(1, .5, .8); PR.serit(R, 'deniz_1', 14 * Math.sin(t) - 300, 330, .8, -800, 2800); R.kat(2, 1, 1); kutuGemi(R, tp, 330, 420, .56); PR.serit(R, 'deniz_2', 20 * Math.sin(t * 1.3) - 500, 395 + 6 * Math.cos(t * 1.3), .8, -800, 2800);
  // alttaki dünya: ayrı bir yaprak, sağdan kayıp girer
  const gx = (1 - E.out3(clamp((l - .5) / .7))) * 2300; R.kat(3, 1, 1.4); const c = PR.g(R); if (gx < 2200) { const im = PR.IM.gok_p, P = new Path2D(), r = rng(5); P.moveTo(gx - 500, 1300); P.lineTo(gx - 500, 560); for (let x = -480; x < 2100; x += 26) P.lineTo(gx + x, 556 + 10 * noise1(x / 60, 3) + r() * 7); P.lineTo(gx + 2100, 1300); P.closePath();
      c.save(); c.strokeStyle = 'rgb(232,222,200)'; c.lineWidth = 16; c.stroke(P); c.clip(P); c.drawImage(im, gx - 520, 380, 3000, 900); c.restore(); }
  R.kat(4, 1, 1); if (gx < 2200) { gemi(R, tp, { x: gx + 1420, y: 930, s: .36 }); PR.serit(R, 'deniz_3', gx + 24 * Math.sin(t * 1.4) - 1100, 905 + 7 * Math.cos(t * 1.4), .8, gx - 480, gx + 2300); }
  // kuşlar: üstte sıra güvercin, kırlangıç, kuzgun; kuzgun aşağıya, sıranın başına iner
  R.kat(6, 1, 1); const sus = a => Math.sin(tp * 2 + a) * 6, gir = (i) => E.outBack(clamp((l - .25 - i * .28) / .45));
  const X = [820, 1200, 1590]; if (gir(0) > 0) PR.guvercin(R, lerp(420, X[0], gir(0)), 230 + sus(0), PR.cirp(tp, 2.4), { s: .27, yon: -1 }); if (gir(1) > 0) PR.kirlangic(R, lerp(420, X[1], gir(1)), 240 + sus(1), PR.cirp(tp, 3.2), { s: .3, yon: -1 });
  const k = E.io3(clamp((l - 3.1) / 1.5)), kx = lerp(lerp(420, X[2], clamp(gir(2), 0, 2)), 250, k), ky = lerp(230 + sus(2), 730, k) - 90 * Math.sin(k * PI);
  if (gir(2) > 0 && k > 0) { const m = PR.g(R); m.save(); m.globalAlpha = .55; m.restore(); PR.koy(R, 'kuzgun_iz', X[2], 230, { s: .36, d: 'orta' }); }
  R.kat(7, 1, 1.2); if (gir(2) > 0) PR.kuzgun(R, kx, ky, PR.cirp(tp, k > 0 && k < 1 ? 3 : 2), { s: .36 + .2 * Math.sin(k * PI) });
  R.kat(6, 1, 1); for (let i = 0; i < 3; i++) { const v = clamp((l - 4.6 - i * .22) / .4), u = E.outBack(v); if (v > 0) PR.guvercin(R, lerp(1500, 620 + i * 250, u), 735 + sus(i + 4), PR.cirp(tp, 2.4, i * .3), { s: .17, yon: 1 }); }
}, { kam: [[17.8, { x: 960, y: 400, z: 1.18 }], [19.4, { x: 960, y: 540, z: 1 }], [20.8, { x: 960, y: 540, z: 1 }], [23.8, { x: 700, y: 600, z: 1.22 }]], ust: alt });
// ── 4. Kuzgun bize bakar ──
plan('A4', 23.8, 'yakin', (R, st) => { const t = st.t, tp = P15(t), l = st.lt; R.palet('gece'); gokDeniz(R, t, { gok: 'gok_t', bulut: '_t' }); onDeniz(R, t, { y: 90 }); R.havuz(760, 420, 900, { kar: .7, isi: .22, renk: '255,190,120' });
  R.kat(8, 1.1, 1.4); const x = kf(tp, [[23.8, 2300], [24.5, 1080, E.out3]]), r = kf(tp, [[24.3, .06], [24.9, -.05], [25.7, -.05], [25.95, .1, E.out3], [26.8, .08]]); PR.koy(R, 'kuzgun_bas', x, 620, { s: 1.0, r, sx: -1 });
}, { kam: [[23.8, { x: 960, y: 540, z: 1 }], [27, { x: 900, y: 500, z: 1.25 }, E.sine]], ust: alt });
