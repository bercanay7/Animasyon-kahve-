// DAVID seti, SAHİP-3: P093, P094, P095. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s3david_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P093 · geniş · F12 · David'in tablosunun tamamı
  //   F12@orada: kamera tablonun soluna kayar
  //   yazı: künye: J.-L. David, Sokrates'in Ölümü, 1787 (Met)
  plan('P093', yt('P093'), { over: ytYazi('P093') });
  // P094 · ayrıntı · F13 · Ayak ucundaki yaşlı adam; kırmızı ok
  //   F13@değildi: ok söner
  plan('P094', yt('P094'), { over: ytYazi('P094') });
  // P095 · yakın · F14 · Merdivende geri dönüp bakan kadın
  //   F14@sabah: çevresi aydınlanır
  plan('P095', yt('P095'), { over: ytYazi('P095') });
})();
