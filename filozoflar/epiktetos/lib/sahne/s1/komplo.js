// KOMPLO seti, SAHİP-1: P019, P020, P021, P022, P023, P024. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s1komplo_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P019 · orta · C02 · Epaphroditos bir adamı kolundan tutup tahttaki Nero'ya getirir (Nero siluet, defne tacı)
  //   C02@komplo: kapı açılır
  //   C02@getiren: ihbarcı Nero'nun önünde durur (diz çökmez)
  plan('P019', yt('P019'), { over: ytYazi('P019') });
  // P020 · geniş · C03 · Sarayın dışında kapılar birer birer kapanır; sonra bir mektup tomarı bir ulağa verilir
  //   C03@öldürülüyor: üç kapı sırayla kapanır
  //   C03@Seneca: ulak tomarla yola çıkar; uzakta yaşlı bir figür, bir yazı masası
  plan('P020', yt('P020'), { over: ytYazi('P020') });
  // P021 · yakın · C04 · Senatörün profili, dik, togalı
  //   C04@konsül: başını kaldırır
  plan('P021', yt('P021'), { over: ytYazi('P021') });
  // P022 · orta · C05 · İdam yeri: senatör diz çökmüş, boynu uzatılmış; cellat siluet; yalnız gölgeler duvarda
  //   C05@vuruyor: kesme: gölgede kısa hareket
  //   C05@çekiyor: gölge baş geri çekilir
  //   C05@uzatıyor: gölge baş yeniden uzanır; ışık söner
  plan('P022', yt('P022'), { over: ytYazi('P022') });
  // P023 · geniş · C06 · Epaphroditos bir adama yaklaşır; ikisi ayakta, aralarında masa yok
  //   C06@soruyor: Epaphroditos eğilir
  //   C06@efendine: adam başını çevirir, sırtını döner
  plan('P023', yt('P023'), { over: ytYazi('P023') });
  // P024 · yakın · C07 · Epaphroditos'un siluet profili donakalır
  //   C07@efendin: halka bileğinde parlar, sonra söner
  plan('P024', yt('P024'), { over: ytYazi('P024') });
})();
