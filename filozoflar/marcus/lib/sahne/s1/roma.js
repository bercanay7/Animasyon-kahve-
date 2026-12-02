// ROMA seti, SAHİP-1: P008, P009, P010, P011, P013, P014, P015, P016, P018, P031. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s1roma_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P008 · geniş · B01 · Roma, Caelius tepesinde bir ev (fresk duvar panosu): avlu, sütunlar; içeride bir oda
  //   B01@çocuk: kamera odaya girer
  //   B01@pelerini: çocuk kaba pelerini omzuna alır
  //   yazı: künye: Historia Augusta, Marcus 2.6
  plan('P008', yt('P008'), { over: ytYazi('P008') });
  // P009 · orta · B01@yerde · Oda: on bir yaşında çocuk yerde, pelerine sarılı, yatar; yanında rulolar
  //   B01@yatıyor: çocuk yere uzanır, pelerini çeker
  plan('P009', yt('P009'), { over: ytYazi('P009') });
  // P010 · yakın · B02 · Anne kapıda (sıcak tenli kadın figürü), elinde post
  //   B02@yalvarınca: anne eğilir
  //   B02@post: küçük yatağa post serilir, çocuk oturur
  plan('P010', yt('P010'), { over: ytYazi('P010') });
  // P011 · orta · B03 · Yıllar sonra: genç adam Marcus (ince sakal), yaşlı hoca (adsız) kitaplığından bir rulo uzatır
  //   B03@armağan: rulo el değiştirir (iki el rulonun iki ucunda; eller değmez)
  //   B03@Epiktetos: rulo açılır: Yunanca satırlar
  plan('P011', yt('P011'), { over: ytYazi('P011') });
  // P013 · geniş · B05 · Saray: imparatorun (adsız, sakallı yaşlı) önünde genç Marcus; arkada fresk duvar
  //   B05@varisleri: imparator başını Marcus'a çevirir
  //   B05@korkuyor: Marcus bir adım geri çekilir, başını eğer
  //   yazı: künye: HA, Marcus 5.3–6
  plan('P013', yt('P013'), { over: ytYazi('P013') });
  // P014 · orta · B06 · 161: tahtta Marcus (sakal dolgun); yerde hâlâ kaba pelerin katlı duruyor
  //   B06@161: defne tacı kendi elinde, başına koyar
  //   B06@çocuk: kamera yerde katlı pelerine iner
  plan('P014', yt('P014'), { over: ytYazi('P014') });
  // P015 · yakın · C01 · Saray terasında Marcus (profil, yakın), elinde rulo; arkada kent
  //   C01@felsefe: rüzgâr ruloyu elinden kaydırır, Marcus kente döner
  plan('P015', yt('P015'), { over: ytYazi('P015') });
  // P016 · orta · C02 · Roma sokağı uzaktan (fresk panosu): kapılar kapalı, araba örtülü yükle yavaşça geçer
  //   C02@salgın: kapılar birer birer kapanır
  //   C02@arabalarla: örtülü araba geçer (yük örtülü, beden görünmez)
  //   yazı: künye: HA, Marcus 13.3
  plan('P016', yt('P016'), { over: ytYazi('P016') });
  // P018 · orta · C04 · Meydan: masalarda saray eşyaları (vazo, kandil, süs kutusu), alıcılar sırasız; Marcus kenarda
  //   C04@vergi: hazine sandığı açılır, boş
  //   C04@süslerini: bir alıcı bir kolyeyi kaldırır
  //   C04@satışa: Marcus başını çevirir
  //   yazı: künye: HA, Marcus 17.4
  plan('P018', yt('P018'), { over: ytYazi('P018') });
  // P031 · geniş · C16 · Saray bahçesi: küçük çocuk siluetleri birer birer solar; yalnız biri kalır ve büyür (çocuk Commodus)
  //   C16@kaybetti: siluetler solar (mezar, tabut yok)
  //   C16@Commodus: kalan çocuk büyür: genç Commodus (sakalsız, kısa düz saç)
  plan('P031', yt('P031'), { over: ytYazi('P031') });
})();
