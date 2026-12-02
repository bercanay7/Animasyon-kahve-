// SARAY seti, SAHİP-3: P074. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s3saray_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P074 · orta · H06 · Epaphroditos'un iki hâli: kil renkli köle profili ve fresk siluet saray adamı yan yana
  //   H06@köle: sol
  //   H06@Nero: sağ
  //   H06@söylemiyor: ikisi de soluklaşır
  plan('P074', yt('P074'), { over: ytYazi('P074') });
})();
