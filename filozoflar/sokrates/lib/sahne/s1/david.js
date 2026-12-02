// DAVID seti, SAHİP-1: P001, P002. Bu dosyayı yalnız bu sahip değiştirir.
// J.-L. David, Sokrates'in Ölümü (1787), Met 31.45, kamu malı (kaynak/gorsel). Kapı E planının mantığı (sceneE), film çekim sistemine uyarlandı.
// Kırpma: Sokrates'in çıplak gövdesi ve yerdeki zincir kadrajın dışında ya da kenarında; odak kâse ve el (P001), ayak ucundaki yaşlı adam (P002).
'use strict';
(() => {
  const IM = 'david1787_met31.45.jpg';
  // tablo dünyada 1920 genişliğe oturur; noktalar tablo oranı (0..1)
  const CUP = [.5185, .4572], PLA = [.272, .49]; // PLA: yaşlı adamın (Platon) başı
  const paint = (ctx, c) => {
    const im = gorsel(IM); baseT(ctx); ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H); if (!im) return null;
    const Wt = 1920, Ht = Wt * im.height / im.width;
    camAt(ctx, c[0] * Wt, c[1] * Ht, c[2]); ctx.imageSmoothingQuality = 'high'; ctx.drawImage(im, 0, 0, Wt, Ht);
    return q => [q[0] * Wt, q[1] * Ht];
  };
  const POST = { tex: 0, vig: .45, grain: .035 }; // gerçek görsel: kil dokusu yok
  // P001 · ayrıntı · A01-0.5 · İlk kare kâse; kamera çok yavaş geri çekilir
  //   A01@Kaçabilirdi: kamera Sokrates'in kâsenin üstündeki eline doğru kayar · A01@Kaçmadı: kayma durur; kâse karenin ortasında
  plan('P001', (ctx, st) => {
    const t = st.t, tK = S1.ev('P001', 0), tM = S1.ev('P001', 1), tZ = Wd('A01', 'zehir');
    const c0 = [CUP[0] - .02, CUP[1] + .025, 4.7], c1 = [CUP[0] - .006, CUP[1] - .016, 4.3], c2 = [CUP[0] - .002, CUP[1] - .004, 4.2];
    const pull = ramp(t, st.at, tK, E.sine), sl = ramp(t, tK, tM, E.io2), hold = ramp(t, tM, st.end + .5, E.sine);
    const c = [lerp(lerp(c0[0], c0[0] + .004, pull), c1[0], sl), lerp(lerp(c0[1], c0[1] - .006, pull), c1[1], sl), lerp(c0[2], c1[2] + .1, pull) - .1 * sl];
    const cc = [lerp(c[0], c2[0], hold * .9), lerp(c[1], c2[1], hold * .9), c[2] - .06 * hold];
    const w = paint(ctx, cc); if (!w) return;
    // 'zehir'de kâsenin çevresine çok hafif sıcak ışık (tablonun kendi ışığı; ek nesne değil)
    const a = .12 * ramp(t, tZ, tZ + .8, E.sine), p = w(CUP);
    if (a > 0) { ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, p[0], p[1], 120, `rgba(255,200,120,${a.toFixed(3)})`); ctx.restore(); }
  }, { post: POST, over: (ctx, st) => kunye(ctx, "J.-L. David, Sokrates'in Ölümü, 1787 (Met)", st.lt - .4, st.d - .2, { px: 40 }) });
  // P002 · geniş · A02 · Kamera tablonun soluna, yatağın ayak ucunda başı önüne düşmüş yaşlı adama kayar
  //   (ara) A02@anlatan: kayma başlar · A02@değildi: yaşlı adama varır
  //   A02@tablosunda: küçük kırmızı ok yaşlı adamı gösterir · A02@oturuyor: ok durur, adamın çevresi hafifçe aydınlanır
  plan('P002', (ctx, st) => {
    const t = st.t, tA = Wd('A02', 'anlatan'), tD = Wd('A02', 'değildi'), tAm = Wd('A02', 'ama'), tT = S1.ev('P002', 0), tO = S1.ev('P002', 1);
    const c0 = [.44, .55, 1.55], c1 = [PLA[0] + .03, PLA[1] + .06, 1.95], c2 = [PLA[0] + .02, PLA[1] + .035, 2.25];
    const pan = ramp(t, tA, tD + .5, E.io3), push = ramp(t, tAm, st.end, E.sine);
    const c = [lerp(lerp(c0[0] + .01 * ramp(t, st.at, tA), c1[0], pan), c2[0], push), lerp(lerp(c0[1], c1[1], pan), c2[1], push), lerp(lerp(c0[2], c1[2], pan), c2[2], push)];
    const w = paint(ctx, c); if (!w) return;
    const z = c[2], hp = w(PLA);
    // 'oturuyor': çevresi hafifçe aydınlanır (yumuşak, başın çevresinde halka değil: gövdeye yayılan geniş ışık)
    const L = ramp(t, tO, tO + .9, E.sine);
    if (L > 0) { ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, hp[0] + 10, hp[1] + 150, 330, `rgba(255,214,160,${(.42 * L).toFixed(3)})`); ctx.restore(); }
    // küçük kırmızı ok: 'tablosunda' kendini çizer, başın sağ üstünden; 'oturuyor'da durur
    const a = ramp(t, tT - .05, tT + .5, E.out3);
    if (a > 0) {
      const to = [hp[0] + 34, hp[1] - 26], from = [to[0] + 150, to[1] - 110], tip = lerp2(from, to, a);
      ctx.save(); ctx.strokeStyle = '#D8392B'; ctx.fillStyle = '#D8392B'; ctx.lineWidth = 7 / z * 1.6; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.moveTo(...from); ctx.lineTo(...tip); ctx.stroke();
      if (a > .6) { const d = sub(to, from), n = scl(d, 1 / len(d)), k = 17 / z * 1.6, o = [-n[1], n[0]];
        ctx.beginPath(); ctx.moveTo(...tip); ctx.lineTo(...add(tip, add(scl(n, -k * 1.6), scl(o, k)))); ctx.lineTo(...add(tip, add(scl(n, -k * 1.6), scl(o, -k)))); ctx.closePath(); ctx.fill(); }
      ctx.restore();
    }
  }, { post: POST, over: () => {} });
})();
