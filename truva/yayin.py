"""zaman.json ve senaryo.json'dan yayin.md ve truva.tr.srt üretir. python3 yayin.py"""
import json, os, re, sys
K = os.path.dirname(os.path.abspath(__file__)); Z = json.load(open(f'{K}/zaman.json')); S = {q['id']: q for q in json.load(open(f'{K}/senaryo.json'))}; D = Z['DURMA']
sys.path.insert(0, f'{K}/film'); from uzat import EK, DON, SURE, ekle, video as _v0      # donmaların eki tek yerde: film/uzat.py
vid = lambda t: ekle(_v0(t))
sa = lambda t: f'{int(t//60)}:{int(t%60):02d}'
BOL = [('A', 'Duydun mu?'), ('B', 'Üç isim'), ('C', 'Kumsaldaki at'), ('D', 'Rahip Laokoon'), ('E', 'Çobanların getirdiği adam'), ('F', 'Dönüşün bedeli'), ('G', 'Kralın sorusu'), ('H', 'Karşı adadan gelenler'), ('I', 'Eşikte dört kez'), ('J', 'Kassandra'), ('K', 'Korkmadan uyudukları gece'), ('L', 'Üçüncü isim'), ('M', 'Dört kez daha'), ('N', 'Sonu')]
DUZ = {'çekti, ve': 'çekti ve', 'geldiyse, onu': 'geldiyse onu'}      # seslendirme metnindeki nefes virgülleri altyazıda yazım kuralına uyar
def duz(x):
    for a, b in DUZ.items(): x = x.replace(a, b)
    return x
BAGLI = set('ki da de için gibi kadar var yok eder etti edip ederdi oldu olur olmuş mi mı mu mü mıydı miydi muydu taktılar bile ile diye dedi dediler'.split()); ACIK = set('bir ya en daha o bu şu her hiç çok iki üç dört on ne ilk tek ve ama kendi bütün eski yeni'.split())      # önünden, ardından bölünmez
def ikiye(x):
    """42 harften uzunsa iki satıra böler: ortaya yakın, tercihen virgülden sonra; söz öbeğinin içinden bölmez"""
    if len(x) <= 42 or '\n' in x: return x
    def bedel(k):
        l, r = x[:k].split()[-1], x[k+1:].split()[0]; t = lambda w: w.strip('.,?!…“”:').lower()
        return abs(k-len(x)/2)+(14 if t(r) in BAGLI else 0)+(12 if t(l) in ACIK else 0)-(8 if l[-1] in ',.:?!' else 0)+(6 if l[-1].isalpha() and re.search('(n[ıiuü]n|[ıiuü]n)$', l) else 0)+(200 if max(k, len(x)-k-1) > 42 else 0)
    for q in ELLE:                                     # öbek dilden belli, uzunluktan değil
        if q.replace('|', ' ') in x: return x.replace(q.replace('|', ' '), q.replace('|', '\n'), 1)
    k = min((q.start() for q in re.finditer(' ', x)), key=bedel); return x[:k]+'\n'+x[k+1:]
ELLE = ('rüzgâr için|bir kız', 'götürecekleri gün|iplerimi', 'açamadığı gediği|kendi')
KES = [('Artık kimse ata bakmı…', '…yordu.'), None, ('Kimse çıkıp da, ya haklıysa…', '…demedi.'), ('Truva o gece, on yıldır\nilk kez, korkmadan…', '…uyudu.')]      # donma sözü yarıda keser: yazı da orada kesilir (denetim.json 'srt_kesik')
def srt():
    """satır: [başlangıç, bitiş, yazı]. Köşeli parantez yalnız ses ve konuşan adı içindir; geri sarılan sözler tırnakta. Donmada yazı da yarıda kesilir"""
    L = []; AD = dict(L='[Laokoon] ', P='[Priamos] ', K='[Kassandra] ', A='')
    for i, c in Z['C'].items():
        m = S[i]['metin'].split(); w = c['w']; assert len(m) == len(w), i; P = []; b = 0
        for j, q in enumerate(m):
            u = len(' '.join(m[b:j+1])); son = j == len(m)-1; kal = len(' '.join(m[j+1:]))
            if son or (q[-1] in '.?!…' and u > 14) or (q[-1] in ',:' and u > 34 and kal > 12) or (u > 62 and kal > 14): P.append((b, j)); b = j+1
        ad = AD[S[i]['kim']]; X = [[vid(w[a][1]), vid(w[e][2]), ' '.join(m[a:e+1])] for a, e in P]
        if ad and len(X) == 2 and max(len(X[0][2])+len(ad), len(X[1][2])) <= 46: X = [[X[0][0], X[1][1], X[0][2]+'\n'+X[1][2]]]      # aynı kişinin iki kısa sözü tek satırda: adı ikisinin de üstünde kalır
        L += [[a, e, ikiye(ad+duz(x))] for a, e, x in X]
    L.sort(key=lambda q: q[0]); kapali, kay = [], 0.
    for (d, s, e), kes in zip(DON, KES):               # donma: yazı sessizlikte kesik durur, [demir sesi] tam vuruşta (görüntü hâlâ donukken) yazılır, sözün kalanı görüntü akınca gelir
        x = max((q for q in L if q[0] < d+kay), key=lambda q: q[0]); bit = d+kay+s+e; vur = ekle(next(t for t in Z['DEMIR'] if 0 <= t-d < 1.6)); son = x[1]; x[1] = vur-.06; x.append('donuk'); L.append([vur-.02, bit-.04, '[demir sesi]', 'donuk']); kay += e; kapali.append(d)
        if kes: assert duz(x[2]).replace('\n', ' ').startswith(kes[0].replace('\n', ' ')[:-1]), x[2]; x[2] = kes[0]; L.append([bit, max(son, bit+.3), kes[1]])
    G = []                                             # yakın demirler tek satırda toplanır (açılıştaki dört vuruş)
    TEK = Z['TEKRAR']; atla = [_v0(r['demir']) for r in TEK.values()]
    for t in Z['DEMIR']:
        if any(0 <= t-d < 1.2 for d in kapali) or any(abs(t-q) < .2 for q in atla): continue
        if G and t-G[-1][-1] < .7: G[-1].append(t)
        else: G.append([t])
    for g in G: L.append([ekle(g[0])-.02, ekle(g[-1])+1.2, '[demir sesi]' if len(g) == 1 else '['+{2: 'iki', 3: 'üç', 4: 'dört'}.get(len(g), 'art arda')+' demir sesi]'])
    ks = {'R1': '“Artık kimse ata bakmı…”', 'R2': '“Artık bizdensin.”', 'R3': '“Ya haklıysa…”', 'R4': '“Korkmadan…”'}      # geri sarmada yeniden duyulan sözler, donmanın kestiği yerde biter
    for k_, r in TEK.items(): L.append([vid(r['s']), vid(r['demir'])+1.0, ks[k_]+'\n[demir sesi]'])
    ky = {'Y1': '[anlatıcı] ', 'Y2': '[genç adam] ', 'Y3': '[genç adam] …'}      # itiraftaki iki eski kayıt (saatleri görüntüde yazılı): sesi açmadan izleyen de aynı cümleyi görsün
    for k_, r in Z.get('KAYIT', {}).items(): i0 = [j for j, w in enumerate(Z['C'][r['id']]['w']) if abs(w[1]-r['a']) < .02][0]; i1 = [j for j, w in enumerate(Z['C'][r['id']]['w']) if abs(w[2]-r['b']) < .02][0]; L.append([vid(r['s']), vid(r['e']), ky[k_]+' '.join(S[r['id']]['metin'].split()[i0:i1+1])])
    L.sort(key=lambda q: q[0]); i = 0
    while i < len(L)-1:                                # ardından hemen söz geliyorsa ses notu sözün üst satırına yazılır
        if L[i][2] == '[demir sesi]' and L[i+1][0]-L[i][0] < .80 and '\n' not in L[i+1][2] and L[i+1][2][0] != '[': L[i+1][0] = L[i][0]; L[i+1][2] = '[demir sesi]\n'+L[i+1][2]; del L[i]
        else: i += 1
    o = []
    for i, (a, b, x, *don) in enumerate(L):
        n = L[i+1][0] if i+1 < len(L) else 1e9; b = min(b if don else max(b+.25, a+1.0, a+len(x.replace(chr(10), ' '))/16.5), n-.04); b = max(b, a+.45); o.append(f'{i+1}\n{ts(a)} --> {ts(b)}\n{x}\n')
    open(f'{K}/truva.tr.srt', 'w').write('\n'.join(o)); return len(o)
def ts(t): q = int(round(max(0, t)*1000)); return f'{q//3600000:02d}:{q//60000 % 60:02d}:{q//1000 % 60:02d},{q % 1000:03d}'      # önce milisaniyeye yuvarlanır; yoksa 338,9999 sn 5:39 yerine 5:38 yazılır
if __name__ == '__main__': open(f'{K}/timeline.js', 'w').write('window.CUES = '+json.dumps({i: dict(s=round(vid(c['s']), 3), e=round(vid(c['e']), 3)) for i, c in Z['C'].items()}, ensure_ascii=False)+';\n')
n = srt(); bol = '\n'.join(f"{'0:00' if h == 'A' else sa(vid(Z['SAHNE'][h]))} {a}" for h, a in BOL)
open(f'{K}/yayin.md', 'w').write(f'''# Truva Atı: yayın paketi

**Süre:** {sa(round(SURE))} · **Altyazı:** `truva.tr.srt` ({n} satır)

## Başlık
- **Asıl:** Truva Atı'ndan Ses Geldi. Neden Durmadılar?

- **Yedek:** Truva Atı Kapıda Dört Kez Durdu
- **Yedek:** Truva Atı'nı Neden İçeri Aldılar?

## Açıklama
```
Truva atı şehrin kapısında dört kez durdu. Dördünde de içinden demir sesi geldi. Dördünde de çektiler. Truvalılar aptal mıydı?

Sonuna kadar izle, video bozuk değil.

Bölümler
{bol}

Kaynaklar
Vergilius, Aeneis, 2. kitap: 13-267, 328-330, 403-406, 506-558
Servius, Aeneis yorumu: 2.79 ve 2.136
Lykophron, Aleksandra 344-347 · Apollodoros, Epitome 5.14-21

Görüntüler
Filmin çekirdeği gerçek bir eser: Truva Atı levhası, Aeneis Dizisi Ustası, Limoges, 1530-40 dolayı, bakır üstüne boyalı mine. Cleveland Museum of Art 1974.40 (CC0). Yakın planlar için büyütüldü ve canlandırıldı.
Öteki sahneler, bu ustanın örnek aldığı ağaç baskılardan: Vergilius, Opera, Strasbourg 1502 (Universitätsbibliothek Heidelberg ve Bayerische Staatsbibliothek, kamu malı). Baskılar siyah beyazdır; onun yaptığı gibi biz de mine renklerine boyadık (bilgisayarda), örtülü yerleri tamamladık.
Başta altınla dolan dize o kitabın 159. yaprağından, levhaya örnek olan resmin hemen altından: "Quicquid id est, timeo Danaos et dona ferentes" (Aeneis 2.49). Laokoon'un filmdeki sözü bu dizedir.
Ek parçalar: The Metropolitan Museum of Art, Art Institute of Chicago, Rijksmuseum, Wellcome Collection (CC0 / kamu malı).
Müzik bu film için yazıldı. Efektlerin bir bölümü kodla, bir bölümü yapay zekâyla (ElevenLabs) üretildi; metal ve tahta vuruşları rubberduck'ın kayıtları (OpenGameArt, CC0). Anlatım ve konuşmalar: yapay zekâ sesi (ElevenLabs).

.
.
.
İZLEDİKTEN SONRA OKU (sonunu açık eder)
Hikâyeyi Sinon'un anlatması ve itirafı bizim fikrimiz; Vergilius'ta o günü Truva'dan sağ kurtulan Aeneas anlatır.
Çocukların her durmada şarkıya daha çabuk dönmesi, tahtaların arasından bakan göz, Sinon'un üstündeki çamur ve bileğindeki ip yarası, Kassandra'nın cümlesi ve atın böğründeki tırnak izi bizden.
Sözler Vergilius'tan, kısaltıp bugünün Türkçesiyle söyledik.
Sinon ile Odysseus'un kuzen olduğunu Servius ve Lykophron yazar.
"Gemiler nasıl gitti?" sorusunu destanda kimse sormaz. Bu açığı Servius yaklaşık 1600 yıl önce fark etmiş (2.136).
Levhada adı SVNON, 1502 baskısında SYNON diye yazılı. 1502'nin gece resminde atın önündeki dört komutanın ve gemideki Agamemnon'un adı yazılı; atın yanında meşaleyle duran gencin adı yok.
Vergilius'a göre o gece yangını yayanlardan biri de Sinon'du. Anlatıcımız bunu söylemedi.
```

## Sabit yorum
```
Video bozuk değil, sonuna kadar izle. İzledikten sonra yaz: sen ne zaman fark ettin? (Sonunu yazma, yeni gelenler var.)
```

## Etiketler
truva atı, truva, troya, truva savaşı, laokoon, kassandra, priamos, odysseus, aşil, mitoloji, yunan mitolojisi, vergilius, aeneis, mitoloji hikayeleri, zaman kuryesi

## Yükleme adımları
1. Studio → Oluştur → Video yükle: `truva_youtube.mp4` (`truva_telefon.mp4` yalnız izlemek için). Başlığı ve açıklamayı yapıştır; gizli bölüm en altta kalsın.
2. Küçük resim: `kapak/kapak_A.jpg`. Yedek `kapak/kapak_B.jpg` yalnız "Truva Atı Kapıda Dört Kez Durdu" başlığıyla kullanılır, yazısı asıl başlığı tekrar ediyor.
3. Oynatma listesi: Mitoloji ve Felsefe. Kitle: çocuklara özel değil.
4. Daha fazla göster: "Değiştirilmiş ya da yapay içerik" (yeni adı "Yapay zeka kullanımı"): **Hayır**. Gerçekçi görüntü yok, kimsenin sesi taklit edilmiyor; yapay ses açıklamada yazılı. Etiketleri yapıştır. Video dili Türkçe, kategori Eğitim.
5. Altyazı: Türkçe → Dosya yükle → Zamanlamalı → `truva.tr.srt`. Otomatik altyazı gelirse silme.
6. Bitiş ekranı: son 12 saniye (8:40'tan sona). Solda o gün yayında olan bir mitoloji filmi, sağda abone ol; ortadaki atın üstüne gelmesin.
7. Görünürlük: planla, gün ve saat senin. Yayınlanınca sabit yorumu yaz ve sabitle.
''')
print('altyazı', n, 'satır'); print(bol)
