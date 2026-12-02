// SARAY seti, SAHİP-1: P007, P008, P011, P012, P013, P014, P016, P018. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s1saray_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P007 · geniş · B01 · Vazo zemininden saraya: kapıdan dışa açılan sıva maskesi (kapı A); koridorda tomarlı Epaphroditos
  //   B01@sarayı: plan içinde fresk geçişi
  //   B01@tomarlarıyla: koridorda yürüyen figür (walk.js)
  //   B01@Epaphroditos: figür durur, profil
  plan('P007', yt('P007'), { over: ytYazi('P007') });
  // P008 · yakın · B02 · Epaphroditos'un siluet profili; bileğinde eski bir iz yerine altın halka (azatlı)
  //   B02@köleydi: kısa an: aynı profil bir an kil renginde (köle) sonra siluete döner
  //   B02@azatlı: halka parlar
  plan('P008', yt('P008'), { over: ytYazi('P008') });
  // P011 · orta · B05 · Saray avlusu: Epaphroditos ayakkabıcı köleyi bir alıcıya verir
  //   B05@satıyor: alıcı köleyi götürür (walk.js)
  plan('P011', yt('P011'), { over: ytYazi('P011') });
  // P012 · geniş · B06 · Sarayın imparatorluk kanadı: ayakkabıcı şimdi imparatorun adamlarının arasında, elinde sandalet
  //   B06@alıyor: kapı açılır
  //   B06@ayakkabıcısı: ayakkabıcı başı dik yürür
  plan('P012', yt('P012'), { over: ytYazi('P012') });
  // P013 · yakın · B07 · Epaphroditos ayakkabıcıya saygıyla eğilir (dizden değil, baş eğer), elinde tomar
  //   B07@sorsa: bir köle kapıdan bakar
  //   B07@danışıyor: Epaphroditos ayakkabıcının yanına oturur
  plan('P013', yt('P013'), { over: ytYazi('P013') });
  // P014 · orta · B08 · Bir adam Epaphroditos'un dizlerine kapanır, ağlar
  //   B08@kapanıp: adam diz çöker (gövde dik, eller dizlerde)
  //   B08@milyon: elindeki kesenin ağzı açılır, para görünür
  plan('P014', yt('P014'), { over: ytYazi('P014') });
  // P016 · yakın · B10 · Epaphroditos'un şaşkın profili, adama eğilir
  //   B10@zavallı: el adamın omzuna değmeden durur
  plan('P016', yt('P016'), { over: ytYazi('P016') });
  // P018 · geniş · C01 · Saray koridoru gece; fısıldaşan iki siluet uzakta
  //   C01@söz: siluetler ayrılır
  plan('P018', yt('P018'), { over: ytYazi('P018') });
})();
