// SON seti, SAHİP-3: P073, P074, P075, P076. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s3son_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P073 · orta · G09 · İç içe geçiş: yanan mühürlü demet ve açık kitap sayfası
  //   G09@okumadı: demet alevde (açılmaz)
  //   G09@Biz: kitap sayfası çevrilir
  plan('P073', yt('P073'), { over: ytYazi('P073') });
  // P074 · yakın · G10 · Çadırda kandil ve sarılı defter; kandilin ışığı sayfaya düşer
  //   G10@mektuptu: papirüs kendiliğinden açılır gibi rüzgârla kıpırdar
  //   G10@bize: kamera kandile kalkar
  plan('P074', yt('P074'), { over: ytYazi('P074') });
  // P075 · ayrıntı · G11 · Mangal: mühürlü demet, alev henüz yok (son soru)
  //   G11@okumadan: kor parlar, alev yok: soru açık
  plan('P075', yt('P075'), { over: ytYazi('P075') });
  // P076 · geniş · G12 · Bitiş: Atina panosu silik, ortada sönen kandil; son 20 sn bitiş ekranı (büyük öğe oynatma listesi; orta-sağ ve üst boş)
  //   G12@Aristoteles: pano: yürüyen hoca
  //   G12@ekranda: bitiş ekranı alanları açılır
  plan('P076', yt('P076'), { over: ytYazi('P076') });
})();
