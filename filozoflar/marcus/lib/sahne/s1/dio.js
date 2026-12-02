// DIO seti, SAHİP-1: P020. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Dio: yaşlı, sivri sakal, yeşil-gri şal (Marcus'tan ayrışır); fresk odası, masada kandil ve rulolar. Yazı yalnız künye düzeyinde (ekran yazısı).
'use strict';
(() => {
  const O = window.s1ortak, FR = MAR.FR;
  function dioRoom(ctx, t, o) {
    MAR.frescoWall(ctx, 'DIO1', { dado: 720, base: 900, top: 110, phase: 60, mod: [['red', 380], ['ochre', 380], ['vista', 140]] });
    MAR.mosaicFloor(ctx, 900, 1300, 9);
    const lampX = 1160, lampY = 900 - 236 - 30;
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, lampX + 60, lampY - 40, 800, 'rgba(255,214,150,.5)'); ctx.restore();
    O.desk(ctx, t, { fl: 900, x: 700, lk: O.LK.DIO, seed: 91, write: o.write, up: o.up, lines: o.lines,
      onDesk: (c, D0, D1, DY) => { for (let i = 0; i < 3; i++) MAR.rollSide(c, D1 - 150 + i * 18, DY - 12 - i * 16, 90, 9, .04 * (i - 1), i % 2 ? '#DDC390' : '#D6BC86'); } });
    MAR.oilLamp(ctx, lampX, lampY, 1.25, t, { br: 1, R: 200 });
  }
  // P020 · orta · C06 · Okuyucu ekimi: bir kuşak sonra Dio masasında yazar. C06@Dio: kalemi kaldırır (başını kaldırır) · C06@zayıf: rulodan çadıra geçiş (sıva geçişi, plan içinde)
  //   Künye: Cassius Dio, Roma Tarihi 72.6
  plan('P020', (ctx, st) => {
    const t = st.t, u = st.p, tD = PE('P020', 0), tZ = PE('P020', 1);
    const up = ramp(t, tD - .2, tD + .9, E.io2), m = ramp(t, tZ - .6, tZ + .8, E.io2);
    const cam = c => { baseT(c); camAt(c, lerp(930, 960, E.sine(u)), lerp(600, 585, E.sine(u)), lerp(1.3, 1.36, E.sine(u))); };
    const A_ = c => { cam(c); dioRoom(c, t, { write: 1 - up, up: .7 * up, lines: .5 + .3 * ramp(t, st.at, tD, E.lin) }); };
    const B_ = c => { cam(c); MAR.cadir(c, t, { br: 1, write: 0, up: .5, lines: .8 }); };
    if (m <= 0) A_(ctx); else if (m >= 1) B_(ctx); else MAR.plasterWipe(ctx, A_, B_, m, .52, .5);
  }, { over: (ctx, st) => kunye(ctx, 'Cassius Dio, Roma Tarihi 72.6', st.lt, PE('P020', 1) - st.at) });
})();
