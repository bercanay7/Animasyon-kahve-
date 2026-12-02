// KAYNAK seti, SAHİP-3: P055, P056, P057, P058, P059, P060, P061, P062. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s3kaynak_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P055 · orta · G02 · Kelsos (adsız siluet yazıcı) yazar; bacak sahnesi onun rulosundan çıkar (efendinin elleri)
  //   G02@Kelsos: yazıcı belirir
  //   G02@yarım: rulo uzar: aradaki yıllar (çizgiler)
  plan('P055', yt('P055'), { over: ytYazi('P055') });
  // P056 · ayrıntı · G03 · Kelsos'un rulosu ufalanır; satırlar başka bir kitaba geçer (kodeks, süssüz)
  //   G03@kayboldu: rulo toza döner
  //   G03@kaldı: iki satır yeni sayfada kalır
  plan('P056', yt('P056'), { over: ytYazi('P056') });
  // P057 · yakın · G04 · Satırda boşluk: efendinin adının yeri boş; yalnız 'efendisi'
  //   G04@adı: boşluk parlar
  //   G04@efendisi: kelime kalır
  plan('P057', yt('P057'), { over: ytYazi('P057') });
  // P058 · orta · G05 · İkinci anlatı: genç, zayıf Epiktetos değnekle yürür (efendi yok)
  //   G05@yorumcu: sayfa
  //   G05@topal: topal yürüyüş
  //   G05@nedenini: figür durur
  plan('P058', yt('P058'), { over: ytYazi('P058') });
  // P059 · ayrıntı · G06 · Bizans sözlüğünün sayfası ve ostrakon ΥΠΟ ΡΕΥΜΑΤΟΣ (kapak B)
  //   G06@sözlüğü: sayfa açılır
  //   G06@hastalık: ostrakon belirir
  plan('P059', yt('P059'), { over: ytYazi('P059') });
  // P060 · geniş · G07 · Üçüncü anlatı: hasta yatağında genç (örtü göğüste, yüz açık), yanında kandil
  //   G07@işkence: solda bacak sahnesi silinir
  //   G07@yatağı: yatak belirir
  plan('P060', yt('P060'), { over: ytYazi('P060') });
  // P061 · orta · G08 · Üç anlatı yan yana: efendinin elleri / topal yürüyüş / hasta yatağı
  //   G08@Kelsos: sol parlar
  //   G08@hastalığa: sağ parlar
  plan('P061', yt('P061'), { over: ytYazi('P061') });
  // P062 · yakın · G09 · Tek satır (Kelsos) ve boş ad yeri; yanında Epaphroditos'un silueti soluklaşır
  //   G09@tek: satır
  //   G09@Epaphroditos: siluet soluklaşır
  plan('P062', yt('P062'), { over: ytYazi('P062') });
})();
