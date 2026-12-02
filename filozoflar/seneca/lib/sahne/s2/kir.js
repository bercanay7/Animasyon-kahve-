// KIR seti, SAHİP-2: P033, P040, P041, P043. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s2kir_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P033 · geniş · D08 · Simgesel: önde erdem yolu; çok önde yürüyen biri, gerisinde aksayarak yürüyen Seneca (araclar/hareket)
  //   D08@aksayarak: Seneca aksar ama yürür
  plan('P033', yt('P033'), { over: ytYazi('P033') });
  // P040 · geniş · E07 · Kır evi: kapıda bekleyen kalabalık; kapı kapanır; Seneca içerde kitaplarla
  //   E07@kapıda: kapı kapanır
  //   E07@kitaplarına: pencerede kandil
  plan('P040', yt('P040'), { over: ytYazi('P040') });
  // P041 · orta · E08 · Araba yolda; Paulina arabanın yanında elini uzatıp durdurmaya çalışır
  //   E08@Paulina: Paulina'nın eli arabanın kenarında
  //   E08@tutmaya: araba yürür
  plan('P041', yt('P041'), { over: ytYazi('P041') });
  // P043 · yakın · E10 · Seneca dereden suyu avucuyla içer; yanında yabani meyve
  //   E10@bırakılmıyor: uzakta saraydan bir haberci döner
  //   E10@zehirletmeyi: sofradaki bir kâse geri itilir
  //   E10@dereden: su avuçta
  plan('P043', yt('P043'), { over: ytYazi('P043') });
})();
