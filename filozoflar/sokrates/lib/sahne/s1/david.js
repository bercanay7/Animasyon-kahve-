// DAVID seti, SAHİP-1: P001, P002. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s1david_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P001 · ayrıntı · A01-0.5 · İlk kare kâse: David'in tablosunda kâseye uzanan el ve kâse, sıcak ışık; kamera çok yavaş geri çekilir (ilk kare testi: neye bakmalı = kâse)
  //   A01@Kaçabilirdi: kamera Sokrates'in kalkık eline doğru kayar
  //   A01@Kaçmadı: kayma durur; kâse karenin ortasında
  //   yazı: künye: J.-L. David, Sokrates'in Ölümü, 1787 (Met)
  plan('P001', yt('P001'), { over: ytYazi('P001') });
  // P002 · geniş · A02 · Kamera tablonun soluna, yatağın ayak ucunda başı önüne düşmüş yaşlı adama kayar
  //   A02@tablosunda: küçük kırmızı ok yaşlı adamı gösterir
  //   A02@oturuyor: ok durur, adamın çevresi hafifçe aydınlanır
  plan('P002', yt('P002'), { over: ytYazi('P002') });
})();
