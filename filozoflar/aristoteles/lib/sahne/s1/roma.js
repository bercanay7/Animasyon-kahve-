// ROMA seti, SAHİP-1: P011. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s1roma_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P011 · orta · B05 · Zaman sıçraması: aynı stoada Roma giysili bir imparator (Marcus) ve dört kürsü
  //   B05@markus: imparator bir keseyi kürsüye koyar
  //   B05@okul: kamera dört kürsüden birine (Peripatos) yaklaşır
  plan('P011', yt('P011'), { over: ytYazi('P011') });
})();
