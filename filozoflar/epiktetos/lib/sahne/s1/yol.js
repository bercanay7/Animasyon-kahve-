// YOL seti, SAHİP-1: P005. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s1yol_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P005 · geniş · A05 · Hierapolis/Pamukkale: beyaz traverten basamakları ve sıcak su havuzları (vazo dilinde krem-beyaz), uzakta antik kent; sonra Roma'ya giden yol
  //   A05@Pamukkale: kamera travertenlerden kente kayar
  //   A05@Roma: yol uzaklaşır, küçük bir figür yürür
  //   A05@filozof: figür durur
  plan('P005', yt('P005'), { over: ytYazi('P005') });
})();
