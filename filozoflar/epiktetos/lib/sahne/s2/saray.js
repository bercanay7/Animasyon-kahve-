// SARAY seti, SAHİP-2: P028. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s2saray_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P028 · yakın · D01 · Epaphroditos'un elinde tomar, kandil ışığı
  //   D01@görevi: tomar kapanır
  plan('P028', yt('P028'), { over: ytYazi('P028') });
})();
