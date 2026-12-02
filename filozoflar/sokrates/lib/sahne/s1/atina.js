// ATINA seti, SAHİP-1: P006, P015, P017, P029. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s1atina_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P006 · orta-yakın · A05 · Gece Atina: hapishane bir yanda; kamera uzaktaki bir evin yanan penceresine (Platon) kayar (işaretli canlandırma)
  //   A05@öğrenciye: kamera pencerede durur, lamba titrer
  plan('P006', yt('P006'), { over: ytYazi('P006') });
  // P015 · geniş · B08 · Savaşın sonu: uzun surların taşları sökülür; kent sönük
  //   B08@otuz: basamakta oturan otuz kişilik kurul belirir (yarım daire, sırasız)
  //   B08@akrabaları: kuruldan iki figür hafifçe aydınlanır
  plan('P015', yt('P015'), { over: ytYazi('P015') });
  // P017 · orta-yakın · B10 · Pnyx: halk yeniden toplanır; gökyüzü açılır
  //   B10@mahkemeye: bir görevli Sokrates'in kapısına gelir, elinde çağrı (yazısız)
  plan('P017', yt('P017'), { over: ytYazi('P017') });
  // P029 · geniş · C10 · Simgesel: kent kapıları; yolda yaşlı bir adam (canlandırma)
  //   C10@kovulurum: kapılar birer birer kapanır
  plan('P029', yt('P029'), { over: ytYazi('P029') });
})();
