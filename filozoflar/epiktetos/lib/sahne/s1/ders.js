// DERS seti, SAHİP-1: P009, P010, P015, P017, P025, P026, P027. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s1ders_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P009 · orta · B03 · Nikopolis ders odasının duvarında fresk gibi bir pano: Epaphroditos; yaşlı Epiktetos ona bakar
  //   B03@efendisi: pano belirir
  //   B03@nasıl: Epiktetos öğrencilere döner
  plan('P009', yt('P009'), { over: ytYazi('P009') });
  // P010 · geniş · B04 · Ders odası geniş: Epiktetos anlatır, öğrenciler dağınık
  //   B04@iki: Epiktetos iki parmak kaldırır (yumruk değil, el yan)
  plan('P010', yt('P010'), { over: ytYazi('P010') });
  // P015 · geniş · B09 · Ders odası: öğrenciler gülüyor (omuz sarsılır), Epiktetos el kaldırır
  //   B09@gülüyor: öğrencilerin omuzları sarsılır
  //   B09@hayır: Epiktetos başını iki yana sallar
  plan('P015', yt('P015'), { over: ytYazi('P015') });
  // P017 · orta · B11 · Epiktetos'un yüzü ve değneği; bacak masanın/khitonun arkasında, görünmez
  //   B11@alayla: kaş kalkar
  //   B11@bacağından: kamera bacağa inecekken durur, yukarı döner
  plan('P017', yt('P017'), { over: ytYazi('P017') });
  // P025 · orta · C08 · Ders odasına dönüş: Epiktetos ayağa kalkar (değnekle), bir öğrenciyi zorba gibi karşısına alır (oyun)
  //   C08@zorba: öğrenci kaşlarını çatıp öne çıkar (yumruk yok)
  plan('P025', yt('P025'), { over: ytYazi('P025') });
  // P026 · yakın · C09 · Epiktetos'un yüzü, sakin
  //   C09@zincire: kamera aşağı kayar: bacağın üstünde (görünmeyen) zincirin gölgesi
  //   C09@irademe: kamera yüze döner
  //   C09@Zeus: gülümser
  plan('P026', yt('P026'), { over: ytYazi('P026') });
  // P027 · geniş · C10 · Öğrenciler ve Epiktetos; duvarda iki yarım daire: elinde olan / olmayan (yazısız simge: açık el ve kapalı kapı)
  //   C10@hapse: öğrenci 'zorba' güler, oyun biter
  //   C10@ayırmak: Epiktetos iki eli ayrı tutar: biri açık, biri bırakır
  plan('P027', yt('P027'), { over: ytYazi('P027') });
})();
