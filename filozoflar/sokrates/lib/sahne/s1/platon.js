// PLATON seti, SAHİP-1: P003, P005. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s1platon_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P003 · orta · A03 · Genç Platon (kırmızı figür) taburede, rulo dizlerinde; yazar. Yazı onun elinden çıkar
  //   A03@yazarken: kalem ruloya değer
  //   A03@hastaydı: son satır yazılır: ΠΛΑΤΩΝ ΔΕ … (okunur değil, fırça)
  plan('P003', yt('P003'), { over: ytYazi('P003') });
  // P005 · ayrıntı · A04@Ondan · Platon'un eli ve kalem: satır satır yazı çıkar
  //   A04@eliyle: kalem bir satırı bitirir
  plan('P005', yt('P005'), { over: ytYazi('P005') });
})();
