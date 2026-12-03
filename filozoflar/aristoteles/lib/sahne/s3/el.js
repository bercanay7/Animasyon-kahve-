// EL seti, SAHİP-3: P049. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Kuryenin eli ari.js'in courierHand'i (kil ten, koyu lacivert-gri yün yen; siyah uzuv yok), kendi yaprağımızla taşınır.
// Vasiyet yaprağı: DL V.15 "ὅταν δʼ ἐν ἡλικίᾳ γένωνται, ἐλευθέρους ἀφεῖναι κατʼ ἀξίαν" (kaynak/diogenes_laertios_V_1-35_grc.txt, programla; aksan ve im düşer),
// son satır ΚΑΤΑΞΙΑΝ (κατʼ ἀξίαν, "hak ettiklerince"). Politika yaprağı: POL VII 1330a son sütun + boş sütun + yarım kesilmiş kenar (politika.js S3.pol).
'use strict';
(() => {
  const S3 = window.S3 = window.S3 || {};
  const io = E.io2;
  const V_LINES = ['ΟΤΑΝΔΕΝΗΛΙΚΙΑ', 'ΓΕΝΩΝΤΑΙΕΛΕΥ', 'ΘΕΡΟΥΣΑΦΕΙΝΑΙ', 'ΚΑΤΑΞΙΑΝ']; // birleşimi = DL V.15 dizisi (denetlendi)
  // vasiyet yaprağı (papyrusSheet'in kopyası; KP koordinatı: sol sarılı uç KP.roll'da, KP.tilt eğik). hk: ΚΑΤΑΞΙΑΝ parlaması
  function vSheet(ctx, hk) {
    const [x0, y0] = KP.roll, w = KP.w + 40, h = KP.h;
    ctx.save(); ctx.translate(x0, y0); ctx.rotate(KP.tilt);
    const top = [], bot = [];
    for (let i = 0; i <= 16; i++) { const u = i / 16, x = u * w; top.push([x, -h / 2 + Math.sin(u * 5.2) * 3.5]); bot.push([x, h / 2 + Math.sin(u * 4.4 + 1) * 4]); }
    ctx.beginPath(); ctx.moveTo(...top[0]); for (const q of top) ctx.lineTo(...q); for (const q of bot.slice().reverse()) ctx.lineTo(...q); ctx.closePath();
    const g = ctx.createLinearGradient(0, -h / 2, 0, h / 2); g.addColorStop(0, '#F8EDCF'); g.addColorStop(1, SK.papyrus);
    ctx.fillStyle = g; ctx.fill(); ctx.strokeStyle = SK.sepia; ctx.lineWidth = 3; ctx.stroke();
    ctx.save(); ctx.beginPath(); ctx.rect(36, -h / 2, w - 50, h); ctx.clip();
    V_LINES.forEach((s, i) => { const y = -h / 2 + 34 + i * 42;
      if (i === 3 && hk > 0) { ctx.save(); ctx.globalAlpha *= hk; ctx.fillStyle = 'rgba(232,150,90,.4)'; ctx.beginPath(); ctx.roundRect(50, y - 18, 220, 36, 10); ctx.fill(); ctx.restore(); }
      dipinto(ctx, s, 58, y, 23, { col: i === 3 && hk > .5 ? '#A8401F' : 'rgba(58,36,22,.8)', align: 'left', w: .1, seed: 21 + i }); });
    ctx.restore(); ctx.restore();
    seal(ctx, ...sheetPt(.82 * KP.w, 18), KP.sealR);
    ctx.save(); ctx.translate(x0, y0); ctx.rotate(KP.tilt); // sarılı uç (sol)
    ctx.fillStyle = SK.papyrusD; ctx.strokeStyle = SK.sepia; ctx.lineWidth = 3; ctx.beginPath(); ctx.roundRect(-30, -h / 2 - 16, 50, h + 32, 20); ctx.fill(); ctx.stroke();
    ctx.strokeStyle = 'rgba(74,48,32,.5)'; ctx.lineWidth = 1.6; for (const dx of [-16, -3, 9]) { ctx.beginPath(); ctx.moveTo(dx, -h / 2 - 10); ctx.lineTo(dx, h / 2 + 10); ctx.stroke(); }
    ctx.restore();
  }
  // P049 · orta · E14 · Kuryenin eli vasiyet rulosunu boş sütunun yanına koyar
  //   E14@ödülün: iki rulo yan yana (Politika'da ΑΘΛΟΝ parlar). E14@sayfa: vasiyet boş sütunun üstüne kayar.
  //   Ara eylem: 'hak'ta vasiyetteki ΚΑΤΑΞΙΑΝ parlar (κατʼ ἀξίαν ↔ ἆθλον); cümle sonunda kuryenin eli yaprağı bırakıp biraz geri çekilir.
  plan('P049', (ctx, st) => {
    const t = st.t, u = E.sine(st.p), tO = PE('P049', 0), tS = PE('P049', 1), tH = Wd('E14', 'hak'), tE = Se('E14');
    // Tur 4 (Fable): 'ödülün'den sonra kısa oda karesi: kâtip yazar, kapı kapalı (vasiyetin yazıldığı oda); sonra yeniden iki rulo
    const tOd = Wd('E14', 'ödülün');
    if (t > tOd + .45 && t < tOd + 2.0) { S3.oda(ctx, t, { P: { t0: st.at, t1: st.end }, cam: [lerp(1270, 1290, ramp(t, tOd + .45, tOd + 2, E.sine)), 520, 1.45], doorOpen: 0, katWrite: 1 }); return; }
    const P = S3.pol, T = S3.POL;
    const fy = lerp(470, 476, u), z = lerp(.9, .94, u);
    baseT(ctx); camAt(ctx, lerp(980, 1000, u), fy, z); S3.YMAX = S3.ymaxOf(fy, z);
    lightGround(ctx, { x: 1100, y: 420, r: 1500 });
    // Politika yaprağı (sağda): son yazılı sütun, boş sütun, yarım kesilmiş kenar. Ölçek .72 (orta plan)
    const ks = .72, px0 = 960, py0 = 180;
    ctx.save(); ctx.translate(px0, py0); ctx.scale(ks, ks);
    const all = T.B_ONCE2 + T.B_ONCE + T.B, L = P.lines(all), last = L.slice(24), ath = all.indexOf('ΑΘΛΟΝ') - 24 * 12;
    P.sheet(ctx, -120, 4 * 0 + 1180, 0, 640, { torn: true, seed: 13 });
    S3.YMAX = (S3.ymaxOf(fy, z) - py0) / ks;
    const ha = ramp(t, tO, tO + .5, io);
    const c = { x: 0, y: 50, rows: last.map((s, i) => ({ s, p: 1, hi: i * 12 + 12 > ath && i * 12 < ath + 5 ? ha : 0 })) };
    P.col(ctx, c);
    S3.YMAX = null;
    ctx.restore();
    // boş sütunun merkezi (dünya): yaprak x 0..1180 içinde sütun adımı 360 → ikinci sütun 360..720
    const emp = [px0 + (360 + 200) * ks, py0 + 320 * ks];
    // vasiyet: soldan kuryenin eliyle gelir ('ödülün'de yanına konur), 'sayfa'da boş sütunun üstüne kayar
    const come = ramp(t, st.at, tO - .3, E.out3), slide = ramp(t, tS - .1, tS + 1.0, io), leave = ramp(t, tE + .2, tE + 1.4, io);
    const kv = .78, sheetC = [KP.roll[0] + KP.w * .45, KP.roll[1]];
    const besideX = px0 - 120 * ks - (KP.w * .9) * kv - 30, tgt = [lerp(lerp(besideX - 700, besideX, come), emp[0] - KP.w * .45 * kv + 110, slide), lerp(emp[1] + 40, emp[1] - 10, slide)];
    ctx.save(); ctx.translate(tgt[0], tgt[1]); ctx.scale(kv, kv); ctx.translate(-KP.roll[0], -KP.roll[1]);
    vSheet(ctx, ramp(t, tH, tH + .5, io));
    // el: yaprak yerine konunca 'sayfa'dan sonra cümle sonunda bırakır, sola biraz çekilir
    ctx.save(); ctx.translate(-260 * leave, 20 * leave); courierHand(ctx, 1.22); ctx.restore();
    ctx.restore();
  });
})();
