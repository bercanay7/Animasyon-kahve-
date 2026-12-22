// Açılış pilotu (sessiz, ~27 sn): 1) güvercin gider ve döner  2) kil tablet  3) kuzgun yer değiştirir. Metin geçici, seslendirme yok.
'use strict';
// Poz hızı: 0 = akıcı (her karede yeni poz; kullanıcının isteği, 22 Aralık: 60 kare/sn). ?poz=15 verilirse eski kesik kâğıt hissi (15 poz/sn).
const POZ_FPS = +new URLSearchParams(location.search).get('poz') || 0;
const P15 = t => POZ_FPS ? Math.floor(t * POZ_FPS + 1e-6) / POZ_FPS : t;
const cevir = (u, m = .5, en = .07) => { const v = clamp((m - u) / en, -1, 1); return Math.sign(v || 1) * Math.max(.22, Math.sin(Math.abs(v) * PI / 2)); };   // yön değişimi: kâğıt kuş kendi çevresinde döner
const ALT = [[.2, 2.6, 'Bir kuş bıraktılar.'], [3.6, 4.7, 'Kuş geri döndü.'], [4.8, 5.6, 'Sevindin mi?'], [5.7, 7.6, 'Sevinme. Konacak yer bulamamış.'], [8.5, 10.1, 'Bu kuşu tanıyorsun.'],
  [10.9, 12.7, 'Nuh’u düşündün. Bu Nuh değil.'], [12.9, 14.2, 'Kilde önce güvercin.'], [14.3, 15.6, 'Sonra kırlangıç.'], [15.9, 18.4, 'Sonra kuzgun. O dönmedi.'],
  [20.2, 22.6, 'Şimdi Nuh’un gemisi.'], [23.2, 25.5, 'Kuzgun burada ilk sırada.'], [26.7, 29, 'Kırlangıç nereye gitti?']];
const alt = (ctx, st) => { for (const [a, b, s] of ALT) if (st.t >= a && st.t < b) { ctx.save(); ctx.font = '700 62px "Cormorant Garamond"'; ctx.textAlign = 'center'; ctx.lineJoin = 'round'; ctx.strokeStyle = 'rgba(14,10,8,.85)'; ctx.lineWidth = 12; ctx.fillStyle = '#f4ead2'; ctx.strokeText(s, W / 2, 1000); ctx.fillText(s, W / 2, 1000); ctx.restore(); } };
const kunye = (ctx, st, t0, s) => { const a = clamp((st.t - t0) / .3); if (a <= 0) return; ctx.save(); ctx.globalAlpha = a; ctx.font = '600 48px "Cormorant Garamond"'; ctx.textAlign = 'left'; ctx.fillStyle = 'rgba(16,11,8,.72)'; const w = ctx.measureText(s).width; ctx.fillRect(70, 66, w + 44, 72); ctx.fillStyle = '#eadfc4'; ctx.fillText(s, 92, 115); ctx.restore(); };
function gokDeniz(R, t, o = {}) {      // gök, bulutlar ve arkadaki deniz (kat 0–3)
  const x0 = o.x0 ?? -1400, x1 = o.x1 ?? 4600, dy = o.dy || 0;
  R.kat(0, .12, 0); PR.serit(R, o.gok || 'gok_k', -700, -330, 2.3, x0, x1);
  R.kat(1, .3, .7); for (const [ad, x, y, s, v] of [['bulut_a', 300, 190, .62, 7], ['bulut_c', 1330, 170, .8, 10], ['bulut_a', 1930, 230, .5, 8], ['bulut_b', 2500, 170, .8, 12], ['bulut_c', 3000, 210, .7, 9]]) PR.koy(R, ad + (o.bulut || '_k'), x - v * t, y + dy, { s, sx: x > 1800 ? -1 : 1 });
  R.kat(2, .55, .8); PR.serit(R, 'deniz_1', 14 * Math.sin(t * 1.1) - 300, (o.ufuk ?? 610) + 5 * Math.cos(t * 1.1), .8, x0, x1, 1, 'rgb(84,104,102)');
}
function onDeniz(R, t, o = {}) { const x0 = -1400, x1 = 4600, y = o.y ?? 0;
  R.kat(5, 1, 1); PR.serit(R, 'deniz_2', 26 * Math.sin(t * 1.35 + 1) - 500, 742 + y + 11 * Math.cos(t * 1.35 + 1), .9, x0, x1, 1, 'rgb(54,78,82)');
  if (o.on !== false) { R.kat(7, 1.3, 1); PR.serit(R, 'deniz_3', 44 * Math.sin(t * 1.5 + 2.4) - 900, 872 + y * 1.3 + 15 * Math.cos(t * 1.5 + 2.4), 1.05, x0, x1, 1, 'rgb(30,46,56)'); } }
// gemi: yalpalar; pencere (kapi) dünyada nerede, onu da verir
const GEM = { x: 800, y: 775, s: .5 };
function gemi(R, t, k = GEM) { const ad0 = k.ad || 'gemi'; const r = .022 * Math.sin(t * 1.35 + .4) - .012, y = k.y + 9 * Math.sin(t * 1.35), J = PR.J[ad0]; PR.koy(R, ad0, k.x, y, { s: k.s, r, d: 'su' });
  const golg = (kk) => { R.kat(kk, 1); const c = PR.g(R), gw = PR.IM[ad0].width * k.s * .5; c.save(); c.translate(k.x, k.y + 22); c.scale(1, .09); const q = c.createRadialGradient(0, 0, gw * .2, 0, 0, gw * 1.05); q.addColorStop(0, 'rgba(8,14,18,.46)'); q.addColorStop(.7, 'rgba(8,14,18,.24)'); q.addColorStop(1, 'rgba(8,14,18,0)'); c.fillStyle = q; c.fillRect(-gw * 1.1, -gw * 1.1, gw * 2.2, gw * 2.2); c.restore(); };
  const yer = ad => { const d = [(J[ad][0] - J.su[0]) * k.s, (J[ad][1] - J.su[1]) * k.s], q = rot(d, r); return [k.x + q[0], y + q[1]]; }; return { golg, kapi: yer('kapi') }; }
const bez = (a, b, c, d, u) => { const v = 1 - u; return [0, 1].map(i => v * v * v * a[i] + 3 * v * v * u * b[i] + 3 * v * u * u * c[i] + u * u * u * d[i]); };
// ── 1. Gidiş ve dönüş (tek çekim) ──
plan('A1', 0, 'genis', (R, st) => { const t = st.t, tp = P15(t);
  R.palet('krem'); R.havuz(1000 + 1500 * E.sine(clamp(t / 4)) * (1 - E.sine(clamp((t - 4.2) / 3.2))), 520, 1100, { kar: .5, isi: .16, renk: '255,214,150' }); gokDeniz(R, t); R.kat(4, 1, 1); const y = gemi(R, tp, { ad: 'eski_gemi', x: 760, y: 772, s: .62 }); onDeniz(R, t); y.golg(5);
  // yol: pencereden kameraya doğru büyüyerek çıkar, açıkta süzülür, döner, çatıya konar
  const a = y.kapi, c = [2560, 380], s = kf(tp, [[0, .05], [1.1, .32, E.out2], [3.6, .38], [7.4, .34]]); let p, yon = -1, don = 1, w = PR.cirp(tp, 3.1), r = 0;
  if (tp < 3.5) { const u = E.io2(clamp(tp / 3.5)) * .5 + .5 * clamp(tp / 3.5); p = bez(a, [a[0] + 260, a[1] - 330], [1900, 500], c, u); r = kf(tp, [[0, -.5], [1.1, -.15], [2.2, .1], [3.5, -.12]]); if (tp > 2.1 && tp < 2.9) w = .5 + .15 * Math.sin(tp * 6); }
  else { const v = clamp((tp - 3.5) / .7), u = E.io2(clamp((tp - 4) / 3.4)); don = v < .5 ? lerp(1, .34, v * 2) : lerp(-.34, -1, v * 2 - 1); p = bez([c[0] + 90 * Math.sin(v * PI), c[1] - 60 * Math.sin(v * PI)], [2100, 160], [1500, 160], [1080, 330], u); r = kf(tp, [[3.5, -.35], [4.2, .14], [7.4, .02]]); w = v < 1 ? .9 : PR.cirp(tp, 2.6); }
  R.kat(6, 1, .6); PR.guvercin(R, p[0], p[1], w, { s, yon, don, r: r * don });
}, { kam: [[0, { x: 800, y: 420, z: 2.7 }], [1.4, { x: 960, y: 520, z: 1.1 }, E.io2], [3.5, { x: 2360, y: 440, z: 1.2 }, E.io2], [4.3, { x: 2380, y: 420, z: 1.34 }], [7.4, { x: 1000, y: 470, z: 1.4 }, E.io2]], ust: alt });
// ── 1b. Gerçek nesneye dönüş: kesik güvercin iki bin dört yüz yıllık sikkedeki boşluğuna oturur ──
plan('A1b', 7.4, 'ayrinti', (R, st) => { const t = st.t, tp = P15(t), l = tp - st.at; R.palet('gece');
  R.kat(0, .2, 0); PR.serit(R, 'gok_k', -700, -330, 3.6, -1400, 3400); R.dolgu(YOL.rect(-400, -400, 2800, 2000), `rgba(18,14,12,${.93 * E.out2(clamp((t - st.at) / .5))})`);
  const X = 960, Y = 520, u = E.io3(clamp(l / 1.15)), K = E.io2(clamp((l - .6) / .5)), otur = l > 1.2, S = .8;
  R.kat(3, 1, 1.5); const sx = lerp(2500, X, E.out3(clamp(l / 1.0))), don = lerp(-1.5, 0, E.out3(clamp(l / 1.05))); const cev = E.in2(clamp((tp - st.at - 2.35) / .8)); PR.koy(R, otur ? 'sikke' : 'sikke_bos', sx, Y, { s: S, sx: Math.max(.03, Math.cos(cev * PI / 2)), r: don, d: 'kus' });
  if (!otur) { R.kat(6, 1, 1.2); PR.guvercin(R, lerp(1040, X, u), lerp(360, Y, u) - 120 * Math.sin(u * PI), PR.cirp(tp, 3) * (1 - K) + K, { s: lerp(.42, S * 1.06, E.out2(clamp(l / .95))) * (1 - .06 * K), yon: 1, kilit: K }); }
  else { const g = PR.g(R), v = clamp((t - st.at - 1.2) / 1.3), xs = lerp(300, 1700, E.io2(v)), gr = g.createLinearGradient(xs - 170, 200, xs + 170, 320); gr.addColorStop(0, 'rgba(255,246,224,0)'); gr.addColorStop(.5, 'rgba(255,246,224,.5)'); gr.addColorStop(1, 'rgba(255,246,224,0)');   // ışık gümüşün üstünden geçer
    g.save(); g.globalCompositeOperation = 'source-atop'; g.fillStyle = gr; g.fillRect(0, -100, 1920, 1300); g.restore(); }
  R.havuz(960, 480, 900, { kar: .55, isi: .1, renk: '255,214,170' });
}, { kam: [[7.4, { x: 960, y: 520, z: 1.05 }], [8.6, { x: 960, y: 520, z: 1.12 }, E.in2], [8.7, { x: 960, y: 520, z: 1.09 }], [10.6, { x: 960, y: 500, z: .84 }, E.io2]], ust: (ctx, st) => { alt(ctx, st); } });
// ── 2. Tablet ──
plan('A2', 10.6, 'yakin', (R, st) => { const t = st.t, tp = P15(t), l = st.lt;
  R.palet('gece'); gokDeniz(R, t, { gok: 'gok_t', bulut: '_t', dy: 40 }); R.havuz(960, 480, 820, { kar: .72, isi: .2, renk: '255,190,120' });
  R.kat(4, 1, 1); const n = PR.TAB || 0, k = clamp(Math.floor((tp - st.at) * 15), 0, Math.max(0, n - 1)), ty = kf(tp, [[st.at, 900], [st.at + 1.6, 0, E.out3]]) + 5 * Math.sin(t * 1.35), ad = n ? 'tab' + k : 'tablet_son', im = PR.IM[ad];
  const S0 = im ? 860 / im.height : 1, X = 960, Y = 470 + ty; if (im) PR.koy(R, ad, X, Y, { s: S0 });
  if (PR.KUS && im) for (const [n2, a] of [['guvercin', 2.0], ['kirlangic', 3.6]]) { const u = clamp((l - a) / .3); if (u > 0) { const q = PR.IM['isik_' + n2]; if (q) PR.koy(R, 'isik_' + n2, X, Y, { s: 860 / q.height, a: E.out2(u) * (.88 + .12 * Math.sin(t * 7 + a)) * (1 - .45 * clamp((l - a - 1.6) / .6)) }); } }   // işaretin kendisi yanar; kuzgunda işaret yok
  onDeniz(R, t, { y: 40 });
  R.kat(6, 1.05, .8); const uc = (a, sure, yol, kus) => { const u = (tp - st.at - a) / sure; if (u > 0 && u < 1) { const p = yol(u); kus(p[0], p[1], u); } };
  const yer = (ad, yed) => { const q = PR.KUS && PR.KUS[ad] && PR.KUS[ad][0]; return q && im ? [X + (q[0] - .5) * im.width * S0, Y + (q[1] - .5) * im.height * S0] : yed; };
  const don = (P0, rx, ry, yon) => u => [P0[0] + yon * rx * (1 - Math.cos(u * TAU)) / 2 * (1 + .25 * Math.sin(u * TAU)), P0[1] - ry * Math.sin(u * TAU) + 40 * Math.sin(u * PI)];
  const g0 = yer('guvercin', [900, 330]), k0 = yer('kirlangic', [1060, 480]);
  uc(2.1, 1.75, don(g0, 560, 190, -1), (x, y, u) => PR.guvercin(R, x, y, PR.cirp(tp, 3.2), { ek: '_t', s: .05 + .34 * Math.sin(u * PI), yon: 1, don: cevir(u), r: .1 }));
  uc(3.6, 1.5, don(k0, 600, 210, 1), (x, y, u) => PR.kirlangic(R, x, y, PR.cirp(tp, 5), { ek: '_t', s: .05 + .4 * Math.sin(u * PI), yon: -1, don: cevir(u), r: .3 * cevir(u) }));
  uc(5.2, 2.7, u => bez([960, 560], [560, 420], [900, 120], [2300, 60], E.in2(u) * .55 + u * .45), (x, y, u) => PR.kuzgun(R, x, y, PR.cirp(tp, 2.3), { u: PR.cirp(tp - .055, 2.3),  s: .1 + .75 * E.out2(u), r: -.3 * Math.sin(u * PI) }));
}, { kam: [[10.6, { x: 960, y: 560, z: 1 }], [12.2, { x: 960, y: 500, z: 1.1 }, E.io2], [12.9, { x: 900, y: 370, z: 1.62 }, E.io2], [14.0, { x: 880, y: 380, z: 1.66 }], [14.7, { x: 1080, y: 450, z: 1.66 }, E.io2], [15.6, { x: 1060, y: 470, z: 1.6 }], [16.9, { x: 960, y: 470, z: 1.04 }, E.io2], [18.6, { x: 975, y: 460, z: 1 }]], ust: alt });
// ── 3. İki deniz, bir kuzgun ──
plan('A3', 18.6, 'levha', (R, st) => { const t = st.t, tp = P15(t), l = st.lt; R.palet('sepya');
  const lp = tp - st.at, gel = E.out3(clamp((lp - 1.1) / .6)), git = E.in3(clamp((lp - 2.75) / .6)), kk = E.io3(clamp((lp - 2.4) / .8)), PS = .62; 
  R.kat(0, .2, 0); PR.serit(R, 'gok_t', -600, -500, 2.3, -1400, 3400);
  R.kat(1, .5, .8); PR.serit(R, 'deniz_1', 14 * Math.sin(t) - 300, 330, .8, -800, 2800); R.kat(2, 1, 1); const g1 = gemi(R, tp, { ad: 'eski_gemi_t', x: 330, y: 432, s: .4 }); PR.serit(R, 'deniz_2', 20 * Math.sin(t * 1.3) - 500, 395 + 6 * Math.cos(t * 1.3), .8, -800, 2800, 1, 'rgb(54,78,82)'); g1.golg(2);
  PR.serit(R, 'deniz_3', 26 * Math.sin(t * 1.4) - 900, 760 + 8 * Math.cos(t * 1.4), 1.05, -800, 2800, 1, 'rgb(30,46,56)');
  // alttaki dünya: ayrı bir yaprak, sağdan kayıp girer
  const gx = (1 - E.out3(clamp((l - 2.5) / .7))) * 2300; R.kat(3, 1, 1.4); const c = PR.g(R); if (gx < 2200) { const im = PR.IM.gok_p, P = new Path2D(), r = rng(5); P.moveTo(gx - 500, 1300); P.lineTo(gx - 500, 560); for (let x = -480; x < 2100; x += 26) P.lineTo(gx + x, 556 + 10 * noise1(x / 60, 3) + r() * 7); P.lineTo(gx + 2100, 1300); P.closePath();
      c.save(); c.strokeStyle = 'rgb(232,222,200)'; c.lineWidth = 16; c.stroke(P); c.clip(P); c.drawImage(im, gx - 520, 380, 3000, 900); c.restore(); }
  R.kat(4, 1, 1); if (gx < 2200) { if (kk >= 1) gemi(R, tp, { x: 1640, y: 925, s: .3 }); PR.serit(R, 'deniz_3', gx + 24 * Math.sin(t * 1.4) - 1100, 905 + 7 * Math.cos(t * 1.4), .8, gx - 480, gx + 2300, 1, 'rgb(30,46,56)'); }
  // gerçek taşbaskı (1857–72) masaya gelir, gemi onun içinden kesilip kalkar, sayfa çekilir
  if (gel > 0 && git < 1) { const px = lerp(2700, 1080, gel) - git * 200, py = 770 + git * 900, r = lerp(.12, -.025, gel) - git * .2, d = PR.J.tasbaski.gemi;
    R.kat(5, 1, 1.6); const c2 = PR.g(R), im = PR.IM.tasbaski; c2.save(); c2.translate(px, py); c2.rotate(r); c2.scale(PS, PS); c2.fillStyle = '#e9d9c4'; c2.fillRect(-im.width / 2 - 14, -im.height / 2 - 14, im.width + 28, im.height + 28); c2.drawImage(im, -im.width / 2, -im.height / 2);
      if (kk > 0) { const g2 = PR.IM.gemi, gs = 1800 / 3400 / PR.J.gemi.s; c2.translate(d[0] - im.width / 2, d[1] - im.height / 2); c2.drawImage(PR.IM.gemi_iz, -PR.J.gemi.su[0] * gs, -PR.J.gemi.su[1] * gs, g2.width * gs, g2.height * gs); } c2.restore();
    const q = rot([(d[0] - im.width / 2) * PS, (d[1] - im.height / 2) * PS], r); R._gemi0 = [px + git * 200 + q[0], 770 + q[1], r]; }
  if (kk > 0 && kk < 1 && R._gemi0) { const g0 = R._gemi0; R.kat(8, 1, 1.6); PR.koy(R, 'gemi', lerp(g0[0], 1640, kk), lerp(g0[1], 925, kk) - 70 * Math.sin(kk * PI), { s: lerp(1800 / 3400 / PR.J.gemi.s * PS, .3, kk), r: g0[2] * (1 - kk), d: 'su' }); }
  // kuşlar: üstte sıra güvercin, kırlangıç, kuzgun; kuzgun aşağıya, sıranın başına iner
  R.kat(6, 1, 1); const sus = a => Math.sin(tp * 2 + a) * 6, gir = (i) => E.outBack(clamp((l - .1 - i * .46) / .5));
  const X = [820, 1200, 1590]; if (gir(0) > 0) PR.guvercin(R, lerp(420, X[0], gir(0)), 230 + sus(0), PR.cirp(tp, 2.4), { ek: '_t', s: .27 * clamp(gir(0)), yon: -1 }); if (gir(1) > 0) { // kırlangıç aşağıdaki sıraya iner, güvercinlerle gemi arasında yer arar, bulamaz, düşer
    const in1 = E.io2(clamp((l - 5.25) / .75)), ara = clamp((l - 6) / .55), ds = clamp((l - 6.5) / .8), dq = ds * ds; if (ds < 1) PR.kirlangic(R, lerp(lerp(420, X[1], gir(1)), 1205, in1) + 26 * Math.sin(ara * TAU) * (1 - ds), lerp(240 + sus(1) * (1 - in1), 690, in1) - 60 * Math.sin(in1 * PI) + 560 * dq, ds > 0 ? lerp(PR.cirp(st.at + 6.5, 3.4), -.6, clamp(ds * 5)) : PR.cirp(tp, l > 5.25 ? 4.4 : 3.2), { ek: '_t', s: lerp(.3, .26, in1) * clamp(gir(1)), yon: -1, r: -.15 * Math.sin(ara * PI) + 2.3 * dq }); }
  const k = E.io3(clamp((l - 4.3) / 1.4)), kx = lerp(lerp(420, X[2], clamp(gir(2), 0, 2)), 250, k), ky = lerp(230 + sus(2), 730, k) - 90 * Math.sin(k * PI);
  if (gir(2) > 0 && k > 0) { const m = PR.g(R); m.save(); m.globalAlpha = .55; m.restore(); PR.koy(R, 'kuzgun_iz', X[2], 230, { s: .36, d: 'orta' }); }
  R.kat(7, 1, 1.2); if (gir(2) > 0) PR.kuzgun(R, kx, ky, PR.cirp(tp, k > 0 && k < 1 ? 3 : 2), { u: PR.cirp(tp - .055, k > 0 && k < 1 ? 3 : 2),  s: .42 * clamp(gir(2)) + .2 * Math.sin(k * PI), r: -.5 * Math.sin(k * PI) });
  R.kat(6, 1, 1); for (let i = 0; i < 3; i++) { const v = clamp((l - 4.75 - i * .13) / .4), u = E.outBack(v); if (v > 0) PR.guvercin(R, lerp(1450, [560, 742, 915][i], u), [742, 712, 752][i] + sus(i + 4), PR.cirp(tp, [2.5, 2.1, 2.8][i], i * .37), { s: [.21, .185, .2][i], yon: 1, r: [.03, -.08, .05][i] }); }
}, { kam: [[18.6, { x: 960, y: 400, z: 1.18 }], [19.8, { x: 960, y: 540, z: 1 }], [23.4, { x: 960, y: 540, z: 1 }], [25.9, { x: 985, y: 575, z: 1.07 }]], ust: (ctx, st) => { alt(ctx, st); } });
// ── 4. Kuzgun bize bakar ──
plan('A4', 25.9, 'yakin', (R, st) => { const t = st.t, tp = P15(t), l = st.lt; R.palet('gece'); gokDeniz(R, t, { gok: 'gok_t', bulut: '_t' }); onDeniz(R, t, { y: 90, on: false }); R.havuz(620, 420, 900, { kar: .7, isi: .22, renk: '255,190,120' });
  const SU = 862, KX = 430, du = clamp((l - .5) / .75), bat = E.in2(clamp((l - 1.55) / 1.15)), sp = (l - 1.22) / .8;
  if (du > 0 && bat < 1) { R.kat(6, 1, 1.2); PR.kirlangic(R, KX + 24 * Math.sin(du * 5) * (1 - du), lerp(-200, SU - 40, E.in2(du)) + (du >= 1 ? 16 * Math.sin((l - 1.25) * 7) * Math.exp(-(l - 1.25) * 2) : 0) + 360 * bat, du < 1 ? .3 : lerp(.3, -2.7, E.out2(clamp((l - 1.25) / .5))), { ek: '_t', s: .46, yon: -1, r: lerp(.4, 2.25, E.out2(du)) - .22 * bat }); }
  const deniz = yy => PR.serit(R, 'deniz_3', 44 * Math.sin(t * 1.5 + 2.4) - 900, yy + 13 * Math.cos(t * 1.5 + 2.4), 1.05, -1400, 4600, 1, 'rgb(30,46,56)'); R.kat(7, 1, 1); deniz(SU);
  if (sp > 0 && sp < 1) { const c = PR.g(R), y0 = SU + 34; c.save(); c.lineJoin = 'round';   // kâğıttan sıçrama: su hattında iki yana açılan dil dil köpük + halka
    if (Math.sin(clamp(sp * 1.1) * PI) > .1) { const rs = rng(23), P = new Path2D(), y1 = Math.sin(clamp(sp * 1.1) * PI), en = 120 + 130 * sp, N = 26; P.moveTo(KX - en, y0);   // gravür denizden yırtılmış tek parça taç: ortası çukur, uçları düzensiz
      for (let i = 0; i <= N; i++) { const q = i / N * 2 - 1, zarf = Math.pow(1 - Math.abs(q), .6) * (.35 + .65 * Math.min(1, Math.abs(q) * 2.6)); P.lineTo(KX + q * en * (1 + .18 * y1) + (rs() - .5) * 14, y0 - y1 * zarf * (120 + 150 * rs())); } P.lineTo(KX + en, y0); P.closePath();
      c.strokeStyle = 'rgb(232,224,204)'; c.lineWidth = 7; c.stroke(P); c.save(); c.clip(P); c.drawImage(PR.IM.deniz_1, 700, 60, 900, 260, KX - 330, y0 - 250, 660, 300); c.fillStyle = 'rgba(232,236,226,.34)'; c.fillRect(KX - 340, y0 - 320, 680, 340); c.restore();
      c.fillStyle = 'rgb(226,220,202)'; for (let i = 0; i < 9; i++) { const yn = i % 2 ? 1 : -1, v = 120 + 170 * rs(), z = (5 + 7 * rs()) * (1 - sp * .6), px = KX + yn * (50 + v * sp), py = y0 - 40 - (300 + 160 * rs()) * sp + 620 * sp * sp; if (py < y0) { c.beginPath(); c.ellipse(px, py, z * .7, z, yn * .4, 0, TAU); c.fill(); } } }
    for (let i = 0; i < 2; i++) { const s2 = clamp(sp * 1.2 - i * .22); if (s2 > 0) { c.strokeStyle = `rgba(230,224,206,${.7 * (1 - s2)})`; c.lineWidth = 7 * (1 - s2) + 2; c.beginPath(); c.ellipse(KX, y0 + 14, 90 + 260 * s2, 14 + 26 * s2, 0, 0, TAU); c.stroke(); } } c.restore(); }
  R.kat(8, 1.1, 1.4); const x = kf(tp, [[25.9, 2300], [26.6, 1290, E.out3]]), r = kf(tp, [[26.45, .16], [27.15, -.2, E.in2], [27.45, -.13, E.out2], [28.5, -.27, E.io2], [29, -.25]]); PR.koy(R, 'kuzgun_bas', x + 40, 690, { s: 1.16, r, sx: -1 }); { const c = PR.g(R), im = PR.IM.kuzgun_bas, kirp = tp > 27.25 && tp < 27.4; c.save(); c.translate(x + 40, 690); c.rotate(r); c.scale(-1.16, 1.16); c.translate(-im.width / 2, -im.height / 2); if (!kirp) { c.fillStyle = 'rgb(214,168,112)'; c.beginPath(); c.arc(505, 224, 27, 0, TAU); c.fill(); c.fillStyle = 'rgb(18,14,12)'; c.beginPath(); c.arc(509 + 5 * clamp((tp - 27.3) * 4), 228 + 5 * clamp((tp - 27.3) * 4), 18, 0, TAU); c.fill(); c.fillStyle = 'rgb(255,240,214)'; c.beginPath(); c.arc(517, 219, 5, 0, TAU); c.fill(); } c.restore(); }
}, { kam: [[25.9, { x: 960, y: 540, z: 1 }], [29, { x: 860, y: 570, z: 1.16 }, E.sine]], ust: alt });
