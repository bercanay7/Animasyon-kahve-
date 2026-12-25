"""zaman.json'dan sahmeran.tr.srt ve yayin.md üretir: python yayin.py. Sessiz yazılar (EL) altyazıya köşeli ayraçla girer."""
import json, re, os, sys, math
K = os.path.dirname(os.path.abspath(__file__)); V_ = '/tmp/claude-0/s/168265060195/scratchpad/sahmeran/veri/zaman.json'; J = json.load(open(V_)); Z, W, EL, AN, B, V = [J[k] for k in ('Z', 'W', 'EL', 'AN', 'B', 'V')]; DON = math.ceil(AN['don']/V-1e-6)*V; SON = math.floor(AN['bit']/V)*V+.27
sa = lambda t: f'{int(t//60)}:{int(t%60):02d}'
def ts(t): q = int(round(max(0, t)*1000)); return f'{q//3600000:02d}:{q//60000 % 60:02d}:{q//1000 % 60:02d},{q % 1000:03d}'
BAGLI = set('ki da de için gibi kadar var yok eder etti edip oldu olur mi mı mu mü bile ile diye dedi'.split()); ACIK = set('bir ya en daha o bu şu her hiç çok iki üç dört ne ilk tek ve ama kendi bütün'.split())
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
            if j == len(m)-1 or (q[-1] in '.?!' and u > 14 and kal > 10) or (q[-1] in ',:' and u > 34 and kal > 12) or (u > 62 and kal > 14): L.append([w[b][1], w[j][2], ' '.join(m[b:j+1]), 0]); b = j+1
    for k, s in EL.items():
        P = s.split('|'); a, e = Z[k]
        L.append([a+.3, e, '['+' '.join(P)+']', 1])
    L.append([AN['kart']+.3, AN['kart']+3.4, "[TARSUS'TA BU DAVULU ANLATIRLAR.]", 1]); L += [[DON+.75, DON+2.0, '(Yankı: Siz de oradaydınız.)', 1], [DON+2.15, DON+3.0, '(Yankı: Merak etmeyin.)', 1]]; L.sort(); o = []
    for i, (a, b, x, sab) in enumerate(L):
        n = L[i+1][0] if i+1 < len(L) else SON; b = min(max(b+.25, a+1., a+len(x)/16.), n-.04); o.append(f'{i+1}\n{ts(a)} --> {ts(b)}\n{ikiye(x)}\n')
    open(K+'/sahmeran.tr.srt', 'w', encoding='utf-8').write('\n'.join(o)); return len(o)
BOL = [('A', 'İçiniz rahat etsin'), ('B', 'Bal kuyusu'), ('C', 'Aşağısı'), ('D', 'Yukarısı'), ('E', 'Kimse bir şey sormadı'), ('F', 'Tahttan kalkış'), ('G', 'Düğün'), ('H', 'Üç tas'), ('I', 'Davul'), ('J', 'İsterseniz baştan')]
if __name__ == '__main__':
    n = srt(); bol = '\n'.join(sa(B[i])+' '+a for i, a in BOL)
    open(K+'/yayin.md', 'w', encoding='utf-8').write(f'''# Şahmeran: yayın paketi

**Süre:** {sa(SON)} · **Altyazı:** `sahmeran.tr.srt` ({n} satır; köşeli ayraçlı satırlar camdaki sessiz yazılar)

## Başlık
- **Asıl:** Şahmeran'ı Kimse Öldürmedi
- **Yedek:** Şahmeran Düğüne Gitti
- **Yedek:** Şahmeran: Yılanların Hâlâ Bilmediği Şey

## Açıklama
```
Şahmeran'ı kimse öldürmedi. Düğüne gitti, düğün biraz uzadı, o kadar.
Anlatıcı böyle diyor. Sen resme bak.

Bölümler
{bol}

Kaynaklar
Nilgün Çıblak, "Tarsus Kültürünün Tanıtımında Şahmeran Efsanelerinin Önemi", Çukurova Üniversitesi Sosyal Bilimler Enstitüsü Dergisi 16/1, 2007, s. 185-196: anlatının ana kolu; yılanlara söylenen "hamama, oradan düğüne" sözü ve davul inanışı.
Refiye Okuşluk, Adana Efsaneleri Araştırması, 1994, s. 166; aktaran Esma Şimşek, Akra 19, 2019: Karataş'ta davulun susması inanışı.
Sultan Sökmen ve Zeynep Balkanal, "Anadolu'da Önemli Bir Simge Olan Şahmeran'ın Halk İnanışlarındaki Yeri", Bingöl Üniversitesi Sosyal Bilimler Enstitüsü Dergisi 8/15, 2018.
Binbir Gece Masalları, Yılanların Kraliçesi bölümü (Richard Burton çevirisi, 1885).

Görüntüler
Film, camaltı resminin diliyle yapıldı: camın arkasına boyanan, altına yaldız konan halk resmi. Hiçbir ustanın eseri kopyalanmadı; bütün figürler bu film için çizildi, cam, yaldız ve ışık kodla hesaplandı.
Müzik bu film için yazıldı. Davulun derisi ve bazı efektler ile anlatım yapay zekâ sesi (ElevenLabs).

Notlar (izledikten sonra oku)
Şahmeran tek bir hikâye değil; Tarsus'ta, Mardin'de, Çukurova'da başka başka anlatılır. Burada iki anlatıyı birleştirdik: Camsab'ın hikâyesi ile yılanların düğüne inandığı anlatı.
Tarsus'ta, yılanların davulu duydukça düğün sürüyor sandığı anlatılır. Karataş'ta da davul susarsa yılanların gerçeği anlayacağı söylenir.
Bizim eklediklerimiz: soru soran evler, yılları sayan sakal, vezirin gölgesi ve şehri yıkayışı, davulcu ve babası, camın kenarında büyüyen pullar, "Kim, bilmiyorum" sözü, ipin kesilmesi, taç, duvak ve saç sahneleri, Şahmeran'ın kulağa fısıldadığı an.
Anlatıcının bazı cümleleri bilerek doğru değil.
```

## Sabit yorum
```
Davul hâlâ çalıyor mu? Duyanlar buraya yazsın.
```

## Etiketler
şahmeran, şahmeran efsanesi, tarsus, camsab, anadolu efsaneleri, türk mitolojisi, mitoloji, mitoloji hikayeleri, yılanların şahı, camaltı, halk hikayeleri, zaman kuryesi

## Kapaklar
- Asıl: `kapak/kapak_A.jpg`, yazısı "DÜĞÜNE GİTTİ."
- İkinci: `kapak/kapak_B.jpg`, yazısı "YERİMİ SÖYLEME." İkisi YouTube'un "Test ve karşılaştır" aracına konabilir.

## Yükleme adımları
1. Studio → Oluştur → Video yükle: "Sahmeran - YouTube (1080p)" dosyası. Başlığı ve açıklamayı yapıştır.
2. Küçük resim: "Test ve karşılaştır" ile iki kapağı koy; test istemezsen "kapak A".
3. Oynatma listesi: Mitoloji ve Felsefe. Kitle: çocuklara özel değil.
4. Daha fazla göster: "Değiştirilmiş ya da yapay içerik" (yeni adı "Yapay zeka kullanımı"): **Hayır**. Gerçekçi görüntü yok, kimsenin sesi taklit edilmiyor; yapay ses açıklamada yazılı. Etiketleri yapıştır. Video dili Türkçe, kategori Eğitim.
5. Altyazı: Türkçe → Dosya yükle → Zamanlamalı → "Sahmeran - altyazi.tr.srt". Otomatik altyazı gelirse silme.
6. **Bitiş ekranı koyma.** Filmin son yazısı ekranın ortasında; üstüne kutu gelirse son cümle okunmaz.
7. Görünürlük: planla, gün ve saat senin. Yayınlanınca sabit yorumu yaz ve sabitle.
'''); print(n, 'altyazı', sa(SON)); print(bol)
