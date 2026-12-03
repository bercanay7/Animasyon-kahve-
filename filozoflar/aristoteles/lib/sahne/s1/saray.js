// SARAY seti, SAHİP-1: P013, P016. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s1saray_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P013 · orta · B07 · Hatıra: Makedon sarayında bir hekim (baba) kralın başında
  //   B07@hekimiydi: hekim bir şişe uzatır
  plan('P013', yt('P013'), { over: ytYazi('P013') });
  // P016 · geniş · B10 · Zaman sıçraması: deniz kıyısında Assos'un surları, gün doğumu (açık)
  //   B10@gençliğine: kamera sarayın kapısına iner
  plan('P016', yt('P016'), { over: ytYazi('P016') });
})();
