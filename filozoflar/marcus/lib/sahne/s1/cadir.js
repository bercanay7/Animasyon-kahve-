// CADIR seti, SAHİP-1: P001, P003, P021, P027. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s1cadir_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P001 · orta · A01-0.3 · İlk kare (kapı C1): çadırda Marcus küçük masada papirüse yazıyor; kandil tek sıcak odak; kapı aralığında ırmak
  //   A01@Kandil: kandil parlar
  //   A01@yazıyor: kalem iner, satır başlar
  plan('P001', yt('P001'), { over: ytYazi('P001') });
  // P003 · geniş · A03 · Çadır, geri çekilmiş (kapı C2): Marcus başını kaldırır; kapı kanatları rüzgârla şişer
  //   A03@Marcus: baş kalkar
  //   A03@ihanet: kapı kanatları şişer, alev eğilir
  plan('P003', yt('P003'), { over: ytYazi('P003') });
  // P021 · yakın · C06@soğuğa · Çadırda Marcus pelerine sarınmış; masada az ekmek; kandil
  //   C06@yiyor: ekmekten küçük bir parça koparır
  //   C06@geceleri: kapı aralığında gece mavisi koyulaşır (zemin açık kalır)
  plan('P021', yt('P021'), { over: ytYazi('P021') });
  // P027 · yakın · C12 · Marcus kalemi kaldırır, başı hafif eğik
  //   C12@soyguncu: kalem durur, kandil kıpırdar
  plan('P027', yt('P027'), { over: ytYazi('P027') });
})();
