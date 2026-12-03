// EL seti, SAHİP-3: P049. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s3el_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P049 · orta · E14 · Kuryenin eli vasiyet rulosunu boş sütunun yanına koyar
  //   E14@ödülün: iki rulo yan yana
  //   E14@sayfa: vasiyet boş sütunun üstüne kayar
  plan('P049', yt('P049'), { over: ytYazi('P049') });
})();
