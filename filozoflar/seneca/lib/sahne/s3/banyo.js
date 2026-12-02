// BANYO seti, SAHİP-3: P053, P054, P056, P057, P060, P061. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s3banyo_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P053 · ayrıntı · F10 · Kandil ve gölge: iki gölge duvarda yan yana; buhar başlar
  //   F10@damarlarını: kandil söner gibi kısılır; gölgeler kıpırdamaz
  plan('P053', yt('P053'), { over: ytYazi('P053') });
  // P054 · orta · F11 · Seneca yatar, Paulina'yı kapıya yönlendirir; köleler Paulina'yı öteki odaya götürür
  //   F11@gecikiyor: Seneca'nın eli yavaşça kalkar
  //   F11@odaya: kapı kapanır
  plan('P054', yt('P054'), { over: ytYazi('P054') });
  // P056 · geniş · F13 · Öteki oda: haberci koşarak gelir; köleler Paulina'nın yanında
  //   F13@ölmeyecek: haberci durur
  //   F13@söylemişti: kısa geri dönüş: E05'in sarılması bir panelde
  plan('P056', yt('P056'), { over: ytYazi('P056') });
  // P057 · yakın · F14 · Paulina'nın kolları sargıyla bağlanır; yüzü yana dönük, gözler kapalı
  //   F14@sargıyla: sargı dolanır
  //   F14@kendinde: Paulina'nın parmakları kıpırdar
  plan('P057', yt('P057'), { over: ytYazi('P057') });
  // P060 · orta · F17 · Seneca kâseyi içer (profil), kâse aşağı iner
  //   F17@Boşuna: eli düşer
  //   F17@soğumuş: nefesi buhar olur
  plan('P060', yt('P060'), { over: ytYazi('P060') });
  // P061 · geniş · F18 · Hamam: buhar her şeyi kaplar; yalnız gölge
  //   F18@buharına: buhar yükselir
  //   F18@yakılıyor: buharın içinden alev değil kor: uzak plan
  //   F18@vasiyetine: duvardaki panellerden biri kararır
  plan('P061', yt('P061'), { over: ytYazi('P061') });
})();
