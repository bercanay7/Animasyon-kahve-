// SIIR seti, SAHİP-2: P023, P024, P025, P026, P027. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s2siir_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P023 · orta · C07 · Friz dünyası (açık zemin): Aristoteles yazar; frizde kişileştirilmiş Erdem belirir (ışık)
  //   C07@erdemin: Erdem figürü tam belirir
  plan('P023', yt('P023'), { over: ytYazi('P023') });
  // P024 · yakın · C08 · Dize ekranda değil; Erdem'in elinde av (geyik değil, zor bir yol: dağ yolu)
  //   C08@avı: yol frize uzanır
  plan('P024', yt('P024'), { over: ytYazi('P024') });
  // P025 · geniş · C09 · Friz: Herakles, Akhilleus, Aias ve aralarına konan Hermias
  //   C09@Hermias: Hermias frize yerleşir
  //   C09@kahramanların: friz ışıkla tamamlanır
  plan('P025', yt('P025'), { over: ytYazi('P025') });
  // P026 · ayrıntı · C10 · Delfi'de heykel kaidesine yazıt kazınır
  //   C10@yazıt: son harf
  plan('P026', yt('P026'), { over: ytYazi('P026') });
  // P027 · orta · C11 · Ortak sofra: Aristoteles ve dostları şarkı söyler; arkada gölgede suçlayan rahip
  //   C11@ilahi: rahibin gölgesi uzar
  //   C11@söylüyordu: kamera sofradan rahibe kayar
  plan('P027', yt('P027'), { over: ytYazi('P027') });
})();
