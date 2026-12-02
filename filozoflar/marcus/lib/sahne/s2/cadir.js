// CADIR seti, SAHİP-2: P032, P040, P042, P043, P044. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s2cadir_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P032 · orta · D01 · Çadır: Marcus rulosunu sarar; kapı aralığına bakar
  //   D01@ihanetle: kapı kanadı açılır, haberci gölgesi
  plan('P032', yt('P032'), { over: ytYazi('P032') });
  // P040 · orta · E01 · Çadır: haberci kapıda; Marcus ayağa kalkar
  //   E01@haber: haberci içeri bir adım
  plan('P040', yt('P040'), { over: ytYazi('P040') });
  // P042 · orta · E03 · Çadırın önü: iki asker örtülü bir sepetle gelir; Marcus kapıda başını çevirir
  //   E03@götürüyorlar: askerler yaklaşır
  //   E03@dayanamıyor: Marcus başını çevirir
  //   E03@gömülmesini: Marcus el işaretiyle durdurur (kol bükük, avuç aşağı); askerler geri döner
  plan('P042', yt('P042'), { over: ytYazi('P042') });
  // P043 · yakın · E04 · Marcus masada, yalnız; kandil; defter kapalı
  //   E04@bedeli: kandil alevi küçülür
  //   E04@alındı: Marcus elini defterin üstüne koyar
  plan('P043', yt('P043'), { over: ytYazi('P043') });
  // P044 · geniş · E05 · Askerler bir sandık getirir; sandık açılır: bağlı yazılar
  //   E05@sandıklarında: sandık açılır
  //   E05@getiriliyor: yazılar masaya konur
  plan('P044', yt('P044'), { over: ytYazi('P044') });
})();
