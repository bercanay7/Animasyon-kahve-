// KANCA seti, SAHİP-1: P001, P002, P003, P004, P006. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s1kanca_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P001 · yakın · A01-0.5 · İlk kare: oturan kölenin baldırı ve karanlıktan giren efendinin iki eli, bilekte altın halka (ilk kare testi: neye bakmalı = eller ve bacak)
  //   A01@tutmuş: eller inciği kavrar
  //   A01@büküyor: bacak yavaşça bükülmeye başlar; kamera geri çekilir
  plan('P001', yt('P001'), { over: ytYazi('P001') });
  // P002 · orta · A02 · Kölenin baş ve omzu (kapak A'nın yakın planına doğru): sakin yüz
  //   A02@gülümsüyor: dudak ucunda kapalı ağızlı tek kavis
  //   A02@kıracaksın: baş hafif kalkar, göz efendiye
  plan('P002', yt('P002'), { over: ytYazi('P002') });
  // P003 · geniş · A03 · Oda geniş: oturan köle, karanlıktan uzanan kollar, yerde kandil
  //   A03@kırılıyor: kesme + kısa sarsıntı; gölge plakası kayar (kırık görünmez)
  //   A03@söylemiştim: aynı sakin yüz, kamera durur
  plan('P003', yt('P003'), { over: ytYazi('P003') });
  // P004 · ayrıntı · A04 · Sahne bir vazo yüzeyi gibi dönmeye başlar; aynı sahnenin farklı vazolarda tekrarları (herkes anlatıyor)
  //   A04@herkes: yan yana üç vazoda aynı sahne belirir
  //   A04@ama: vazolardan biri ostrakon gibi çatlar
  //   A04@anlatmıyor: kırık parça düşer: arkada boş krem zemin
  plan('P004', yt('P004'), { over: ytYazi('P004') });
  // P006 · orta · A06 · Bacak sahnesine dönüş, ama bu kez kamera efendinin karanlık tarafına bakar: yalnız kolu ve halkası
  //   A06@efendisine: kamera karanlığa döner, halka parlar
  //   A06@kırdı: karanlıkta kimse yok: yalnız kol
  plan('P006', yt('P006'), { over: ytYazi('P006') });
})();
