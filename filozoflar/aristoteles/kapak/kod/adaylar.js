// Kapak hunisi adayları. Her aday ayrı bir vaat (ayrı kelime, ayrı nesne ya da ayrı an).
// kare: film planı ve plan içindeki oran (tools/kare.js ile aynı söz dizimi). Görüntü: out = (kaynak − c)·z + p (1920 ölçeği).
// kenar: açıkta kalan sol şerit hangi kaynak sütunundan uzatılsın (varsayılan 0).
// dolgu + kirp: karenin yalnız seçilen bölgeleri, geri kalanı karenin kendi zemin renginde düz dolgu.
// parcalar: birden çok karenin çıktıda kırpılmış parçaları (hedef = çıktı dikdörtgeni).
// perde: yazının altında karenin zemin renginde sönen örtü (zemin odaktan sönük kalsın diye).
// satirlar: [[metin, vurgu?], …]; vurgu rengi görüntüdeki tek renkli nesneden ölçüldü (HUNI.md).
const NAVY = '#101B33', FILDISI = '#F3EAD7';
const KIL_D = '#A24E2B'; // kırmızı figür kilinin motordaki gölge tonu (style.js clayD); açık zeminde #C9703F küçük boyda okunmuyor
module.exports = [
  { id: 'A_ikinci', kare: 'P035:0.5', renk: NAVY, vurgu: KIL_D,
    parcalar: [
      { kare: 'P035:0.5', z: 1.25, c: [500, 640], p: [400, 840], hedef: [0, 0, 977, 1080] },        // lekythos: Sokrates'in kâsesi
      { kare: 'P034:0.3', z: 1.35, c: [1200, 420], p: [1250, 400], hedef: [977, 0, 1920, 1080] },    // kırmızı figür: teknede ¾ yüz (rulo yok); 3 Aralık ikinci sürüm
    ],
    ayrac: { x: 976, w: 5, renk: '#B58A4E' },
    fs: 280, x: 72, y: [270, 520], satirlar: [[['İKİNCİ', 1], [' KEZ']], [['OLMASIN']]] },
  { id: 'B_azat', kare: 'P001:0.8', z: 1.0, c: [960, 540], p: [960, 540], renk: NAVY, vurgu: '#B3241D',
    x: 80, y: [290, 550], satirlar: [[['KÖLE DEDİ.']], [['AZAT', 1], [' ETTİ.']]] },
  { id: 'C_siir', kare: 'P015:0.4', z: 1.4, c: [370, 390], p: [1400, 650], renk: FILDISI, vurgu: '#BE3727',
    dolgu: '#4A2E1C', kirp: [[130, 290, 1760, 475]], yumusak: 40, x: 80, y: [290, 550], satirlar: [[['SUÇU']], [['BİR '], ['ŞİİRDİ', 1]]] },
  { id: 'D_sonra', kare: 'P047:0.9', z: 1.0, c: [935, 540], p: [1305, 420], solKirp: 920, renk: NAVY, vurgu: '#A04223', x: 80, y: [290, 550], satirlar: [[['SONRA', 1]], [['ANLATACAKTI']]] },
  { id: 'E_dost', kare: 'P022:0.5', z: 1.0, c: [700, 460], p: [1195, 405], solKirp: 120, renk: NAVY, vurgu: '#A0482E',
    fs: 280, x: 80, y: [270, 520], satirlar: [[['DOSTUNU', 1]], [['ÖLDÜRDÜLER']]] },
  { id: 'F_hangisi', kare: 'P053:0.5', z: 0.9, c: [1540, 880], p: [1430, 986], renk: NAVY, vurgu: KIL_D,
    x: 80, y: [290, 550], satirlar: [[['HANGİSİ']], [['HAKLIYDI?', 1]]] },
  { id: 'G_olmeyi', kare: 'P034:0.5', z: 1.15, c: [1180, 560], p: [1180, 640], renk: NAVY, vurgu: KIL_D,
    x: 80, y: [290, 550], satirlar: [[['ÖLMEYİ']], [['SEÇMEDİ', 1]]] },
  { id: 'H_okul', kare: 'P006:0.5', z: 1.0, c: [860, 480], p: [1190, 480], renk: NAVY, vurgu: KIL_D,
    perde: { renk: '226,206,172', x1: 1120, y1: 640, alfa: 0.75 }, x: 80, y: [290, 550], satirlar: [[['OKULUNU', 1]], [['BIRAKTI']]] },
  { id: 'J_ayni', kare: 'P029:0.5', z: 1.5, c: [950, 465], p: [1440, 470], kenar: 60, renk: NAVY, vurgu: '#8E4A2A',
    x: 80, y: [290, 550], satirlar: [[['AYNI', 1]], [['SUÇLAMA']]] },
];
