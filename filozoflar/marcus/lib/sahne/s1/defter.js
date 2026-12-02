// DEFTER seti, SAHİP-1: P002, P006, P012, P023, P025, P030. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s1defter_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P002 · yakın · A02 · Defter (kapı Y): ΟΡΑ ΜΗ / ΑΠΟΚΑΙΣΑΡΩΘΗΙΣ / ΜΗ ΒΑΦΗΙΣ satır satır
  //   A02@Sakın: ikinci satır başlar
  //   A02@Sezarlaşma: kalem durur (0,45 sn)
  //   A02@boyaya: üçüncü satır
  plan('P002', yt('P002'), { over: ytYazi('P002') });
  // P006 · ayrıntı · A05 · Defterin kenarı, kandil; papirüs yavaşça sarılır
  //   A05@defterine: kalem bırakılır
  //   A05@okuyan: papirüs sarılır, kandil kısılır
  plan('P006', yt('P006'), { over: ytYazi('P006') });
  // P012 · ayrıntı · B04 · Defterin ilk sayfası: kısa satırlar alt alta (teşekkür listesi), kandil
  //   B04@unutmuyor: kalem bir satırı bitirir
  //   B04@listesi: kamera satırlar boyunca aşağı kayar
  plan('P012', yt('P012'), { over: ytYazi('P012') });
  // P023 · ayrıntı · C08 · Defter: bir bölümün sonunda kısa yer notu ΤΑ ΕΝ ΚΟΥΑΔΟΙΣ ΠΡΟΣ ΤΩΙ ΓΡΑΝΟΥΑΙ yazılır
  //   C08@sonunda: kalem son satıra iner
  //   C08@Granua: satır biter
  plan('P023', yt('P023'), { over: ytYazi('P023') });
  // P025 · yakın · C10 · Papirüste bir örümcek ağı çizimi değil: gerçek küçük örümcek çadır direği yok, masanın köşesinde ağ; kandil ışığında
  //   C10@örümcek: örümcek ağda iner
  plan('P025', yt('P025'), { over: ytYazi('P025') });
  // P030 · yakın · C15 · Defter: Epiktetos'un notlarından bir cümle kopyalanır (iki rulo yan yana)
  //   C15@Epiktetos: eski rulo açılır
  //   C15@öperken: kalem yazar
  //   C15@öleceksin: kalem durur
  //   yazı: künye: Kendime Düşünceler XI.34
  plan('P030', yt('P030'), { over: ytYazi('P030') });
})();
