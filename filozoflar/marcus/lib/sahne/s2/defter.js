// DEFTER seti, SAHİP-2: P053. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s2defter_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P053 · yakın · E14 · Defter: IX.42'den bir satır yazılır
  //   E14@sayfa: kalem iner
  //   E14@dön: kalem durur, kamera Marcus'un eline kayar
  //   E14@sendin: el kalemi bırakır
  //   yazı: künye: Kendime Düşünceler IX.42
  plan('P053', yt('P053'), { over: ytYazi('P053') });
})();
