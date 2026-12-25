"""zaman.json'dan thor.tr.srt ve yayin.md üretir: python yayin.py"""
import json, re, os
K = os.path.dirname(os.path.abspath(__file__)); V = '/tmp/claude-0/s/168265060195/scratchpad/thor'; J = json.load(open(V+'/filmveri/zaman.json')); Z, W, D = J['Z'], J['W'], J['D']; assert J['kaynak'] == 'emrullah'
sa = lambda t: f'{int(t//60)}:{int(t%60):02d}'
def ts(t): q = int(round(max(0, t)*1000)); return f'{q//3600000:02d}:{q//60000 % 60:02d}:{q//1000 % 60:02d},{q % 1000:03d}'
BAGLI = set('ki da de için gibi kadar var yok eder etti edip oldu olur mi mı mu mü bile ile diye dedi'.split()); ACIK = set('bir ya en daha o bu şu her hiç çok iki üç dört sekiz ne ilk tek ve ama kendi bütün eski'.split())
def ikiye(x):
    if len(x) <= 42: return x
    def bedel(k): l, r = x[:k].split()[-1], x[k+1:].split()[0]; t = lambda w: w.strip('.,?!…:').lower(); return abs(k-len(x)/2)+(14 if t(r) in BAGLI else 0)+(12 if t(l) in ACIK else 0)-(8 if l[-1] in ',.:?!' else 0)+(200 if max(k, len(x)-k-1) > 42 else 0)
    k = min((q.start() for q in re.finditer(' ', x)), key=bedel); return x[:k]+'\n'+x[k+1:]
def srt():
    L = []
    for i, w in W.items():
        m = [q[0] for q in w]; b = 0
        for j, q in enumerate(m):
            u = len(' '.join(m[b:j+1])); kal = len(' '.join(m[j+1:]))
            if j == len(m)-1 or (q[-1] in '.?!' and u > 14 and kal > 10) or (q[-1] in ',:' and u > 34 and kal > 12) or (u > 62 and kal > 14): L.append([w[b][1], w[j][2], ' '.join(m[b:j+1])]); b = j+1
    o = []
    for i, (a, b, x) in enumerate(L):
        n = L[i+1][0] if i+1 < len(L) else 1e9; b = min(max(b+.25, a+1., a+len(x)/16.), n-.04); o.append(f'{i+1}\n{ts(a)} --> {ts(b)}\n{ikiye(x)}\n')
    open(K+'/thor.tr.srt', 'w', encoding='utf-8').write('\n'.join(o)); return len(o)
BOL = [('A01', 'Gelin bir öküz yedi'), ('B01', 'Çekiç yerinde yok'), ('C01', "Freyja'nın kapısı"), ('D01', 'Tanrıların fikri'), ('D06', 'O sözün cezası'), ('E01', 'Gelinlik'), ('F01', 'Düğün sofrası'), ('G01', 'Kırmızı halkalar'), ('H01', 'Çekiç gelinin kucağında'), ('I01', 'Son satır')]
if __name__ == '__main__':
    n = srt(); bol = '\n'.join(('0:00' if i == 'A01' else sa(Z[i][0]-.5))+' '+a for i, a in BOL)
    open(K+'/yayin.md', 'w', encoding='utf-8').write(f'''# Thor: yayın paketi

**Süre:** {sa(D)} · **Altyazı:** `thor.tr.srt` ({n} satır)

## Başlık
- **Asıl:** Thor Neden Gelinlik Giydi?
- **Yedek:** Gelin Öküz Yedi. Duvağın Altında Thor Vardı
- **Yedek:** Thor'un Gelinliği ve O Düğünün Sonu

## Açıklama
```
Gelin bir öküzü tek başına yedi, arkasından sekiz somon. Damat duvağı aralayınca salonun öbür ucuna sıçradı. Thor neden gelinlik giydi, o düğün neden katliamla bitti?

Bölümler
{bol}

Kaynaklar
Þrymskviða ("Thrym'in şiiri"), Şiirsel Edda. En eski yazması Codex Regius, İzlanda, 13. yüzyıl.
Grágás, 13. yüzyıl İzlanda yasa kitapları: hakaret ve giysi maddeleri (Konungsbók 155, 238, 254).

Görüntüler
Film, Norveç'in Gudbrandsdal vadisinde dokunan örtülerin diliyle yapıldı. Heimdall, Loki, Thrym, Freyja, yaşlı kadın ve düğün salonu gerçek örtülerdeki figürlerden alındı; yüzleri belirginleştirildi, renkleri hareketlendirildi. Öteki figürler aynı dilde çizildi, hepsi bilgisayarda yeniden "dokundu".
Uidentifisert, Herodes gjestebud (OK-17385). Foto: Nasjonalmuseet/Truls Teigen, CC BY 4.0
Uidentifisert, Tilbedelsen / Herodes gjestebud (OK-01707). Foto: Nasjonalmuseet/Teigens Fotoatelier AS, CC BY 4.0
Uidentifisert, De fem kloke og de fem dårlige jomfruer (OK-08318). Foto: Nasjonalmuseet/Frode Larsen, CC BY 4.0
Gelin tacı, 1751 (OK-02787). Foto: Nasjonalmuseet/Frode Larsen, CC BY 4.0
Gümüş çekiç kolye ucu, Skåne (SHM 9822:810). Foto: Ola Myrin, Statens historiska museum/SHM, CC BY 4.0
Lisans: creativecommons.org/licenses/by/4.0. Bütün görüntüler kesilip değiştirildi.

Müzik bu film için yazıldı. Metal ve tahta vuruşları rubberduck'ın kayıtları (OpenGameArt, CC0); öteki efektler kodla ya da kanalın eski kayıtlarından. Anlatım: yapay zekâ sesi (ElevenLabs).

Notlar
Loki tanrıların arasında yaşar, soyu devlerden gelir; işini lafla çözer. Heimdall tanrıların kapısını bekler, elindeki borudur.
Yazılan sayfalarda görünen dizeler şiirin 17. ve 32. kıtalarından; imlası bugünkü yayınlardaki gibi. Sayfanın kendisi canlandırma.
Örtüler aslında başka hikâyeler anlatıyor: Herodes'in şöleni ile beş akıllı, beş akılsız kız. Onları bu şiire biz uyarladık.
Gelinliği kuşanmasını Freyja'ya kimin söylediğini şiir açıkça yazmaz; sözün gidişinden Thor diye okuduk.
"Erkek değil" dediğimiz sözün aslı argr. O dönemde bir erkeğe söylenebilecek en ağır sözlerden biriydi.
Loki'nin neden gönüllü gittiği ve yaşlı kadının neden öldüğü üzerine söylenenler bizim yorumumuz.
Çekicin aslı parmak boyunda bir takıdır; filmde büyüttük.
```

## Sabit yorum
```
Sence yaşlı kadın neden öldü: dev olduğu için mi, gördüğü için mi?
```

## Etiketler
thor, loki, freyja, odin, heimdall, iskandinav mitolojisi, viking, mjölnir, thor'un çekici, edda, mitoloji, mitoloji hikayeleri, zaman kuryesi

## Kapaklar
- Asıl: `kapak/kapak_A.jpg`, yazısı "YANLIŞ GELİN".
- İkinci: `kapak/kapak_B.jpg`, yazısı "ÖPME!". İkisi YouTube'un "Test ve karşılaştır" aracına konabilir.

## Yükleme adımları
1. Studio → Oluştur → Video yükle: "Thor - YouTube (1080p)" dosyası. Başlığı ve açıklamayı yapıştır.
2. Küçük resim: "Test ve karşılaştır" ile iki kapağı koy; test istemezsen "kapak A".
3. Oynatma listesi: Mitoloji ve Felsefe. Kitle: çocuklara özel değil.
4. Daha fazla göster: "Değiştirilmiş ya da yapay içerik" (yeni adı "Yapay zeka kullanımı"): **Hayır**. Gerçekçi görüntü yok, kimsenin sesi taklit edilmiyor; yapay ses açıklamada yazılı. Etiketleri yapıştır. Video dili Türkçe, kategori Eğitim.
5. Altyazı: Türkçe → Dosya yükle → Zamanlamalı → "Thor - altyazı.tr.srt". Otomatik altyazı gelirse silme.
6. Bitiş ekranı: son 9 saniye ({sa(D-9)} anından sona, örtülerin göründüğü kart). Solda Truva Atı, sağda abone ol.
7. Görünürlük: planla, gün ve saat senin. Yayınlanınca sabit yorumu yaz ve sabitle.
'''); print(n, 'altyazı', sa(D)); print(bol)
