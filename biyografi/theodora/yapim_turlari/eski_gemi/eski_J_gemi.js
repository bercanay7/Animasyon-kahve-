function J_gemi(R, x, y, s, t, f = 1, k = 0) { const P = J_P, X = v => x + v * s * f, Y = v => y - v * s, sal = Math.sin(t * 1.1) * 2 * s;
  const govde = P.sp([[X(-92), Y(30) + sal], [X(-90), Y(6)], [X(-60), Y(-6)], [X(60), Y(-6)], [X(104), Y(18)], [X(130), Y(58) + sal], [X(116), Y(52) + sal], [X(80), Y(30) + sal], [X(-86), Y(34) + sal]], true, .5);
  const dx = X(-8), dTop = Y(250), direk = P.poly([[dx - 3 * s, Y(30)], [dx + 3 * s, Y(30)], [dx + 2 * s, dTop], [dx - 2 * s, dTop]]);
  const s0 = [X(-120), Y(170)], s1 = [X(124), Y(345)], kl = 4 * s, n = [-(s1[1] - s0[1]), s1[0] - s0[0]], nl = Math.hypot(...n), nx = n[0] / nl * kl, ny = n[1] / nl * kl;
  const seren = P.poly([[s0[0] + nx, s0[1] + ny], [s1[0] + nx, s1[1] + ny], [s1[0] - nx, s1[1] - ny], [s0[0] - nx, s0[1] - ny]]);
  R.cizgi(P.poly([[dx, dTop + 30 * s], [X(122), Y(54)]], false), 1.4 * s, .3, .7);   /* tek halat: direğin üst üçte birinden pruvaya (iki halat gövdeyi asılı, terazi gösteriyordu) */
  const kE = E.out2(clamp(k)), bel = Y(36);
  if (kE > .02) { const sw = Math.sin(t * 1.6) * 4 * s, gb = (20 + 22 * kE) * s; R.ton(P.sp([[s0[0], s0[1]], [lerp(s0[0], s1[0], .5) + gb * .5 * f + sw, lerp(s0[1], s1[1], .5) + gb], [s1[0], s1[1]], [lerp(X(-60), X(110), .55) + gb * .8 * f + sw, lerp(bel, Y(170), 1 - kE)]], true, .5), .66, kE, { kw: 2 }); }   /* açılan latin yelken */
  R.koyu({ l: [govde, direk, seren] }, { pay: 3, payA: .4 });
  if (kE < .98) { const q = []; for (let i = 0; i <= 8; i++) { const u = .06 + i / 8 * .82; q.push([lerp(s0[0], s1[0], u), lerp(s0[1], s1[1], u) + (18 + 14 * Math.sin(u * Math.PI)) * s]); } for (let i = 8; i >= 0; i--) { const u = .06 + i / 8 * .82; q.push([lerp(s0[0], s1[0], u), lerp(s0[1], s1[1], u) - 5 * s]); }
    D_ust(R, P.sp(q, true, .5), 'rgb(50,38,28)', 1 - kE); }   /* sarılı yelken kütlesi (kalın, koyu) */
  R.cizgi(P.sp([[X(-110), y + 4 * s], [X(0), y + 1 * s], [X(140), y + 4 * s]], false, .6), 2.2 * s, .3, .7); R.cizgi(P.poly([[X(-80), y + 12 * s], [X(60), y + 12 * s]], false), 1.4 * s, .44, .5); }