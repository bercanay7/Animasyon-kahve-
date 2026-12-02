// DERS seti, SAHİP-3: P063, P064, P065, P066, P067. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s3ders_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P063 · orta · G10 · Yaşlı Epiktetos ders odasında; bacak görünmez (masa/khiton)
  //   G10@birkaç: Epiktetos konuşur
  //   G10@söylemeden: susar
  plan('P063', yt('P063'), { over: ytYazi('P063') });
  // P064 · geniş · G11 · Duvardaki Sokrates frizi aydınlanır
  //   G11@Sokrates: friz
  //   G11@isteyerek: frizdeki hücre kapısı açık
  plan('P064', yt('P064'), { over: ytYazi('P064') });
  // P065 · yakın · G12 · Kapı C: Epiktetos'un yüzü ve toprak kandil
  //   G12@yakınıyor: bir öğrencinin sesi (görünmez)
  //   G12@köle: baş hafif kalkar, alev kıpırdar
  //   G12@kızacaksın: sakin bakış
  plan('P065', yt('P065'), { over: ytYazi('P065') });
  // P066 · ayrıntı · G13 · Kandil alevi ve gölgesi duvarda
  //   G13@iradenin: alev sabitlenir
  plan('P066', yt('P066'), { over: ytYazi('P066') });
  // P067 · orta · G14 · Epiktetos yalnız, öğrenciler gitmiş; değneğine bakar
  //   G14@köleydi: değnek
  //   G14@bacağıyla: eli dizine konar
  plan('P067', yt('P067'), { over: ytYazi('P067') });
})();
