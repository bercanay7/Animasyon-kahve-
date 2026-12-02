// YOLCULUK seti, SAHİP-3: P066, P067, P068, P069, P070, P071. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s3yolculuk_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P066 · geniş · G02 · 4. yy: bir hatip kürsüde (adsız); kalabalık; defter yok
  //   G02@hiç: boş raflar
  //   G02@hatibin: hatip konuşur (kol bükük)
  //   yazı: künye: Themistios, Söylev VI (364)
  plan('P066', yt('P066'), { over: ytYazi('P066') });
  // P067 · orta · G03 · Yüzyıllar: toz, rafta boşluk; ışık değişir
  //   G03@sessizlik: toz zerreleri
  plan('P067', yt('P067'), { over: ytYazi('P067') });
  // P068 · yakın · G04 · Bizanslı kitap meraklısı masada (adsız; dinî simge yok): dağılmak üzere eski nüsha, kandil
  //   G04@mektup: kalem mektuba yazar
  //   G04@dağılmak: eski nüshanın sayfası kopar
  //   yazı: künye: Arethas'ın Demetrios'a mektubu (~900)
  plan('P068', yt('P068'), { over: ytYazi('P068') });
  // P069 · ayrıntı · G05 · İki nüsha yan yana; eski olan bağlanıp haberciye
  //   G05@Yenisini: yeni nüsha kapanır
  //   G05@gönderiyor: eski nüsha el değiştirir
  plan('P069', yt('P069'), { over: ytYazi('P069') });
  // P070 · geniş · G06 · 1559 Zürih baskı atölyesi: pres, mürekkep, asılı kurumakta sayfalar
  //   G06@basılıyor: pres iner
  //   G06@kayboluyor: el yazması rafından kaybolur (boş yer)
  plan('P070', yt('P070'), { over: ytYazi('P070') });
  // P071 · orta · G07 · İki kaynak: basılı sayfa ve bir el yazması, yan yana; aralarında boş yer
  //   G07@baskıya: basılı sayfa
  //   G07@Vatikan: el yazması
  plan('P071', yt('P071'), { over: ytYazi('P071') });
})();
