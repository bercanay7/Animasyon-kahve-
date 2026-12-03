// SARAY seti, SAHİP-1: P013, P016. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Ortak yardımcılar: window.S1 (s1/atina.js).
'use strict';
(() => {
  // ══════════ P013 · orta · B07 · Hatıra: Makedon sarayında bir hekim (baba) kralın başında ══════════
  //   plan başından: hekim (Nikomakhos, adsız) iki adım öne gelir, elinde küçük şişe (aryballos); kral tahtında oturur
  //   B07@babası: kral başını hekime çevirir (ara eylem)
  //   B07@hekimiydi: hekim şişeyi krala uzatır (kol göğüs hizasının altında, yatay)
  // Kral yatakta değil tahtta: ölüm döşeği okunmasın (P003'teki yatan Sokrates'ten ayrışır). Tahtın arkalığı omuz altında biter (başın arkasında hiçbir şey yok: hale).
  const F13 = 900;
  const LK_KRAL = { rf: true, smooth: true, noBand: true, beard: 'long', old: true, hair: 'nape', hairPts: HAIR_RF_N, hairCol: '#3A302A', noCurls: true, noInner: true,
    garment: 'robe', himation: true, robeCol: '#9A5230', himCol: '#4A2030', noHemBand: true, noBelt: true };
  const LK_HEK = { rf: true, smooth: true, noBand: true, noInner: true, beard: 'short', beardPts: BEARD_ARI, hair: 'nape', hairPts: HAIR_RF_N, noCurls: true,
    garment: 'robe', himation: true, robeCol: '#B0643A', himCol: '#6A3018', noHemBand: true, noBelt: true };
  plan('P013', (ctx, st) => {
    const t = st.t, tH = PE('P013', 0), tB = Wd('B07', 'babası');
    S1.camK(ctx, [[st.at, 1000, 560, 1.02], [tH, 1040, 566, 1.07], [st.end, 1050, 568, 1.09]], t);
    lightGround(ctx, { x: 1000, y: 420, r: 1300 });
    // saray salonu: duvar (alt bölüm koyu kil şerit + meander), sütunlar (beyaz zemin dili)
    ctx.fillStyle = 'rgba(162,78,43,.32)'; ctx.fillRect(-400, 560, 2800, 280);
    meander(ctx, -400, 2400, 560, 34, 'rgba(122,58,34,.6)');
    for (const x of [120, 560, 1800]) stoaColumn(ctx, x, 120, F13 - 60, 96);
    ctx.fillStyle = ST.stone; ctx.fillRect(-400, 70, 2800, 60); ctx.strokeStyle = ST.line; ctx.lineWidth = 3; ctx.strokeRect(-400, 70, 2800, 60);
    ctx.fillStyle = '#D6B286'; ctx.fillRect(-400, F13 - 60, 2800, 600); ctx.strokeStyle = 'rgba(122,58,34,.45)'; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.moveTo(-400, F13 - 60); ctx.lineTo(2400, F13 - 60); ctx.stroke();
    // taht (sağda, sola bakar): oturak kutusu, alçak arkalık, ayak taburesi
    const kx = 1380, s = 5.4, ky = F13 - 23 * s - 40, gy = F13 - 40;
    ctx.fillStyle = '#8A5432'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 3;
    ctx.beginPath(); ctx.moveTo(kx + 34, ky + 30); ctx.lineTo(kx + 40, ky - 96); ctx.quadraticCurveTo(kx + 50, ky - 122, kx + 74, ky - 116); ctx.lineTo(kx + 70, ky - 92); ctx.lineTo(kx + 64, ky + 30); ctx.closePath(); ctx.fill(); ctx.stroke(); // arkalık: sırtın arkasında, omuz altında biter
    ctx.beginPath(); ctx.rect(kx - 110, ky + 22, 180, 20); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#A26A3C'; ctx.beginPath(); ctx.rect(kx - 104, ky + 26, 168, 6); ctx.fill();
    ctx.fillStyle = '#8A5432'; for (const lx of [kx - 100, kx + 46]) { ctx.beginPath(); ctx.rect(lx, ky + 40, 16, gy - ky - 40); ctx.fill(); ctx.stroke(); }
    ctx.fillStyle = '#A26A3C'; ctx.beginPath(); ctx.rect(kx - 250, gy - 30, 150, 30); ctx.fill(); ctx.stroke(); // ayak taburesi
    const turn = ramp(t, tB - .1, tB + .6, E.io2);
    const fK = { x: kx, y: ky, s, dir: -1, sty: STY_ARI, lk: LK_KRAL, seed: 91, idle: .45,
      p: { torso: .12, neck: .1 - .06 * turn, head: .06 - .05 * turn, hipN: 1.55, knN: 1.6, hipF: 1.45, knF: 1.55, ankN: 0, ankF: 0, handN: 'flat', handF: 'flat', mouthFlat: true },
      ik: { fN: [kx - 22 * s, gy - 33, 0], fF: [kx - 18 * s, gy - 33, 0], hN: [kx - 18 * s, ky - 3 * s], hF: [kx - 15 * s, ky - 4 * s] } };
    fK.preArm = (G, J) => { G.drapeCol = LK_KRAL.himCol; lapDrapeY(G, J); };
    figure(ctx, fK);
    // hekim: plan başından iki adım öne gelir; 'hekimiydi'de şişeyi uzatır
    const sH = 5.6;
    const yol = S1.once('P013' + st.at, () => S1.pinned(xx => yurur({ t0: st.at - 1, t1: st.end + 1, x0: xx, dir: 1, s: sH, go: t2 => 1 - ramp(t2, st.at + .9, st.at + 1.7, E.io2) }), st.at + 2.2, 800));
    const ws = yol(t), pel = gy - 3 - 44.2 * sH, reach = ramp(t, tH - .35, tH + .35, E.io2);
    const hN = lerp2([ws.x + 6 * sH, pel - 2 * sH], [ws.x + 27 * sH, pel - 19 * sH], reach);
    const f = walkerFig(ws, gy, sH, 1, { sty: STY_ARI, lk: LK_HEK, seed: 92, idle: .4, p: { handN: 'fist', neck: .08 - .05 * reach, mouthFlat: true }, ik: { hN } });
    const J0 = joints(ctx, f); figure(ctx, f);
    // şişe (aryballos): yuvarlak gövde, kısa boyun, düz ağız; elin önünde
    const wr = jointPt(ctx, J0.M, J0.J.AN.wr);
    ctx.save(); ctx.translate(wr[0] + 12, wr[1] + 12 - 8 * reach); ctx.fillStyle = '#2A1810'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.arc(0, 0, 14, 0, TAU); ctx.fill(); ctx.stroke();
    ctx.fillStyle = SK.clay; ctx.fillRect(-4, -26, 8, 13); ctx.strokeRect(-4, -26, 8, 13); ctx.fillRect(-9, -30, 18, 5); ctx.strokeRect(-9, -30, 18, 5);
    ctx.strokeStyle = SK.clay; ctx.lineWidth = 2.2; ctx.beginPath(); ctx.moveTo(-12, -6); ctx.lineTo(12, -6); ctx.stroke(); // omuz bandı (düz; gülümseyen yüz okunmasın)
    ctx.restore();
  }, { mb: 4 });

  // ══════════ P016 · geniş · B10 · Zaman sıçraması: deniz kıyısında Assos'un surları, gün doğumu (açık) ══════════
  //   plan başından: güneş ufuktan yavaşça yükselir, dalgalar kıyıya gelir, kamera yavaş
  //   B10@gençliğine: kamera tepeden sarayın kapısına iner
  // Surlarda mazgal dizisi yok (mezar taşı dizisi okunmasın); kapı duvarın içinde, kanatları kapalı (darağacı okunmasın). Güneş ufukta soluk yarım disk, ışın yok.
  const GATE = [1250, 680];
  plan('P016', (ctx, st) => {
    const t = st.t, tG = PE('P016', 0);
    S1.camK(ctx, [[st.at, 980, 430, 1.0], [tG - .1, 1010, 450, 1.04], [tG + 2.0, GATE[0] - 40, GATE[1] - 30, 1.9], [st.end + .5, GATE[0] - 30, GATE[1] - 24, 1.96]], t);
    const sg = ctx.createLinearGradient(0, -300, 0, 640); sg.addColorStop(0, '#F3E8D2'); sg.addColorStop(.7, '#F1DDBA'); sg.addColorStop(1, '#EBC99A'); ctx.fillStyle = sg; ctx.fillRect(-600, -600, 3200, 1240);
    const sunY = lerp(628, 586, clamp((t - st.at) / (st.end - st.at)));
    ctx.save(); ctx.beginPath(); ctx.rect(-600, -600, 3200, 1240); ctx.clip();
    const gl = ctx.createRadialGradient(430, sunY, 0, 430, sunY, 260); gl.addColorStop(0, 'rgba(255,236,196,.7)'); gl.addColorStop(1, 'rgba(255,236,196,0)'); ctx.fillStyle = gl; ctx.fillRect(170, sunY - 260, 520, 520);
    ctx.fillStyle = '#F5CC86'; ctx.beginPath(); ctx.arc(430, sunY, 46, 0, TAU); ctx.fill();
    ctx.restore();
    // uzak karşı kıyı (Lesbos), soluk
    ctx.fillStyle = '#D9C3A0'; ctx.beginPath(); ctx.moveTo(-600, 640); ctx.quadraticCurveTo(-200, 612, 200, 630); ctx.quadraticCurveTo(500, 638, 760, 640); ctx.closePath(); ctx.fill();
    // deniz
    ctx.fillStyle = '#C2C2B2'; ctx.fillRect(-600, 640, 3200, 900);
    ctx.fillStyle = 'rgba(255,236,196,.35)'; ctx.beginPath(); ctx.moveTo(400, 642); ctx.lineTo(460, 642); ctx.lineTo(560, 1100); ctx.lineTo(300, 1100); ctx.closePath(); ctx.fill(); // güneşin denizdeki yolu
    ctx.strokeStyle = 'rgba(90,62,42,.32)'; ctx.lineWidth = 2; for (let k = 0; k < 14; k++) { const y = 656 + k * k * 3.2, ph = (t * (14 + k * 3) + k * 53) % 160; ctx.beginPath(); for (let x = -600 - ph; x < 2600; x += 160) { ctx.moveTo(x, y); ctx.quadraticCurveTo(x + 22, y - 3 - k * .3, x + 50 + k * 3, y); } ctx.stroke(); }
    // Assos tepesi (sağda): kayalık, katmanlı
    crag(ctx, [[760, 1200], [820, 700], [930, 640], [1080, 520], [1260, 380], [1420, 300], [1620, 270], [1860, 320], [2100, 420], [2500, 520], [2600, 1200]], { fill: '#CBA67A', line: 'rgba(90,62,42,.75)', seed: 33, wob: 10, strata: 4, lobes: 3, lw: 2.4, strataCol: 'rgba(90,62,42,.25)' });
    // kıyı şeridi ve dalga köpüğü
    const sw = Math.sin(t * 1.3) * 8;
    ctx.fillStyle = '#E2CBA2'; ctx.beginPath(); ctx.moveTo(760, 820); ctx.quadraticCurveTo(900, 760 + sw * .3, 1100, 744); ctx.lineTo(2600, 744); ctx.lineTo(2600, 1300); ctx.lineTo(700, 1300); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = 'rgba(255,248,232,.8)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(740 + sw, 832); ctx.quadraticCurveTo(900 + sw, 774, 1100 + sw, 758); ctx.stroke();
    // surlar: tepeyi izleyen düz taş duvar ve iki kule (mazgal dizisi yok)
    const wall = [[880, 700], [1040, 650], [1200, 600], [1400, 520], [1600, 470], [1800, 480], [2000, 540], [2400, 620]];
    ctx.fillStyle = ST.stone; ctx.strokeStyle = ST.line; ctx.lineWidth = 2.6;
    ctx.beginPath(); ctx.moveTo(wall[0][0], wall[0][1]); for (const q of wall) ctx.lineTo(q[0], q[1] - 70); for (const q of wall.slice().reverse()) ctx.lineTo(q[0], q[1]); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.strokeStyle = 'rgba(90,62,42,.28)'; ctx.lineWidth = 1.4; for (let i = 0; i < wall.length - 1; i++) { const a = wall[i], b = wall[i + 1]; for (const f2 of [.33, .66]) { ctx.beginPath(); ctx.moveTo(a[0], a[1] - 70 * f2); ctx.lineTo(b[0], b[1] - 70 * f2); ctx.stroke(); } }
    for (const [x, y] of [[1400, 520], [1960, 530]]) { ctx.fillStyle = ST.stoneD; ctx.fillRect(x - 50, y - 150, 100, 150); ctx.strokeStyle = ST.line; ctx.lineWidth = 2.6; ctx.strokeRect(x - 50, y - 150, 100, 150);
      ctx.strokeStyle = 'rgba(90,62,42,.3)'; ctx.lineWidth = 1.4; for (let k = 1; k < 5; k++) { ctx.beginPath(); ctx.moveTo(x - 50, y - 150 + k * 30); ctx.lineTo(x + 50, y - 150 + k * 30); ctx.stroke(); } }
    // saray (kıyıya yakın sekide): iki katlı taş yapı, küçük pencereler, düz dam; kapı ortada, kanatları kapalı, duvarın içinde (tapınak cephesi değil)
    const [gx, gy] = GATE;
    ctx.fillStyle = ST.stoneD; ctx.fillRect(gx - 320, gy + 20, 640, 44); ctx.strokeStyle = ST.line; ctx.lineWidth = 2.4; ctx.strokeRect(gx - 320, gy + 20, 640, 44);
    ctx.fillStyle = ST.stone; ctx.fillRect(gx - 280, gy - 190, 560, 210); ctx.strokeRect(gx - 280, gy - 190, 560, 210);
    ctx.fillStyle = ST.stoneD; ctx.fillRect(gx - 300, gy - 214, 600, 26); ctx.strokeRect(gx - 300, gy - 214, 600, 26);
    ctx.strokeStyle = 'rgba(90,62,42,.25)'; ctx.lineWidth = 1.4; for (let r = 1; r < 6; r++) { ctx.beginPath(); ctx.moveTo(gx - 280, gy - 190 + r * 35); ctx.lineTo(gx + 280, gy - 190 + r * 35); ctx.stroke(); }
    ctx.fillStyle = '#7A4A2C'; ctx.strokeStyle = ST.line; ctx.lineWidth = 2; for (const dx of [-220, -140, 140, 220]) { ctx.fillRect(gx + dx - 16, gy - 160, 32, 44); ctx.strokeRect(gx + dx - 16, gy - 160, 32, 44); }
    ctx.fillStyle = ST.stoneD; ctx.fillRect(gx - 62, gy - 116, 124, 136); ctx.strokeStyle = ST.line; ctx.strokeRect(gx - 62, gy - 116, 124, 136);
    ctx.fillStyle = '#7A4A2C'; ctx.fillRect(gx - 42, gy - 96, 84, 116); ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.strokeRect(gx - 42, gy - 96, 84, 116);
    ctx.strokeStyle = 'rgba(14,9,7,.45)'; ctx.lineWidth = 1.4; for (const dx of [-21, 0, 21]) { ctx.beginPath(); ctx.moveTo(gx + dx, gy - 92); ctx.lineTo(gx + dx, gy + 18); ctx.stroke(); }
    // kapıya çıkan basamak
    ctx.fillStyle = ST.stoneD; ctx.fillRect(gx - 80, gy + 20, 160, 14); ctx.strokeStyle = ST.line; ctx.strokeRect(gx - 80, gy + 20, 160, 14);
    // martılar yok; kıyıda iki kayık (yavaş sallanır)
    for (const [bx, by, k] of [[640, 760, 1], [520, 900, 1.3]]) { ctx.save(); ctx.translate(bx, by + Math.sin(t * 1.4 + bx) * 3); ctx.rotate(Math.sin(t * 1.1 + by) * .02); ctx.scale(k, k);
      ctx.fillStyle = '#7A4A2C'; ctx.strokeStyle = SK.ink; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-60, -8); ctx.quadraticCurveTo(0, 14, 60, -8); ctx.lineTo(52, -14); ctx.lineTo(-52, -14); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.restore(); }
  }, { mb: 4 });
})();
