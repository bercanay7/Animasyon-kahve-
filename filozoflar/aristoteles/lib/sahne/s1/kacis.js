// KACIS seti, SAHİP-1: P004. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s1kacis_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P004 · geniş · A03 · Kırmızı figür Aristoteles kapıdan çıkar, omzunda torba, elinde rulo; geriye bakar (kapak A'nın sağ yarısı)
  //   A03@ikinci: durur, başını çevirir
  //   A03@istemiyorum: yürümeye devam eder (araclar/hareket)
  plan('P004', yt('P004'), { over: ytYazi('P004') });
})();
