// CARSI seti, SAHİP-2: P052. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s2carsi_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P052 · orta · D19 · Ayna kompozisyon: solda çarşıda Otuzlar'a sırtını dönen Sokrates, sağda hücrede oturan Sokrates (iki kare yan yana, tek plan)
  //   D19@boyun: sol yarı söner
  plan('P052', yt('P052'), { over: ytYazi('P052') });
})();
