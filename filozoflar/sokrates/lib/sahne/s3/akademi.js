// AKADEMI seti, SAHİP-3: P085, P086, P087, P088, P089, P090, P091, P092, P096. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s3akademi_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P085 · geniş · F04 · Platon Atina'dan yolla çıkar (beyaz zemin; araclar/hareket)
  //   F04@ayrıldı: kent arkada kalır
  plan('P085', yt('P085'), { over: ytYazi('P085') });
  // P086 · orta · F05 · Boş bir kürsü (Pnyx); Platon önünden geçer, durmaz
  //   F05@söndüğünü: kürsünün gölgesi uzar
  plan('P086', yt('P086'), { over: ytYazi('P086') });
  // P087 · geniş · F06 · Akademi korusu: zeytin ağaçları, öğrenciler; sepetlerde rulolar
  //   F06@Akademi: öğrenciler oturur
  //   F06@yazdı: rulolar çoğalır
  plan('P087', yt('P087'), { over: ytYazi('P087') });
  // P088 · orta · F07 · Rulodan Sokrates figürü yazı satırlarından yeniden çizilir (kural: yazı Platon'un elinden)
  //   F07@Sokrates: figür tamamlanır
  //   F07@devam: figür konuşur gibi el açar
  plan('P088', yt('P088'), { over: ytYazi('P088') });
  // P089 · geniş · F08 · İki tanık yan yana: solda tiyatroda sepetteki gülünç Sokrates, sağda rulodaki bilge Sokrates
  //   F08@Aristophanes: sol yarı aydınlanır
  //   F08@bilge: sağ yarı aydınlanır
  plan('P089', yt('P089'), { over: ytYazi('P089') });
  // P090 · ayrıntı · F09 · Bir mektup rulosu; bir satır parlar (künye: İkinci Mektup 314c, sahteliği tartışmalı)
  //   F09@mektup: rulo açılır
  //   F09@yoktur: satır yazılır gibi belirir
  //   F09@gençleşmiş: satır sepya renge döner
  //   yazı: künye: Platon'a atfedilen İkinci Mektup, 314c
  plan('P090', yt('P090'), { over: ytYazi('P090') });
  // P091 · orta · F10 · Ilissos kıyısı: Sokrates konuşur (Phaidros); yanında genç
  //   F10@güvenmez: eli yazıyı değil ağzını gösterir
  plan('P091', yt('P091'), { over: ytYazi('P091') });
  // P092 · yakın · F11 · Bir duvar resmindeki figür: soru sorulur, resim susar
  //   F11@savunamaz: resim solar
  plan('P092', yt('P092'), { over: ytYazi('P092') });
  // P096 · geniş · F15 · Beyaz zemin: Akademi'den çıkan öğrenciler, ellerinde rulolar, farklı yönlere dağılır (hesap soranlar çoğaldı)
  //   F15@çoğaldı: figürler çoğalır
  plan('P096', yt('P096'), { over: ytYazi('P096') });
})();
