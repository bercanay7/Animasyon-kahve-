// HUCRE seti, SAHİP-3: P066, P067, P068, P069, P070, P071, P072, P073, P074, P075, P076, P077, P078, P079, P081. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s3hucre_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P066 · orta · E14 · Görevli ağlar, döner, çıkar
  //   E14@çıktı: kapı aralığı
  plan('P066', yt('P066'), { over: ytYazi('P066') });
  // P067 · yakın · E15 · Kriton pencereyi gösterir: tepelerde güneş
  //   E15@acele: Kriton'un eli iner
  plan('P067', yt('P067'), { over: ytYazi('P067') });
  // P068 · orta · E16 · Sokrates başını iki yana sallar
  //   E16@gülünç: ellerini dizine koyar
  plan('P068', yt('P068'), { over: ytYazi('P068') });
  // P069 · geniş · E17 · BEDEL: bir adam elinde kâseyle girer
  //   E17@zehir: kâse tek sıcak nokta
  plan('P069', yt('P069'), { over: ytYazi('P069') });
  // P070 · yakın · E18 · Kapı C planı: Sokrates kâseyi alır; kâse derin, iç yüzü görünür (merkez notu 1); kol tek kontur (notu 2)
  //   E18@Titremedi: el sabit
  //   E18@baktı: göz adama
  plan('P070', yt('P070'), { over: ytYazi('P070') });
  // P071 · orta · E19 · Arkadan: Sokrates kâseyi kaldırır ve içer (siluet; dudağa yakın plan yok)
  //   E19@içti: kâse iner, boş
  plan('P071', yt('P071'), { over: ytYazi('P071') });
  // P072 · geniş · E20 · Öğrenciler ağlar; Kriton kalkıp çıkar; biri yüzünü örter
  //   E20@Kriton: Kriton kapıya
  //   E20@ağlamaya: bir öğrenci başını eğer
  plan('P072', yt('P072'), { over: ytYazi('P072') });
  // P073 · orta · E21 · Sokrates azarlar; öğrenciler susar
  //   E21@sustular: herkes başını kaldırır
  plan('P073', yt('P073'), { over: ytYazi('P073') });
  // P074 · geniş · E22 · Sokrates hücrede yürür, sonra uzanır
  //   E22@uzandı: yatağa uzanır
  plan('P074', yt('P074'), { over: ytYazi('P074') });
  // P075 · ayrıntı · E23 · Zehri veren adamın eli Sokrates'in ayağına
  //   E23@Hissetmiyordu: el çekilir
  plan('P075', yt('P075'), { over: ytYazi('P075') });
  // P076 · orta · E24 · Yatakta Sokrates; örtü yüzüne çekili (himation, kıvrımlı, renkli; D09'dan ayrışır)
  //   E24@örtülmüştü: ışık soğur
  plan('P076', yt('P076'), { over: ytYazi('P076') });
  // P077 · yakın · E25 · Örtü açılır; son söz (profil)
  //   E25@horoz: dudaklar kıpırdar
  //   E25@unutma: baş yastığa döner
  plan('P077', yt('P077'), { over: ytYazi('P077') });
  // P078 · orta · E26 · Kriton eğilir, sorar; cevap yok
  //   E26@gelmedi: sessizlik
  plan('P078', yt('P078'), { over: ytYazi('P078') });
  // P079 · ayrıntı · E27 · Kriton'un eli: gözleri kapar (yüz kadrajın dışında)
  //   E27@kapadı: el iner
  plan('P079', yt('P079'), { over: ytYazi('P079') });
  // P081 · geniş · E29 · Hücre kararır; öğrenciler kapıda
  //   E29@adili: son ışık söner
  plan('P081', yt('P081'), { over: ytYazi('P081') });
})();
