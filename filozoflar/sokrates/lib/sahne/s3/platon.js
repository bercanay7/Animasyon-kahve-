// PLATON seti, SAHİP-3: P082, P083, P084, P097. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s3platon_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P082 · orta · F01 · Kapı D planı: Platon rulo dizlerinde yazar (kırmızı figür)
  //   F01@anlattırır: kalem satır sonuna
  plan('P082', yt('P082'), { over: ytYazi('P082') });
  // P083 · yakın · F02 · Rulo ve el; 'hastaydı' sözcüğünde plan içinde beyaz zemine geçiş (sır kazınır)
  //   F02@mahkemede: rulo üstünde iki satır parlar
  //   F02@hastaydı: GEÇİŞ: kırmızı figür → beyaz zeminli lekythos
  plan('P083', yt('P083'), { over: ytYazi('P083') });
  // P084 · ayrıntı · F03 · Rulodaki 'ΟΙΜΑΙ' (sanırım) sözcüğü; kalem havada durur
  //   F03@susar: kalem iner
  plan('P084', yt('P084'), { over: ytYazi('P084') });
  // P097 · yakın · F16 · Platon yazar (beyaz zemin); rulodaki Sokrates figürü kalemin altında
  //   F16@öğrencinin: kalem durur
  plan('P097', yt('P097'), { over: ytYazi('P097') });
})();
