// HUCRE seti, SAHİP-2: P036, P037, P040, P041, P042, P043, P045, P047, P050, P051, P055, P056, P057, P058, P059, P060, P061, P062, P063, P064. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s2hucre_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P036 · orta · D03 · Hücre: Sokrates oturur, ayak bileğinde belirsiz bir halka
  //   D03@bekledi: pencereden ışık kayar
  plan('P036', yt('P036'), { over: ytYazi('P036') });
  // P037 · yakın · D04 · Sokrates balmumu tableti dizine koyar; tablet arkadan görünür, yazı görünmez
  //   D04@şiir: kalem tablete değer
  plan('P037', yt('P037'), { over: ytYazi('P037') });
  // P040 · ayrıntı · D07 · Tablet: balmumu güneşte yumuşar, iz silinir
  //   D07@şüpheli: tablet boşalır
  plan('P040', yt('P040'), { over: ytYazi('P040') });
  // P041 · geniş · D08 · Şafak öncesi: gardiyan kapıyı açar, Kriton girer
  //   D08@iyilik: gardiyan başını eğip geri çekilir
  plan('P041', yt('P041'), { over: ytYazi('P041') });
  // P042 · orta · D09 · Kapı B planı: Sokrates yana dönük uyur, örtü göğsünde, bir kol dışarıda, göğüs nefesle iner kalkar; Kriton taburede, elleri dizinde (merkez notu 3: E…
  //   D09@kıyamadı: Kriton elini uzatır, geri çeker
  //   D09@bekledi: pencere ağarır
  plan('P042', yt('P042'), { over: ytYazi('P042') });
  // P043 · yakın · D10 · Kriton'un yüzü: endişe
  //   D10@Sokrates: Sokrates uyanmış, sakin (yakına kesme yok; Kriton'un yüzünden Sokrates'e yatay kayma)
  plan('P043', yt('P043'), { over: ytYazi('P043') });
  // P045 · orta · D12 · Kriton ayağa kalkar, kapıyı gösterir
  //   D12@büyütecektin: Kriton oturur, başı önde
  plan('P045', yt('P045'), { over: ytYazi('P045') });
  // P047 · yakın · D14 · Sokrates kapıya bakar
  //   D14@şehir: gözleri kısılır
  plan('P047', yt('P047'), { over: ytYazi('P047') });
  // P050 · yakın · D17 · Sokrates Kriton'a döner
  //   D17@duyamıyorum: gözlerini kapar
  plan('P050', yt('P050'), { over: ytYazi('P050') });
  // P051 · geniş · D18 · Kriton başı önde; Sokrates yerinde oturur (B02'deki komutanın duruşunun aynası)
  //   D18@kaçmadı: kapı yavaşça kapanır
  //   D18@yerinde: kamera durur
  plan('P051', yt('P051'), { over: ytYazi('P051') });
  // P055 · orta-yakın · E03 · İçeride Ksanthippe, kucağında küçük oğul, Sokrates'in yanında
  //   E03@oturuyordu: Ksanthippe başını kaldırır
  plan('P055', yt('P055'), { over: ytYazi('P055') });
  // P056 · yakın · E04 · Ksanthippe haykırır (profil, ağız açık)
  //   E04@son: eli göğsüne
  plan('P056', yt('P056'), { over: ytYazi('P056') });
  // P057 · orta · E05 · Sokrates Kriton'a bakar; Kriton'un adamları Ksanthippe'yi götürür, göğsünü döver
  //   E05@götürdü: kapı kapanır
  plan('P057', yt('P057'), { over: ytYazi('P057') });
  // P058 · geniş · E06 · Öğrenciler hücrede dağınık oturur, gün ışığı kayar (zaman geçer)
  //   E06@ruha: ışık turuncuya döner
  plan('P058', yt('P058'), { over: ytYazi('P058') });
  // P059 · orta · E07 · Kriton sorar
  //   E07@isteğin: Kriton öne eğilir
  plan('P059', yt('P059'), { over: ytYazi('P059') });
  // P060 · yakın · E08 · Sokrates cevap verir
  //   E08@yolu: eli kapıyı değil öğrencileri gösterir
  plan('P060', yt('P060'), { over: ytYazi('P060') });
  // P061 · orta · E09 · Sokrates güler
  //   E09@kaçmayayım: omuzları sarsılır
  plan('P061', yt('P061'), { over: ytYazi('P061') });
  // P062 · yakın · E10 · Sokrates kendi göğsüne dokunur
  //   E10@cesedi: geçiş aynı planda: boş yatak
  plan('P062', yt('P062'), { over: ytYazi('P062') });
  // P063 · geniş · E11 · Öğrenciler dinler; konuşan Sokrates (kurye'nin yorumu)
  //   E11@konuşması: kamera öğrencilerin yüzlerine kayar
  plan('P063', yt('P063'), { over: ytYazi('P063') });
  // P064 · orta · E12 · Çocuklar ve ailenin kadınları gelir; Sokrates konuşur; giderler
  //   E12@gönderdi: kapı kapanır
  plan('P064', yt('P064'), { over: ytYazi('P064') });
})();
