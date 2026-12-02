// DIO seti, SAHİP-2: P046, P052. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s2dio_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P046 · yakın · E07 · Dio yazar: 'nefret' satırı (yalnız künye)
  //   E07@nedenini: Dio kalemi mürekkebe batırır
  //   E07@nefret: kalem durur
  //   yazı: künye: Cassius Dio 72.29.2
  plan('P046', yt('P046'), { over: ytYazi('P046') });
  // P052 · ayrıntı · E13 · Dio'nun rulosunda tek bir kelime (künye düzeyinde, okunaksız Yunanca)
  //   E13@nankör: kalem kelimenin altını çizer
  plan('P052', yt('P052'), { over: ytYazi('P052') });
})();
