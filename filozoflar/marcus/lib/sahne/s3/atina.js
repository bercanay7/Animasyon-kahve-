// ATINA seti, SAHİP-3: P054, P055. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s3atina_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P054 · geniş · F01 · Atina (fresk panosu): Akropolis silueti, stoa
  //   F01@Atina: kamera stoaya iter
  plan('P054', yt('P054'), { over: ytYazi('P054') });
  // P055 · orta · F02 · Dört kürsü: biri Peripatos (yürüyen hoca ve öğrenciler)
  //   F02@hocalar: kürsülere birer hoca oturur
  //   F02@Aristoteles: yürüyen hoca ve öğrenciler öne çıkar
  //   yazı: künye: Cassius Dio 72.31; Philostratos, Sofistlerin Hayatları II.2
  plan('P055', yt('P055'), { over: ytYazi('P055') });
})();
