// SARAY seti, SAHİP-3: P044, P045, P046, P063. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s3saray_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P044 · geniş · F01 · Saray gece: Neron'un penceresinde ışık
  //   F01@nasıl: ışık söner
  plan('P044', yt('P044'), { over: ytYazi('P044') });
  // P045 · orta · F02 · Sorgu: zincirli bir sanık konuşur (yüz göstermez), muhafızlar
  //   F02@komplo: muhafızlar yaklaşır
  //   F02@adını: sanık başını kaldırır
  plan('P045', yt('P045'), { over: ytYazi('P045') });
  // P046 · yakın · F03 · Neron'un eli bir mührü kaldırır
  //   F03@kılıçla: mühür basılır
  plan('P046', yt('P046'), { over: ytYazi('P046') });
  // P063 · orta · G01 · Roma sokağı: kadınlar ve adamlar fısıldaşır; uzakta Paulina'nın evi
  //   G01@korktuğu: fısıltı yayılır
  //   G01@yenildi: bir kapı kapanır
  plan('P063', yt('P063'), { over: ytYazi('P063') });
})();
