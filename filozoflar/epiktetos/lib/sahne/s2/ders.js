// DERS seti, SAHİP-2: P033, P038, P042, P043, P044, P045, P046, P047, P049, P050, P053. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s2ders_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P033 · geniş · D06 · Roma'da küçük bir ders: Epiktetos ve birkaç öğrenci bir revakta
  //   D06@felsefe: öğrenciler oturur
  plan('P033', yt('P033'), { over: ytYazi('P033') });
  // P038 · orta · E05 · Yaşlı Epiktetos derste, gülümseyerek anlatır
  //   E05@sürgüne: el yolu gösterir
  //   E05@gülerek: gülümser (kapalı ağız)
  plan('P038', yt('P038'), { over: ytYazi('P038') });
  // P042 · ayrıntı · F01 · Boş tablet ve kalem
  //   F01@ulaştı: kalem tablete değer
  plan('P042', yt('P042'), { over: ytYazi('P042') });
  // P043 · geniş · F02 · Nikopolis ders odası (kapı B): gençler gelir, topal ihtiyar konuşur
  //   F02@gençler: iki genç girer (walk.js)
  //   F02@konuşuyor: Epiktetos el açar
  plan('P043', yt('P043'), { over: ytYazi('P043') });
  // P044 · yakın · F03 · Arrianos tablete yazar (genç, profil)
  //   F03@Arrianos: başını kaldırır
  //   F03@tarihçi: yeniden yazar
  plan('P044', yt('P044'), { over: ytYazi('P044') });
  // P045 · orta · F04 · Yıllar sonra Arrianos (sakallı, olgun) mektup yazar; masada eski tabletler
  //   F04@mektupta: mektup açılır
  //   F04@kelimeleriyle: kalem durur
  plan('P045', yt('P045'), { over: ytYazi('P045') });
  // P046 · ayrıntı · F05 · El kitabının ilk sayfası (rulo): yazı satırları okunmaz
  //   F05@elimizde: rulo açılır
  plan('P046', yt('P046'), { over: ytYazi('P046') });
  // P047 · geniş · F06 · Simge sahnesi (vazo frizi): solda düşünen figür, sağda beden, mal ve ün nesneleri uzaklaşır (kese, defne tacı)
  //   F06@düşündüğümüz: sol figür belirir
  //   F06@bedenimiz: sağ nesneler kayar
  plan('P047', yt('P047'), { over: ytYazi('P047') });
  // P049 · yakın · F08 · Epiktetos anlatır, elinde toprak kandil
  //   F08@hırsız#1: kandili kaldırır
  plan('P049', yt('P049'), { over: ytYazi('P049') });
  // P050 · geniş · F09 · Ders odası, öğrenciler dinler
  //   F09@bastırmak: bir öğrenci elini yumruktan açar
  //   F09@ayırmak: Epiktetos başını sallar
  plan('P050', yt('P050'), { over: ytYazi('P050') });
  // P053 · orta · F12 · Ders odası duvarında Sokrates'in (kel, basık burun) vazo frizi; Epiktetos ona bakar
  //   F12@Sokrates: friz belirir
  plan('P053', yt('P053'), { over: ytYazi('P053') });
})();
