// YOL seti, SAHİP-2: P032, P034, P036, P037, P041. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s2yol_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P032 · orta · D05 · Vazoya dönüş: Epiktetos (genç yetişkin) bir kapıdan çıkar, değnekle
  //   D05@özgürlüğüne: kapı arkasında kapanır
  //   D05@söylemiyor: omuz silker
  plan('P032', yt('P032'), { over: ytYazi('P032') });
  // P034 · ayrıntı · E01 · Bir tomar: ferman, mühür (Roma kartalı yok, yazısız)
  //   E01@mal: mühür basılır
  plan('P034', yt('P034'), { over: ytYazi('P034') });
  // P036 · yakın · E03 · Epiktetos'un yüzü, kapı eşiğinde
  //   E03@filozof: başını kaldırır, yürür
  plan('P036', yt('P036'), { over: ytYazi('P036') });
  // P037 · geniş · E04 · Deniz ve küçük gemi; sonra Nikopolis kıyısı, topal adam değnekle iner
  //   E04@denizi: gemi denizde ilerler
  //   E04@Nikopolis: kıyı belirir, figür iner (araclar/hareket, topal yürüyüş)
  plan('P037', yt('P037'), { over: ytYazi('P037') });
  // P041 · geniş · E08 · İki yarım: solda fresk koridoru kararır, sağda vazo ders odası aydınlanır (sözcüğe bağlı palet değişimi, plan içinde)
  //   E08@saraydan: sol yarı söner
  //   E08@sürgünden: sağ yarı aydınlanır
  plan('P041', yt('P041'), { over: ytYazi('P041') });
})();
