// CARSI seti, SAHİP-1: P007, P008, P009, P010, P011, P012, P013, P014, P016. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s1carsi_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P007 · geniş · B01 · Çarşı: stoa, tezgâhlar, dağınık kalabalık; yalınayak Sokrates yürür (araclar/hareket)
  //   B01@durduruyor: bir tezgâhçının önünde durur, adam dönüp bakar
  plan('P007', yt('P007'), { over: ytYazi('P007') });
  // P008 · orta · B02 · Sokrates ve miğferli komutan (Lakhes, ad yok) karşılıklı ama yan yana; komutan kalkanına dayanır
  //   B02@kalır: komutan kalkanı yere sağlam basar
  //   B02@kaçmaz: başını iki yana sallar
  plan('P008', yt('P008'), { over: ytYazi('P008') });
  // P009 · yakın · B03 · Sokrates sorar (profil, el açık)
  //   B03@İskitler: sözcükte geçiş: yakın plandan çıkılır
  plan('P009', yt('P009'), { over: ytYazi('P009') });
  // P010 · geniş · B03@İskitler · Vazo frizi gibi: İskit atlı okçular geri çekilirken dönüp ok atar (kırmızı figürün bilinen motifi)
  //   B03@korkak: atlılar çerçeveden çıkar
  plan('P010', yt('P010'), { over: ytYazi('P010') });
  // P011 · ters açı · B04 · Komutanın yüzü: kaşları çatılır, susar
  //   B04@Devlet: geçiş: devlet adamları
  plan('P011', yt('P011'), { over: ytYazi('P011') });
  // P012 · orta · B04@Devlet · Bir devlet adamı Sokrates'ten öfkeyle uzaklaşır; çevredekiler fısıldaşır
  //   B04@nefret: adam elini savurur, döner gider
  plan('P012', yt('P012'), { over: ytYazi('P012') });
  // P013 · geniş · B06 · Sokrates'in peşinde gençler; içlerinden biri öne çıkar
  //   B06@Platon: genç Platon başını kaldırır (yüzü ilk kez)
  plan('P013', yt('P013'), { over: ytYazi('P013') });
  // P014 · orta · B07 · Dionysos tiyatrosunun önünde Platon, kolunda rulolar; Sokrates konuşur, Platon dinler
  //   B07@ateşe: Platon ruloları mangala bırakır; alev yükselir (renk tek sıcak nokta)
  plan('P014', yt('P014'), { over: ytYazi('P014') });
  // P016 · orta · B09 · Tholos (yuvarlak yapı) önünde beş adam; görevli bir yönü gösterir
  //   B09@Dördü: dördü bir yöne yürür
  //   B09@evine: Sokrates ters yöne, tek başına yürür (araclar/hareket)
  plan('P016', yt('P016'), { over: ytYazi('P016') });
})();
