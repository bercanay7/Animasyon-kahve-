// KITAP seti, SAHİP-2: P030, P031, P032. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s2kitap_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P030 · orta · D05 · Açık rulo: Mutlu Yaşam Üzerine; rulonun kenarında eleştirmenin gölgesi
  //   D05@eleştirmeni: gölge rulodan çıkıp yanında durur
  plan('P030', yt('P030'), { over: ytYazi('P030') });
  // P031 · yakın · D06 · Eleştirmenin her sorusunda bir nesne: şarap testisi, küpe, masa
  //   D06@şarabın: eski bir amfora
  //   D06@küpeleri: bir çift küpe (Paulina'ya takılmaz)
  plan('P031', yt('P031'), { over: ytYazi('P031') });
  // P032 · ters açı · D07 · Seneca eleştirmene döner, rulo elinde
  //   D07@bilge: Seneca rulodan başını kaldırır
  //   yazı: künye: Seneca, De Vita Beata XVII–XVIII
  plan('P032', yt('P032'), { over: ytYazi('P032') });
})();
