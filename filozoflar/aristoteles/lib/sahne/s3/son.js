// SON seti, SAHİP-3: P046, P053, P054. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s3son_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P046 · geniş · E11 · İki rulo yan yana: Politika ve vasiyet
  //   E11@vasiyet: vasiyet rulosu ışığa döner
  plan('P046', yt('P046'), { over: ytYazi('P046') });
  // P053 · geniş · G04 · İkiye bölünmüş kare: lekythos ve kırmızı figür, ortada boş zemin
  //   G04@hatırlasınlar: iki yarı yavaş birbirine yaklaşır
  plan('P053', yt('P053'), { over: ytYazi('P053') });
  // P054 · orta · G05 · Bitiş ekranı: lekythos Sokrates solda küçük; orta-sağ ve üst boş
  //   G05@Sokrates: Sokrates başını kaldırır
  plan('P054', yt('P054'), { over: ytYazi('P054') });
})();
