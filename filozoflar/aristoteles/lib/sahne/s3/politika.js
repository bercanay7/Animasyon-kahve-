// POLITIKA seti, SAHİP-3: P043, P044, P047, P048. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s3politika_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P043 · yakın · E08 · Aynı el, genç: Politika rulosuna yazar
  //   E08@Politika: rulo açılır
  plan('P043', yt('P043'), { over: ytYazi('P043') });
  // P044 · ayrıntı · E09 · Sütun yazısı (1255a1–2 Yunancası) kamera boyunca kayar
  //   E09@köle: kayma durur
  plan('P044', yt('P044'), { over: ytYazi('P044') });
  // P047 · yakın · E12 · Politika'nın son sütunları; 1330a32–33 satırı
  //   E12@ödül: satır parlar
  //   E12@anlatacağız: kalem satırın sonunda durur
  plan('P047', yt('P047'), { over: ytYazi('P047') });
  // P048 · ayrıntı · E13 · Satırdan sonra boş sütun; rulo yarım kesilmiş kenarla biter
  //   E13@yarım: kamera boş sütunda durur
  plan('P048', yt('P048'), { over: ytYazi('P048') });
})();
