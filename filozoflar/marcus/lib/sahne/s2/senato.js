// SENATO seti, SAHİP-2: P050, P051. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Ortak takım: window.s2cadir_K (cadir.js): çadır ve masa, boş sedir (katlı örtü; kefen okunmasın), senatör görünümleri.
// Senato salonu: fresk duvar (MAR.frescoWall), senatörler dağınık (farklı derinlik, ayakta / taburede; sıra ve saf yok), siluetler değmez.
'use strict';
(() => {
  const K = () => window.s2cadir_K;
  const C_FL = MAR.C_FL;
  // mühürlü rulo (masada): yatık silindir + koyu toprak mühür (kırmızı değil)
  function sealedRoll(ctx, x, y, k, seal) {
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k);
    ctx.fillStyle = '#D9C08A'; ctx.fillRect(-60, -12, 120, 24); ctx.fillStyle = 'rgba(70,40,15,.3)'; ctx.fillRect(-60, 4, 120, 8);
    ctx.fillStyle = '#BFA470'; ctx.beginPath(); ctx.ellipse(60, 0, 4, 12, 0, 0, TAU); ctx.fill();
    ctx.strokeStyle = '#4E3020'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(8, -13); ctx.lineTo(10, 13); ctx.stroke();
    if (seal > 0) { ctx.globalAlpha *= seal; ctx.fillStyle = '#4E3A2A'; ctx.beginPath(); ctx.ellipse(10, 16, 9 * seal, 7 * seal, 0, 0, TAU); ctx.fill(); }
    ctx.restore();
  }

  // P050 · orta · E10 · Çadırda Marcus senatoya yazar; boş sedir, katlı örtü (karısı adsız; yüz yok)
  //   E10@karısı: kamera boş sedire kayar; E10@senatoya: kamera masaya döner, rulo sarılır ve mühürlenir; 'isyana'da haberci girer; E10@öldürülmesin: haberci ruloyu alır
  plan('P050', (ctx, st) => {
    const t = st.t, u = st.p, tK = PE('P050', 0), tS = PE('P050', 1), tO = PE('P050', 2), tI = Wd('E10', 'isyana');
    const toC = ramp(t, tK - .2, tK + 1.0, E.io2) * (1 - ramp(t, tS - .3, tS + .6, E.io2));
    baseT(ctx); camAt(ctx, lerp(930, 420, toC), lerp(580, 640, toC), lerp(1.2, 1.55, toC) + .03 * E.sine(u));
    const rl = ramp(t, tS + .2, tS + 1.2, E.io2), seal = ramp(t, tS + 1.2, tS + 1.6, E.io2), walkIn = ramp(t, tI - .2, tO - .4, E.lin), take = ramp(t, tO - .4, tO + .3, E.io2), outW = ramp(t, tO + .4, st.end + 1, E.lin);
    const RX = 900, RY = C_FL - 236 - 18;
    K().tentScene(ctx, t, { write: 1 - ramp(t, tS - .1, tS + .2, E.io2), up: .2 * toC, lines: .6, roll: rl, rollHands: rl > 0 && rl < 1,
      behind: c => K().couch(c, 40, 540, 790, t),
      onDesk: (c) => { if (rl >= 1 && take < .5) sealedRoll(c, RX, RY, 1, seal); },
      front: c => { if (walkIn <= 0) return; const k = K();
        const x = lerp(1640, 1100, walkIn) + 520 * outW, back = outW > 0;
        let hp = null;
        const rest = [x - 6 * 6.6, C_FL - 230], carry = [x + 9 * 6.6, C_FL - 250], rp = [RX + 40, RY];
        const hold = take <= 0 ? null : back ? carry : take < .5 ? lerp2(rest, rp, take * 2) : lerp2(rp, carry, (take - .5) * 2);
        k.walk(c, x, C_FL + 30, 6.6, t, back ? 1 : -1, k.LK_HAB, { dist: back ? 520 * outW : 540 * walkIn, stand: back ? 0 : ramp(t, tO - .8, tO - .4, E.io2), seed: 24, ik: hold ? { hN: hold } : undefined, onJoints: (J, M) => { hp = M; } });
        if (take >= .5 && hold) sealedRoll(c, hold[0], hold[1] + 8, .8, 1);
        void hp; } });
  });

  // P051 · geniş · E11 · Senato salonu (fresk panosu): senatörler sırasız; rulo okunur
  //   'ekliyor'da okuyan senatör öne çıkar; E11@saltanatımda: ruloyu açar; 'oyumla'da biri başını eğer; E11@sizinkiyle: senatörler birbirine döner
  function seated(ctx, x, FL, s, dir, lk, seed, p = {}) {
    MAR.stool(ctx, x, FL, 22 * s, 24 * s);
    const f = { x, y: FL - 27 * s, s, dir, sty: MAR.STY_FR, lk, seed, idle: .6, extra: MAR.drape(lk.himCol),
      p: { torso: .06, neck: .06, head: .04, handN: 'flat', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true, ...p }, ik: { fN: [x + dir * 22 * s, FL - 3, 0], fF: [x + dir * 17 * s, FL - 3, 0] } };
    const { J, M } = joints(ctx, f), th = jointPt(ctx, M, lerp2(J.hip, J.LN.knee, .6)); f.ik.hN = [th[0] - dir * 1 * s, th[1] - 2 * s]; f.ik.hF = [th[0] + dir * 2 * s, th[1] - 1 * s];
    figure(ctx, f);
  }
  plan('P051', (ctx, st) => {
    const t = st.t, u = st.p, tS = PE('P051', 0), tZ = PE('P051', 1), tE = Wd('E11', 'ekliyor'), tO = Wd('E11', 'oyumla');
    baseT(ctx); camAt(ctx, lerp(940, 990, E.sine(u)), lerp(560, 575, E.sine(u)), lerp(.98, 1.04, E.sine(u)));
    const FL = 900;
    MAR.frescoWall(ctx, 's2senato', { dado: 830, base: FL, top: 120, phase: -30, mod: [['ochre', 420], ['vista', 130], ['red', 300], ['vista', 130]] });
    MAR.mosaicFloor(ctx, FL, 1100, 7);
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 960, 300, 900, 'rgba(255,230,180,.35)'); ctx.restore();
    const k = K(), S = k.LK_SNT, turn = ramp(t, tZ - .2, tZ + .6, E.io2), bow = .16 * ramp(t, tO - .2, tO + .6, E.io2);
    // arka: ayakta iki senatör (farklı uzaklık), taburede biri
    k.stand(ctx, { x: 380, gy: 960, s: 4.0, dir: 1, lk: S[1], seed: 91, p: { headBack: turn > .5, neck: .04 } });
    seated(ctx, 1620, 965, 4.2, -1, S[2], 92, { neck: .06 + bow, head: .04 + bow });
    k.stand(ctx, { x: 1810, gy: 955, s: 3.8, dir: -1, lk: S[3], seed: 93, p: { headBack: turn > .5, headBackA: .1 } });
    // okuyan senatör (ortada, öne çıkar): iki eliyle ruloyu tutar, açar (kollar bükük)
    const st0 = ramp(t, tE - .2, tE + 1.2, E.out2), op = ramp(t, tS - .2, tS + .7, E.io2);
    let A = null, B = null;
    const rx = lerp(1060, 1000, st0);
    k.stand(ctx, { x: rx, gy: 1005, s: 5.2, dir: -1, lk: S[0], seed: 94, p: { handN: 'fist', handF: 'fist', neck: .22, head: .16 },
      hands: sh => { A = [sh[0] - 9 * 5.2, sh[1] + 18 * 5.2]; B = [A[0] - lerp(1.5, 8, op) * 5.2, A[1] - 3]; return [A, B]; } });
    { const s = 5.2, h = 11 * s; ctx.fillStyle = '#E2D2A6'; ctx.beginPath(); ctx.moveTo(A[0], A[1] - h / 2); ctx.lineTo(B[0], B[1] - h / 2 - 4); ctx.lineTo(B[0], B[1] + h / 2 - 4); ctx.lineTo(A[0], A[1] + h / 2); ctx.closePath(); ctx.fill();
      for (const p of [A, B]) { ctx.fillStyle = '#C9AE76'; ctx.fillRect(p[0] - 1.1 * s, p[1] - h / 2 - 1.4 * s, 2.2 * s, h + 2.8 * s); } }
    // ön: taburede biri (solda), ayakta biri (sağda); 'sizinkiyle'de birbirlerine dönerler
    seated(ctx, 560, 1060, 5.6, 1, S[3], 95, { headBack: turn > .5, neck: .04 });
    k.stand(ctx, { x: 1330, gy: 1075, s: 5.8, dir: turn > .5 ? 1 : -1, lk: S[2], seed: 96, p: { neck: .04 } });
  });
})();
