// OLUM seti, SAHİP-3: P059, P060, P061, P062. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s3olum_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P059 · orta · F06 · Çadır, kış; Marcus yatakta, örtü göğüste
  //   F06@Mart: kar tanesi kapı aralığında
  //   F06@hastalanıyor: kandil kısılır
  plan('P059', yt('P059'), { over: ytYazi('P059') });
  // P060 · geniş · F07 · Nöbetçi subay kapıda tablet ile parola sorar
  //   F07@parolasını: subay bir adım öne
  //   yazı: künye: Cassius Dio 72.34
  plan('P060', yt('P060'), { over: ytYazi('P060') });
  // P061 · yakın · F08 · Marcus'un yüzü yastıkta (profil); konuşur
  //   F08@Doğan: göz kapağı kalkar
  //   F08@batıyorum: göz kapağı iner; yarım saniye sessiz tut
  plan('P061', yt('P061'), { over: ytYazi('P061') });
  // P062 · orta · F09 · Çadırın kapısında genç Commodus, arkasında gün doğuyor (soğuk sabah ışığı)
  //   F09@güneş: kapı aralığından ışık girer
  //   F09@Commodus: Commodus içeri adım atar
  plan('P062', yt('P062'), { over: ytYazi('P062') });
})();
