// ATINA seti, SAHİP-2: P034, P035, P044, P053, P054. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s2atina_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P034 · geniş · D01 · Pire limanı: kıçı çelenkli kutsal gemi açılır
  //   D01@sefer: yelken dolar
  plan('P034', yt('P034'), { over: ytYazi('P034') });
  // P035 · ayrıntı · D02 · Ufukta gemi; rüzgâr ters, dalgalar
  //   D02@ters: yelken boşalır
  plan('P035', yt('P035'), { over: ytYazi('P035') });
  // P044 · geniş · D11 · Kaçış yolu: dağlar arasından kuzeye giden yol; bir kese para (ayrıntı aynı planda büyür)
  //   D11@Para: kese parlar
  //   D11@Tesalya: yol aydınlanır
  plan('P044', yt('P044'), { over: ytYazi('P044') });
  // P053 · geniş · E01 · Gece hapishane; kapı aralığında ışık
  //   E01@son: ışık titrer
  plan('P053', yt('P053'), { over: ytYazi('P053') });
  // P054 · orta · E02 · Limana giren gemi; sabah hapishane kapısında öğrenciler
  //   E02@Ertesi: geçiş aynı planda: kapıdaki öğrenciler
  //   E02@Platon: öğrencilerin arasında bir boşluk
  plan('P054', yt('P054'), { over: ytYazi('P054') });
})();
