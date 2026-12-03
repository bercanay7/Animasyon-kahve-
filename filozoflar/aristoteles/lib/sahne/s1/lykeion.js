// LYKEION seti, SAHİP-1: P006, P008, P009, P010. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s1lykeion_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P006 · yakın · A05 · Aristoteles'in ¾ yüzü, gezinti yolunda durmuş; kuryenin bakışı
  //   A05@bakıyorum: kamera yavaş yaklaşır
  plan('P006', yt('P006'), { over: ytYazi('P006') });
  // P008 · geniş · B02 · Lykeion stoası, uzakta Akropolis (kapı G1)
  //   B02@likeyon: üç figür yürümeye başlar
  ariPlan('P008', sceneG); // K3 kapısının sahnesi (lib/ari.js); sahip kendi plan('P008', …) çizimini yazınca bu satırı onunla değiştirir
  // P009 · orta · B03 · Yürüyerek ders (kapı O; derinlikli, geride olan basamakta)
  //   B03@öğrencileriyle: Aristoteles başını öğrencilere çevirir
  //   B03@Peripatos: durur ve geri döner (ἀνακάμπτοντα)
  ariPlan('P009', sceneO); // K3 kapısının sahnesi (lib/ari.js); sahip kendi plan('P009', …) çizimini yazınca bu satırı onunla değiştirir
  // P010 · ayrıntı · B04 · Masada rulolar, her birinde bir şehir adı (Yunanca); el bir ruloyu yığına ekler
  //   B04@yüz: rulolar çoğalır
  //   B04@anayasasını: yığın masayı doldurur
  plan('P010', yt('P010'), { over: ytYazi('P010') });
})();
