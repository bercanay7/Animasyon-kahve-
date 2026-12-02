// SARAY seti, SAHİP-1: P015, P016, P017, P018, P021, P023, P025. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur. Fresk yardımcıları: SEN.* (lib/sen.js).
// Genel adlar set önekiyle başlar (ör. s1saray_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P015 · geniş · B06 · Saray: imparatorun yatağı boş, defne tacı yastıkta; sonra tahtta genç Neron
  //   B06@ölüyor: kandil söner
  //   B06@tahta: genç imparator tahta oturur, taç başına konur
  plan('P015', yt('P015'), { over: ytYazi('P015') });
  // P016 · orta · B07 · Cenazede kürsüde genç imparator, arkasında perde arkasında Seneca
  //   B07@hocası: kamera perdenin arkasına kayar: Seneca tableti tutar
  plan('P016', yt('P016'), { over: ytYazi('P016') });
  // P017 · yakın · B08 · Kalabalıktan iki yaşlı adam fısıldaşır
  //   B08@başkasının: biri gülümser, öteki başını sallar
  plan('P017', yt('P017'), { over: ytYazi('P017') });
  // P018 · orta-geniş · B09 · Saray koridoru: bir muhafız elinde hançer ilerler; önünde Seneca ve muhafız komutanı durur
  //   B09@durduruyor: muhafız durur, hançeri indirir
  //   B09@komutanı: komutan Seneca'nın yanında başını eğer
  plan('P018', yt('P018'), { over: ytYazi('P018') });
  // P021 · orta · C03 · Genç imparator bir aynaya bakar (bronz ayna); arkasında hoca
  //   C03@hakemi: imparator kılıcın kabzasına dokunur
  //   C03@kınında: kılıç kında kalır; el çekilir
  plan('P021', yt('P021'), { over: ytYazi('P021') });
  // P023 · ayrıntı · C05 · Gece denizde bir geminin feneri (annenin ölümü: yalnız fener)
  //   C05@annesini: geminin feneri söner
  plan('P023', yt('P023'), { over: ytYazi('P023') });
  // P025 · orta · C07 · Senato: senatörler mektubu dinler; başlar Seneca'ya döner
  //   C07@kınanan: Neron'un tahtı boş görünür
  //   C07@yazan: bütün başlar Seneca'ya döner
  plan('P025', yt('P025'), { over: ytYazi('P025') });
})();
