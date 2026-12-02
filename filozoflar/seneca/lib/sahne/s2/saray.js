// SARAY seti, SAHİP-2: P034, P035, P036, P037, P038, P039. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s2saray_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P034 · orta · E01 · Saray kapısının önünde Seneca bekler
  //   E01@izin: kapı aralanır
  plan('P034', yt('P034'), { over: ytYazi('P034') });
  // P035 · geniş · E02 · Komutanın cenazesi: örtülü sedye uzaklaşır; Seneca yalnız kalır
  //   E02@ölüyor: sedye çerçeveden çıkar
  //   E02@kapanmaya: saray kapıları birer birer kapanır
  plan('P035', yt('P035'), { over: ytYazi('P035') });
  // P036 · yakın · E03 · Seneca imparatorun karşısında, profil; elinde tablet listesi (servet)
  //   E03@yılım: tableti uzatır
  //   E03@bırak: başını eğer
  plan('P036', yt('P036'), { over: ytYazi('P036') });
  // P037 · ters açı · E04 · Neron'un yüzü (profil), gülümsemesiz
  //   E04@sen: imparator tableti iter
  //   E04@zalimliğimi: gözlerini kısar
  plan('P037', yt('P037'), { over: ytYazi('P037') });
  // P038 · orta · E05 · Neron Seneca'ya sarılır (tek kol, omuzdan), yanağa öpücük uzaktan
  //   E05@öpüyor: baş baş yanında bir an
  plan('P038', yt('P038'), { over: ytYazi('P038') });
  // P039 · yakın · E06 · Seneca'nın yüzü sarılmanın içinde; gözler açık
  //   E06@teşekkür: başını eğer
  //   E06@Tacitus: kamera geri çekilir
  plan('P039', yt('P039'), { over: ytYazi('P039') });
})();
