// VASIYET seti, SAHİP-3: P036, P038, P039, P040, P041, P042, P050, P052. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s3vasiyet_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P036 · geniş · E01 · Khalkis: deniz kıyısında ev; içeri girilir
  //   E01@yazdırıyor: kamera odaya girer
  plan('P036', yt('P036'), { over: ytYazi('P036') });
  // P038 · yakın · E03 · Yatakta Aristoteles yazdırır, kâtip yazar (kapı Y1)
  //   E03@kemikleri: Aristoteles bir an susar, başını çevirir
  plan('P038', yt('P038'), { over: ytYazi('P038') });
  // P039 · ayrıntı · E04 · Kâtibin tableti, satırlar
  //   E04@davrandı: kâtip başını kaldırır
  plan('P039', yt('P039'), { over: ytYazi('P039') });
  // P040 · ters açı · E05 · Kapı aralığında beklenen gençler (azat edilecekler), yüzleri ayrık
  //   E05@hemen: biri öne adım atar
  //   E05@evlendiğinde: ötekiler bekler
  plan('P040', yt('P040'), { over: ytYazi('P040') });
  // P041 · orta · E06 · Rulo açılır, 'satılmasın' satırı (kapı Y2–Y4); 'azat'ta genç eşikte geri bakıp çıkar
  //   E06@satılmasın: rulo açılır
  //   E06@azat: kapı aralanır, genç çıkar
  ariPlan('P041', sceneY); // K3 kapısının sahnesi (lib/ari.js); sahip kendi plan('P041', …) çizimini yazınca bu satırı onunla değiştirir
  // P042 · ayrıntı · E07 · Kâtibin tabletinde başka satırlar; kapı yine kapanır
  //   E07@değil: kapı kapanır
  plan('P042', yt('P042'), { over: ytYazi('P042') });
  // P050 · geniş · G01 · Khalkis evi dışarıdan, akşam (açık); kapı kapalı
  //   G01@öldü: pencerede ışık söner
  plan('P050', yt('P050'), { over: ytYazi('P050') });
  // P052 · yakın · G03 · Kırmızı figür: Aristoteles'in eli vasiyet rulosunu kâtibe uzatır
  //   G03@Gitti: el çekilir
  //   G03@yaptı: rulo kâtibin elinde kalır
  plan('P052', yt('P052'), { over: ytYazi('P052') });
})();
