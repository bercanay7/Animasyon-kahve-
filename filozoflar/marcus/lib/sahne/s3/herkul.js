// HERKUL seti, SAHİP-3: P063. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s3herkul_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P063 · geniş · F10 · Herkül kılığında Commodus (aslan postu, lobut); altın heykel kaidesi; takvim levhası ay adlarıyla (okunaksız Latin)
  //   F10@Sezarlaşma: geçiş: defterin satırı soluklaşır
  //   F10@Herkül: aslan postu omza
  //   F10@ayların: takvim levhasında adlar değişir
  //   yazı: künye: Cassius Dio 73.15; HA, Commodus 8.6, 11.8
  plan('P063', yt('P063'), { over: ytYazi('P063') });
})();
