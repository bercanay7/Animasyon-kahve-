// MAHKEME seti, SAHİP-1: P018, P019, P020, P021, P023, P024, P026, P027, P028, P030, P031, P032, P033. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s1mahkeme_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P018 · geniş · C01 · Halk mahkemesi: basamaklarda yüzlerce yargıç, ortada kürsü; kamera yaklaşır
  //   C01@mahkemeye: kalabalık susar
  //   yazı: MÖ 399
  plan('P018', yt('P018'), { over: ytYazi('P018') });
  // P019 · orta · C02 · Suçlayan konuşur; yargıçlar başlarını çevirir
  //   C02@tanrıları: suçlayanın eli göğe değil kürsüye
  //   C02@gençleri: bakışlar gençlere döner
  plan('P019', yt('P019'), { over: ytYazi('P019') });
  // P020 · ters açı · C03 · Dinleyenler arasında genç Platon
  //   C03@Platon: Platon öne eğilir
  plan('P020', yt('P020'), { over: ytYazi('P020') });
  // P021 · orta · C04 · Sokrates kürsüde konuşur
  //   C04@Aristophanes: geçiş: komedi sahnesi
  plan('P021', yt('P021'), { over: ytYazi('P021') });
  // P023 · yakın · C05 · Yaşlı bir yargıç: gülümser, hatırlar
  //   C05@çocukken: bakışı aşağı kayar
  plan('P023', yt('P023'), { over: ytYazi('P023') });
  // P024 · orta · C06 · Başka bir sanık çocuklarını öne iter, yalvarır (geçmişten bir sahne)
  //   C06@Evde: geçiş: ev
  plan('P024', yt('P024'), { over: ytYazi('P024') });
  // P026 · yakın · C07 · Sokrates yargıçlara konuşur (profil)
  //   C07@felsefeyi: eli açık, avuç yukarı
  plan('P026', yt('P026'), { over: ytYazi('P026') });
  // P027 · geniş · C08 · Sokrates kürsüde, karşısında basamaklar dolusu yargıç; tek başına
  //   C08@tanrıya: gökten tek ışık şeridi (tanrı figürle çizilmez)
  //   C08@Nefes: kamera Sokrates'e yaklaşır
  plan('P027', yt('P027'), { over: ytYazi('P027') });
  // P028 · ayrıntı · C09 · Oy taşları iki kaba düşer; biri doluyor
  //   C09@Suçlu: son taş düşer
  //   C09@otuz: küçük bir taş öbeği öbür kaba kayar ve geri döner
  plan('P028', yt('P028'), { over: ytYazi('P028') });
  // P030 · yakın · C11 · Sokrates başını kaldırır
  //   C11@Delfi: arka planda uzak bir tapınağın ışığı
  //   C11@Sorgulanmamış: ışık söner, Sokrates yargıçlara döner
  plan('P030', yt('P030'), { over: ytYazi('P030') });
  // P031 · orta · C12 · İki kefil ayağa kalkar: yaşlı Kriton ve genç Platon
  //   C12@Kriton: Kriton kalkar
  //   C12@Platon: Platon kalkar
  plan('P031', yt('P031'), { over: ytYazi('P031') });
  // P032 · ayrıntı · C13 · Oy kapları yeniden: taşlar tek kaba
  //   C13@ölümü: kap dolar
  plan('P032', yt('P032'), { over: ytYazi('P032') });
  // P033 · orta · C14 · Sokrates yargıçlara son sözünü söyler; ön planda gençlerin başları
  //   C14@çoğalacak: kalabalıktan gençler başını kaldırır
  //   C14@sert: kamera genç Platon'a
  plan('P033', yt('P033'), { over: ytYazi('P033') });
})();
