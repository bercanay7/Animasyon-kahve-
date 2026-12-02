// DERSLIK seti, SAHİP-1: P001, P009, P013, P014. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Fresk yardımcıları: SEN.* (lib/sen.js).
// Yerel kopya: s1derslik_classroom = SEN.classroom'un set kopyası (çocuğun adımı, el omzun üstünde, kandil, hatip jesti, düz saçlı çocuk).
'use strict';
(() => {
  const K_FL = SEN.K_FL, K_DADO = SEN.K_DADO, FR = SEN.FR, STY_FR = SEN.STY_FR;
  // çocuk Neron: DÜZ saç (öne taranmış kısa perçem; Julio-Claudius saçı), bukle yok (karikatür birleşimi: koyu siluet + bukleli yuvarlak baş yasak)
  const HAIR_NER = [[4.3, -9.9], [4.9, -11.2], [3.6, -13.1], [.8, -14.3], [-2.6, -14.1], [-5.4, -12.4], [-6.9, -9.6], [-7.1, -6.4], [-6.6, -3.6], [-5.4, -3.1], [-4.4, -4.8], [-3.4, -7.0], [-1.6, -8.6], [.6, -8.9], [1.8, -9.5], [3.2, -9.3]];
  const LK_CH = { ...SEN.LK_NER_C, efeb: false, hairPts: HAIR_NER };
  // hareket: adım (walkScene ile, ayak kaymaz) → duruş pozuna yumuşak geçiş
  function child(ctx, t, k, x, stand) {
    const sB = 5.1, look = k.look || 0, g = k.gest || 0;
    const p = { torso: -.02, neck: .02 - .06 * look, head: -.04 - .08 * look, shN: .12, elN: .35, shF: .05, elF: .3, handN: 'flat', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true };
    if (g > 0) { p.shN = lerp(.12, .55, g); p.elN = lerp(.35, 1.45, g); p.wrN = lerp(0, -.5, g); } // hatip jesti: dirsek bükük, el göğüs önünde, omuz altında (selam değil)
    if (stand >= 1) return figure(ctx, { x, y: K_FL - 48 * sB + 4, s: sB, dir: -1, sty: STY_FR, lk: LK_CH, seed: 41, idle: .5, p, ik: { fN: [x - 17, K_FL - 3, 0], fF: [x + 10, K_FL - 3, 0] } });
    return walkScene(ctx, null, x, sB, t, -1, { ground: { y: () => K_FL, a: () => 0 }, noCam: true, sty: STY_FR, lk: LK_CH, stand, lean: .02, p: { mouthFlat: true, handN: 'flat', handF: 'flat' } });
  }
  // k: {hand, look, grow, wreath, step (0 uzakta → 1 öğretmenin önünde), lift (Seneca başını kaldırır), speak (Seneca'nın konuşan eli), gest (çocuğun hatip jesti)}
  // o: {cam, figures, shadow (false: gölge yok), lamp}
  function classroom(ctx, t, u, k, o = {}) {
    const cm = o.cam || [1000, 1050, 560, 520, 1.0, 1.07];
    baseT(ctx);
    camAt(ctx, lerp(cm[0], cm[1], E.sine(u)), lerp(cm[2], cm[3], E.sine(u)), lerp(cm[4], cm[5], E.sine(u)) + .03 * (k.grow || 0));
    SEN.frescoWall(ctx, 'K', { dado: K_DADO, base: K_FL, top: 150, phase: -120 });
    SEN.mosaicFloor(ctx, K_FL, 1100, 5);
    ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 420, 700, 900, 'rgba(255,220,160,.55)'); ctx.restore();
    if (o.door != null) SEN.door(ctx, 1640, 420, K_FL, 190, o.door);
    if (o.stool) { ctx.fillStyle = FR.blackL; ctx.fillRect(o.stool - 60, K_FL - 120, 120, 14); for (const dx of [-50, 40]) ctx.fillRect(o.stool + dx, K_FL - 108, 10, 108); }
    // çocuğun konumu: adım
    const step = k.step ?? 1, cx = o.childX ?? lerp(1150, 935, E.io2(clamp(step)));
    const g = k.grow || 0;
    if (o.shadow !== false) {
      const sB = 5.1, gx = lerp(1290, 1360, g) + (cx - 935) * .8, gs = lerp(sB * .95, 7.2, g);
      const fG = { x: gx, y: K_DADO + 30 - 48 * gs, s: gs, dir: -1, lk: { ...SEN.LK_NER_C, headS: lerp(1.16, 1.0, g) },
        p: { torso: lerp(-.02, -.07, g), neck: lerp(.02, -.08, g), head: lerp(-.04, -.18, g), shN: lerp(.12, .04, g), elN: lerp(.35, .12, g), shF: .05, elF: .14, handN: 'flat', handF: 'flat', ankN: 0, ankF: 0 },
        ik: { fN: [gx - 6 * gs * .3, K_DADO + 30 - 3, 0], fF: [gx + 6 * gs * .3, K_DADO + 30 - 3, 0] } };
      // kollar daima yanda (selam yok); büyüme boyunca kol hedefi yanlara iner
      SEN.castShadow(ctx, fG, { a: lerp(.42, .55, g), col: '#3A0F0A', blur: lerp(2, 1, g), over: { lk: { ...SEN.LK_NER_A, headS: fG.lk.headS }, a: smooth(clamp((g - .2) / .7)) } });
      if ((k.wreath || 0) > 0) { const { J, M } = joints(ctx, fG); SEN.laurel(ctx, J, M, fG.lk.headS || 1, { p: k.wreath, k: 1.15 }); }
    }
    SEN.cathedra(ctx, 790, K_FL, 1.15);
    if (o.lamp !== false) SEN.lampStand(ctx, 470, K_FL, 330, t, 1);
    if (o.figures === false) return;
    const sd = o.stand ?? (step <= 0 || step >= 1 ? 1 : Math.max(clamp(1 - step * 5), clamp((step - .8) * 5)));
    if (o.childOnly) { child(ctx, t, k, cx, sd); return; }
    // Seneca: cathedra'da oturur, sağa (çocuğa) bakar
    const sS = 7.0, lift = k.lift ?? 1;
    const fS = { x: 760, y: K_FL - 186, s: sS, dir: 1, sty: STY_FR, lk: SEN.LK_SEN, seed: 7, idle: .5, extra: SEN.drape(SEN.LK_SEN.himCol),
      p: { torso: .06, neck: .08 + .12 * (1 - lift), head: .1 - .05 * (k.hand || 0) + .12 * (1 - lift), handN: 'flat', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true },
      ik: { fN: [880, K_FL - 3, 0], fF: [850, K_FL - 3, 0] } };
    const { J: JS0, M: MS0 } = joints(ctx, fS), th = jointPt(ctx, MS0, lerp2(JS0.hip, JS0.LN.knee, .55)), shS = jointPt(ctx, MS0, JS0.shoulder);
    // el omzun ÜSTÜNE iner: bilek omzun ön-üst kenarında, avuç geriye ve aşağı (boyun/baş/göğüs değil)
    const fakeB = { x: cx, y: K_FL - 48 * 5.1 + 4, s: 5.1, dir: -1, sty: STY_FR, lk: LK_CH, p: { torso: -.02 }, ik: { fN: [cx - 17, K_FL - 3, 0], fF: [cx + 10, K_FL - 3, 0] } };
    const jb = joints(ctx, fakeB), shB = jointPt(ctx, jb.M, add(jb.J.shoulder, [-.6, -1.2]));
    const hk = (k.hand || 0) * (step >= 1 ? 1 : 0);
    const rest = [th[0] + 8, th[1] - 14];
    const spk = k.speak || 0, speakPt = [shS[0] + 62, shS[1] + 58]; // konuşan el kendi göğsünün önünde, omuz altında
    fS.ik.hN = lerp2(lerp2(rest, speakPt, spk), [shB[0], shB[1]], hk);
    fS.p.wrN = lerp(0, -1.0, hk) + lerp(0, -.6, spk);
    fS.ik.hF = [th[0] - 18, th[1] - 8];
    child(ctx, t, k, cx, sd);
    figure(ctx, fS);
  }

  // dışa açılan tek ad (önekli): kirevi.js'teki sıva maskesinin A yüzü P001'in son karesiyle aynı olsun
  window.s1derslik_p001 = (ctx, t, u) => { const k = SEN.kPose(t); k.lift = 1; k.step = 1; classroom(ctx, t, u, k); };
  // P001 · orta · A01-0.4 · İlk kare: oturan Seneca, eli önünde duran çocuğun omzunda; duvarda çocuğun gölgesi
  //   ara eylemler (5 sn boşluk): 'filozof'ta Seneca başını kaldırır; 'öğrenci'de çocuk iki adımla önüne gelir; kandil sürekli titrer
  //   A01@öğrenci: çocuk adım atıp öğretmenin önüne gelir · 'yaşında' el omza · 'çocuk' baş kalkar · A01@Neron: gölge büyür, defne (kollar yanda)
  plan('P001', (ctx, st) => {
    const t = st.t, k = SEN.kPose(t), tF = Wd('A01', 'filozof'), tO = PE('P001', 0);
    k.lift = ramp(t, tF - .1, tF + .8, E.io2);
    k.step = ramp(t, tO - .1, tO + 1.5, E.lin);
    classroom(ctx, t, st.p, k);
  });
  // P009 · orta · A08 · İlk karenin dönüşü: 'bırakamadı'da el omuzdan çekilir; gölge kalır. 'soruya'da Seneca başını eğer.
  plan('P009', (ctx, st) => {
    const tB = PE('P009', 0), tQ = Wd('A08', 'soruya');
    const k = { hand: 1 - ramp(st.t, tB - .1, tB + .9, E.io2), look: 1, grow: 1, wreath: 1, step: 1, lift: 1 - .6 * ramp(st.t, tQ, tQ + .8, E.io2) * (1 - ramp(st.t, tB + .2, tB + 1, E.io2)) };
    classroom(ctx, st.t, st.p, k, { cam: [1040, 1010, 530, 560, 1.06, 1.0] });
  });
  // P013 · geniş · B04 · Saray dersliği: boş sandalye ve küçük tabure; 'filozof'ta kapı aralanır, B04@ne: çocuk kapıdan girer (yürür, ayak kaymaz)
  plan('P013', (ctx, st) => {
    const t = st.t, tF = Wd('B04', 'filozof'), tN = PE('P013', 0);
    const door = ramp(t, tF - .1, tF + .9, E.io2), go = ramp(t, tN - .3, tN + 2.2, E.lin);
    const x = lerp(1735, 1360, go);
    classroom(ctx, t, st.p, { step: 0 }, { cam: [1000, 1030, 560, 545, .8, .84], door, stool: 1120, shadow: false, childOnly: true, childX: x, figures: go > 0, stand: clamp((go - .8) * 5) });
  });
  // P014 · orta · B05 · Seneca konuşur ('konuşmayı'da eli göğsünün önünde), çocuk dinler; B05@söz: çocuk aynı jesti tekrarlar (bükük kol, omuz altı)
  plan('P014', (ctx, st) => {
    const t = st.t, tK = Wd('B05', 'konuşmayı'), tS = PE('P014', 0);
    const speak = ramp(t, tK - .1, tK + .7, E.io2) * (1 - ramp(t, tS - .3, tS + .3, E.io2));
    const k = { hand: 0, look: ramp(t, tK, tK + .6, E.io2), grow: 0, step: 1, lift: 1, speak, gest: ramp(t, tS - .1, tS + .7, E.io2) };
    classroom(ctx, t, st.p, k, { cam: [950, 980, 600, 590, 1.18, 1.24], shadow: false, stool: 1180, childX: 1030 });
  });
})();
