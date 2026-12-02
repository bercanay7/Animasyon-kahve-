// TACITUS seti, SAHİP-3: P066, P067, P068. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s3tacitus_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P066 · orta · H01 · Elli yıl sonra Tacitus masasında yazar; rulolar
  //   H01@aktarmıyor: kalemini kaldırır, yazmaz
  //   H01@okuyabiliyor: rulo kapanır
  //   yazı: künye: Tacitus, Annales XV.63
  plan('P066', yt('P066'), { over: ytYazi('P066') });
  // P067 · geniş · H02 · Duvardaki paneller; biri boş kalır (kayıp metin)
  //   H02@yok: boş panelin sıvası dökülür
  plan('P067', yt('P067'), { over: ytYazi('P067') });
  // P068 · yakın · H03 · İki panel yan yana yaklaşır
  //   H03@görüntü: kamera iki panelin arasında durur
  plan('P068', yt('P068'), { over: ytYazi('P068') });
})();
