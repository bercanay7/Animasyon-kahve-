// ORDUGAH seti, SAHİP-1: P017, P019, P024, P026, P028, P029. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s1ordugah_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P017 · geniş · C03 · Tuna panosu: karşı kıyıdan küçük siluetler sallarla geçer
  //   C03@kuzeyden: sallar suya iner
  //   C03@geçiyor: sallar ırmağın ortasında
  plan('P017', yt('P017'), { over: ytYazi('P017') });
  // P019 · geniş · C05 · Ordugâh panosu (kapı R): kamera panodan ırmağa iter
  //   C05@Tuna: kamera iter
  //   C05@ordugâhlarda: vexillum dalgalanır, duman
  plan('P019', yt('P019'), { over: ytYazi('P019') });
  // P024 · geniş · C09 · Pano: Carnuntum (taş kale duvarı, ırmak); köşede küçük harita işareti yok, yalnız manzara
  //   C09@Carnuntum: kamera kaleye kayar
  //   C09@Viyana: ırmak boyunca uzanan uzak tepeler
  plan('P024', yt('P024'), { over: ytYazi('P024') });
  // P026 · orta · C11 · Fresk panosu üçlü: sinek ağda, avcı ve tavşan, avcı ve yaban domuzu; sonra Tuna kıyısında esir Sarmat siluetleri (uzak)
  //   C11@tavşan: panolar sırayla aydınlanır
  //   C11@domuzu: ikinci pano
  //   C11@Sarmatları: son pano: ordunun önünde Sarmatlar
  plan('P026', yt('P026'), { over: ytYazi('P026') });
  // P028 · geniş · C13 · Ordunun başında atlı Marcus (yandan, profil; kol aşağıda dizginde)
  //   C13@başında: ordu yürür (araclar/hareket)
  //   C13@kendini: Marcus durur, kamera yakınlaşır
  plan('P028', yt('P028'), { over: ytYazi('P028') });
  // P029 · orta · C14 · Ordu ırmağa doğru ilerler; vexillum
  //   C14@bırakmıyor: Marcus atı yeniden yürütür
  plan('P029', yt('P029'), { over: ytYazi('P029') });
})();
