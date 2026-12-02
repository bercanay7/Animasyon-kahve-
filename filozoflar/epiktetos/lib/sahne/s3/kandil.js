// KANDIL seti, SAHİP-3: P068, P069, P070, P071, P073, P075, P076. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s3kandil_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P068 · geniş · G15 · Üç anlatı soluklaşır; ortada yalnız Epiktetos ve kandil
  //   G15@efendi: sol siluet söner
  //   G15@hastalık: sağ söner
  //   G15@sorusu#1: kamera kandile yaklaşır
  plan('P068', yt('P068'), { over: ytYazi('P068') });
  // P069 · ayrıntı · H01 · Toprak kandil, alev
  //   H01@kandil: alev kıpırdar
  plan('P069', yt('P069'), { over: ytYazi('P069') });
  // P070 · orta · H02 · Bir alıcı keseyi verir, kandili alır; köşede hiciv yazarı not tutar
  //   H02@yazarı: yazar belirir
  //   H02@drahmi: kese el değiştirir
  plan('P070', yt('P070'), { over: ytYazi('P070') });
  // P071 · yakın · H03 · Alıcı kandil ışığında rulo okur; hiciv yazarı güler
  //   H03@ışığında: rulo açılır
  //   H03@gülüyor: yazarın omzu sarsılır
  plan('P071', yt('P071'), { over: ytYazi('P071') });
  // P073 · geniş · H05 · Ekran ikiye: solda efendinin elleri, sağda hasta yatağı; ortada aynı sakin yüz
  //   H05@zalimin: sol
  //   H05@hastalığın: sağ
  //   H05@hayatıdır: iki yan söner, yüz kalır
  plan('P073', yt('P073'), { over: ytYazi('P073') });
  // P075 · yakın · H07 · Kandil ve boş tabure
  //   H07@suçlusu: alev kıpırdar
  //   H07@koyarsın: kamera durur
  plan('P075', yt('P075'), { over: ytYazi('P075') });
  // P076 · geniş · H08-0.3 · Bitiş ekranı: krem zemin, kandil solda; orta-sağ ve üst YouTube öğelerine boş; fresk sarayın kapısı uzakta (Seneca köprüsü)
  //   H08@Seneca: uzakta fresk kapısı aralanır
  //   H08@ekranda: kapı aralığında yaşlı bir figürün siluet profili (Seneca), sağdaki boş alana bakar
  plan('P076', yt('P076'), { over: ytYazi('P076') });
})();
