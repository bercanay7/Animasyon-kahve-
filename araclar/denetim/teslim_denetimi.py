#!/usr/bin/env python3
"""Teslim denetimi: yazıda duran ölçülebilir kuralları tek seferde sınar (13 Aralık 2026, "kural yerine test").

Kullanım:
  python3 araclar/denetim/teslim_denetimi.py VIDEO_KLASORU [--video teslim.mp4] [--md rapor.md]

Girdi klasörde aranır; yapı videodan videoya farklı olduğu için klasöre isteğe bağlı bir `denetim.json` konabilir:
  {
    "video": "/yol/youtube_kopyasi.mp4",          # YouTube kopyası (depoda durmaz; yol ya da --video)
    "srt": "yayin/theodora.tr.srt",
    "kapaklar": ["kapak/kapak_A.jpg", "kapak/kapak_B.jpg"],
    "basliklar": ["Seçilen başlık", "Yedek"],     # verilmezse yayin.md'den çıkarılır
    "kapak_yazilari": ["SÖZ ONDA"],              # verilmezse yayin.md'deki tırnaklı BÜYÜK HARF dizileri
    "srt_ek": ["“Artık kimse ata bakmı…” [demir sesi]"],  # filmde yeniden çalınan eski söz öbekleri (geri sarma, eski kayıt)
    "srt_kesik": {"bakmı… …yordu": "bakmıyordu"},  # görüntü donunca ortasından kesilen sözcük
    "alt_bant": {"durum": "GEÇTİ", "kanit": "..."}, # projeye uyarlanmış alt_bant.js yoksa elle ölçüm
    "sapmalar": {"ikinci_cumle": "neden (uretim_plani.md'ye de yazıldı)"}
  }

Durumlar: GEÇTİ · KALDI · UYARI (bakılacak, teslimi durdurmaz) · ATLANDI (girdi yok) · SAPMA (tavsiyeden
gerekçeli sapma; CLAUDE.md "kuralların ağırlığı"). Esnemez denetimler (kelime tuzakları) sapmayla geçilmez.
Sonuç: bir KALDI bile varsa KALDI; ATLANDI olan denetim teslimden önce dosyayla yeniden çalıştırılır.

Var olanları çağırır, yeniden yazmaz: araclar/analiz/tempo_kontrol.py, araclar/analiz/tts_alt_denetim.py,
projenin tools/alt_bant.js'i (lale-cilginligi/tools/alt_bant.js kalıbı).
"""
import argparse, glob, json, os, re, subprocess, sys

KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ESNEMEZ = {"kelime_tuzagi"}

# Eşikler (kaynak: CLAUDE.md "İş akışı" ve "Tavsiyelerin özü"; kanal/TAVSIYELER.md)
ILK_KELIME, ILK_SN = 8, 3.0
IKINCI_KELIME = 10           # "ikinci cümle de kısa": sayısal karşılığı yok; 10 kelime varsayıldı
BASLIK_KAR, BASLIK_ADAY = 45, 10
LUFS_HEDEF, LUFS_TOL, TP_TAVAN = -14.0, 0.5, -1.0
YT_TAVAN = 400 * 1024 * 1024
KAPAK_TAVAN = 2 * 1000 * 1000  # YouTube sınırı 2 MB
SRT_CPS_KALDI, SRT_CPS_UYARI, SRT_SATIR, SRT_SATIR_SAYI = 21.0, 17.0, 42, 2
SRT_KAYMA = 0.35             # sn: öbek başı ile cümlenin ses başı arasında izin verilen fark


class Rapor:
    def __init__(self, sapmalar):
        self.satir, self.sapmalar = [], sapmalar or {}

    def ekle(self, ad, durum, neden=""):
        if durum == "KALDI" and ad in self.sapmalar and ad not in ESNEMEZ:
            durum, neden = "SAPMA", f"{neden} · gerekçe: {self.sapmalar[ad]}"
        self.satir.append((ad, durum, neden))

    def sonuc(self):
        return "KALDI" if any(d == "KALDI" for _, d, _ in self.satir) else "GEÇTİ"

    def tablo(self):
        out = ["| denetim | durum | neden |", "|---|---|---|"]
        out += [f"| {a} | {d} | {n.replace('|', '/')} |" for a, d, n in self.satir]
        say = {d: sum(1 for _, x, _ in self.satir if x == d) for d in ("GEÇTİ", "KALDI", "UYARI", "ATLANDI", "SAPMA")}
        out.append("")
        out.append(f"**Sonuç: {self.sonuc()}** · " + " · ".join(f"{k} {v}" for k, v in say.items() if v))
        if say["ATLANDI"]:
            out.append("ATLANDI olanlar girdi verilince yeniden çalıştırılır; teslimden önce hepsi koşmuş olmalı.")
        return "\n".join(out)


# ---------- girdiler ----------
def bul(klasor, desen):
    return sorted(glob.glob(os.path.join(klasor, desen), recursive=True))


def yukle_ayar(klasor):
    p = os.path.join(klasor, "denetim.json")
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}


def yol(klasor, p):
    return p if os.path.isabs(p) else os.path.join(klasor, p)


def senaryo_ve_zaman(klasor):
    S = json.load(open(os.path.join(klasor, "senaryo.json"), encoding="utf-8"))
    seg = S.get("segments", S) if isinstance(S, dict) else S
    cues = {}
    tl = os.path.join(klasor, "timeline.js")
    if os.path.exists(tl):
        t = open(tl, encoding="utf-8").read()
        if "window.CUES" in t:
            i0 = t.index("{", t.index("window.CUES"))
            cues, _ = json.JSONDecoder().raw_decode(t[i0:])
    satir = []
    for x in seg:
        c = cues.get(x["id"], {})
        satir.append(dict(id=x["id"], alt=x.get("alt") or x.get("tts", ""), s=c.get("s"), e=c.get("e")))
    if cues:
        satir = [r for r in satir if r["s"] is not None]
        satir.sort(key=lambda r: r["s"])
    return satir, bool(cues)


def kelimeler(t):
    t = re.sub(r"\[[^\]]*\]", " ", t)
    return [w for w in re.split(r"\s+", re.sub(r"[^\wçğıöşüâîûÇĞİÖŞÜÂÎÛ'’ ]+", " ", t)) if w]


def norm(t):
    return " ".join(w.lower().replace("’", "'") for w in kelimeler(t))


# ---------- 1. açılış ----------
def acilis(r, satir, zamanli):
    if not satir:
        return r.ekle("ilk_cumle", "ATLANDI", "senaryo.json boş")
    a = satir[0]
    k = len(kelimeler(a["alt"]))
    sure = (a["e"] - a["s"]) if zamanli and a["e"] is not None else None
    neden = f"{a['id']} «{a['alt']}»: {k} kelime" + (f", {sure:.2f} sn" if sure is not None else ", süre yok (timeline.js CUES)")
    ok = k <= ILK_KELIME and (sure is None or sure <= ILK_SN)
    r.ekle("ilk_cumle", "GEÇTİ" if ok else "KALDI", neden + f" (sınır ≤ {ILK_KELIME} kelime, ≤ {ILK_SN:g} sn)")
    if len(satir) > 1:
        b = satir[1]; k2 = len(kelimeler(b["alt"]))
        r.ekle("ikinci_cumle", "GEÇTİ" if k2 <= IKINCI_KELIME else "KALDI",
               f"{b['id']} «{b['alt']}»: {k2} kelime (sınır ≤ {IKINCI_KELIME}, varsayım)")


# ---------- 2. var olan senaryo betikleri ----------
def calistir(arglar, cwd=KOK):
    p = subprocess.run(arglar, cwd=cwd, capture_output=True, text=True, timeout=900)
    return p.returncode, p.stdout + p.stderr


def senaryo_betikleri(r, klasor):
    sj = os.path.join(klasor, "senaryo.json")
    kod, out = calistir([sys.executable, os.path.join(KOK, "araclar/analiz/tts_alt_denetim.py"), sj])
    m = re.search(r"(\d+) segmentte sözcük farkı", out)
    if m:
        r.ekle("tts_alt", "UYARI", f"{m.group(1)} segmentte tts ≠ alt; her biri düzeltilmiş ya da 'bilerek' (okunuş) olmalı: python3 araclar/analiz/tts_alt_denetim.py {os.path.relpath(sj, KOK)}")
    elif kod == 0:
        r.ekle("tts_alt", "GEÇTİ", "tts ile alt aynı (sayı yazımı hariç)")
    else:
        r.ekle("tts_alt", "ATLANDI", out.strip().splitlines()[-1] if out.strip() else f"çıkış {kod}")
    arg = [sys.executable, os.path.join(KOK, "araclar/analiz/tempo_kontrol.py"), sj]
    if os.path.exists(os.path.join(klasor, "timeline.js")):
        arg.append(os.path.join(klasor, "timeline.js"))
    kod, out = calistir(arg)
    kopru = re.search(r"Köprü adayları[^:]*: (.*)", out)
    erken = re.search(r"İlk iki dakikada soyut adaylar[^:]*: (.*)", out)
    if kopru and erken:
        k, e = kopru.group(1).strip(), erken.group(1).strip()
        r.ekle("kopru", "GEÇTİ" if k == "yok" else "UYARI", f"kancadan hikâyeye köprü adayları: {k}")
        r.ekle("erken_soyut", "GEÇTİ" if e == "yok" else "UYARI", f"ilk iki dakikada soyut adaylar: {e} (başkan 'olaya bağlı mı' diye bakar)")
    else:
        r.ekle("tempo_kontrol", "ATLANDI", f"tempo_kontrol.py okunamadı (çıkış {kod})")


# ---------- 3. başlık ve kapak yazısı ----------
def basliklari_cikar(md):
    secilen, adaylar = [], []
    for line in md.splitlines():
        m = re.search(r"Başlık:\s*`([^`]+)`", line)
        if m: secilen.append(m.group(1).strip())
        m = re.match(r"\s*-\s*\*\*(Asıl|Yedek)[^*]*\*\*\s*(?:\([^)]*\))?\s*:?\s*(.+)$", line)
        if m: (secilen if m.group(1) == "Asıl" else adaylar).append(m.group(2).strip().strip("`*"))
        m = re.match(r"\|\s*\d+\s*\|\s*([^|]+?)\s*\|", line)
        if m: adaylar.append(m.group(1).strip().strip("`*"))
    return list(dict.fromkeys(secilen)), list(dict.fromkeys(adaylar))


def kapak_yazilarini_cikar(md):
    ust = "A-ZÇĞİÖŞÜÂÎÛ"
    bul_ = re.findall(r'["“(]([' + ust + r'0-9][' + ust + r'0-9 .,!?\'’/…\-]{2,})["”)]', md)
    return list(dict.fromkeys(b.strip() for b in bul_ if sum(c.isalpha() for c in b) >= 3))


def tuzaklar():
    """kanal/HASSASIYET.md 'Kelime tuzakları' bölümündeki `desen` — neden satırları."""
    t = open(os.path.join(KOK, "kanal/HASSASIYET.md"), encoding="utf-8").read()
    i = t.find("## Kelime tuzakları")
    if i < 0: return []
    blok = t[i:].split("\n## ", 2)[0] if t[i:].count("\n## ") else t[i:]
    return [(m.group(1), m.group(2).strip()) for m in re.finditer(r"^- `([^`]+)`\s*[—-]\s*(.+)$", blok, re.M)]


def tr_kucuk(s):
    return s.replace("I", "ı").replace("İ", "i").lower()


def baslik_kapak(r, klasor, ayar):
    md_yol = os.path.join(klasor, "yayin.md")
    md = open(md_yol, encoding="utf-8").read() if os.path.exists(md_yol) else ""
    secilen, adaylar = basliklari_cikar(md)
    if ayar.get("basliklar"):
        secilen, adaylar = ayar["basliklar"][:1], ayar["basliklar"][1:]
    if not secilen and not adaylar:
        r.ekle("baslik_uzunluk", "ATLANDI", "yayin.md'de başlık bulunamadı (denetim.json 'basliklar')")
    else:
        uzun = [f"«{b}» {len(b)}" for b in secilen if len(b) > BASLIK_KAR]
        r.ekle("baslik_uzunluk", "KALDI" if uzun else "GEÇTİ",
               ("seçilen başlık uzun: " + "; ".join(uzun)) if uzun else
               "seçilen: " + "; ".join(f"«{b}» {len(b)}" for b in secilen) + f" (≤ {BASLIK_KAR})")
        n = len(set(secilen + adaylar))
        uzun_aday = [b for b in adaylar if len(b) > BASLIK_KAR]
        r.ekle("baslik_aday", "GEÇTİ" if n >= BASLIK_ADAY else "UYARI",
               f"yayin.md'de {n} aday (öneri ≥ {BASLIK_ADAY}; adaylar uretim_plani.md'de olabilir)" +
               (f"; > {BASLIK_KAR} karakter: {len(uzun_aday)}" if uzun_aday else ""))
    yazilar = ayar.get("kapak_yazilari") or kapak_yazilarini_cikar(md)
    # kapak yazısı başlığı tekrar etmez (KAPAK_SISTEMI kural 5; İkaros "İKİ UYARI VARDI" / "…Öteki Uyarı Neydi?" TO %1,08)
    if secilen and yazilar:
        def kokler(t): return {tr_kucuk(w)[:5] for w in kelimeler(t) if len(w) >= 4}
        ort = [f"«{y}» ~ «{b}»: {', '.join(sorted(kokler(y) & kokler(b)))}" for y in yazilar for b in secilen[:1] if kokler(y) & kokler(b)]
        r.ekle("kapak_baslik_tekrar", "UYARI" if ort else "GEÇTİ",
               ("kapak yazısı başlıkla ortak kök taşıyor (yeni merak açmıyor olabilir): " + "; ".join(ort)) if ort else "kapak yazıları başlıkla ortak kök taşımıyor")
    metinler = secilen + adaylar + yazilar
    T = tuzaklar()
    if not T:
        return r.ekle("kelime_tuzagi", "ATLANDI", "kanal/HASSASIYET.md'de 'Kelime tuzakları' bölümü yok")
    vur = []
    for s in metinler:
        for desen, neden in T:
            if re.search(desen, tr_kucuk(s)):
                vur.append(f"«{s}» ~ {desen} ({neden})")
    r.ekle("kelime_tuzagi", "KALDI" if vur else "GEÇTİ",
           "; ".join(vur) if vur else f"{len(metinler)} metin (başlık {len(secilen) + len(adaylar)}, kapak yazısı {len(yazilar)}), {len(T)} desen")


# ---------- 4. SRT ----------
def srt_oku(p):
    t = open(p, encoding="utf-8-sig").read().replace("\r", "")
    obek = []
    for b in re.split(r"\n\s*\n", t.strip()):
        L = b.split("\n")
        m = re.match(r"(\d+):(\d+):(\d+)[,.](\d+)\s*-->\s*(\d+):(\d+):(\d+)[,.](\d+)", L[1] if len(L) > 1 else "")
        if not m: continue
        g = [int(x) for x in m.groups()]
        s = g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 1000
        e = g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 1000
        obek.append(dict(n=L[0].strip(), s=s, e=e, satir=L[2:], metin=" ".join(L[2:])))
    return obek


def srt_denetimi(r, srt, satir, zamanli, video_sure, ek=(), kesik=None):
    if not srt:
        return r.ekle("srt", "ATLANDI", "SRT yok")
    O = srt_oku(srt)
    ad = os.path.relpath(srt, KOK)
    if not O:
        return r.ekle("srt_sira", "KALDI", f"{ad}: öbek okunamadı")
    hata = []
    for i, o in enumerate(O):
        if o["e"] <= o["s"]: hata.append(f"#{o['n']} sıfır/eksi süre")
        if i and o["s"] < O[i - 1]["e"] - 1e-3: hata.append(f"#{o['n']} öncekiyle çakışıyor")
        if i and o["s"] < O[i - 1]["s"]: hata.append(f"#{o['n']} zaman sırası bozuk")
    if video_sure and O[-1]["e"] > video_sure + 0.05: hata.append(f"son öbek videonun sonunu aşıyor ({O[-1]['e']:.2f} > {video_sure:.2f})")
    r.ekle("srt_sira", "KALDI" if hata else "GEÇTİ", "; ".join(hata[:6]) if hata else f"{ad}: {len(O)} öbek, sıra ve süreler doğru")
    # biçim ve okunma hızı
    bicim = [f"#{o['n']} {len(o['satir'])} satır" for o in O if len(o["satir"]) > SRT_SATIR_SAYI]
    bicim += [f"#{o['n']} {len(s)} kar." for o in O for s in o["satir"] if len(s) > SRT_SATIR]
    cps = [(len(o["metin"].replace(" ", "")) / max(o["e"] - o["s"], 1e-3), o) for o in O]
    cok = [f"#{o['n']} {c:.1f}" for c, o in cps if c > SRT_CPS_KALDI]
    hizli = [f"#{o['n']} {c:.1f}" for c, o in cps if SRT_CPS_UYARI < c <= SRT_CPS_KALDI]
    med = sorted(c for c, _ in cps)[len(cps) // 2]
    r.ekle("srt_bicim", "KALDI" if bicim else "GEÇTİ", "; ".join(bicim[:6]) if bicim else f"≤ {SRT_SATIR_SAYI} satır, ≤ {SRT_SATIR} karakter")
    r.ekle("srt_hiz", "KALDI" if cok else ("UYARI" if hizli else "GEÇTİ"),
           f"medyan {med:.1f} kar/sn" + (f"; > {SRT_CPS_KALDI:g}: {', '.join(cok[:6])}" if cok else "") +
           (f"; {SRT_CPS_UYARI:g}–{SRT_CPS_KALDI:g} arası: {', '.join(hizli[:6])}" if hizli else ""))
    # metin ve ses: SRT metni = alt metni; her cümlenin ilk öbeği cümlenin ses başında başlar
    if not satir:
        return
    # denetim.json 'srt_ek': filmde yeniden çalınan eski sözler (geri sarma, eski kayıt) senaryonun ikinci kez okunması sayılmaz
    O = [o for o in O if o['metin'] not in set(ek)]
    # donmanın yarıda kestiği söz ("…bakmı…" [demir sesi] "…yordu.") tek öbek sayılır; ortasından bölünen sözcük denetim.json 'srt_kesik'te: {"bakmı… …yordu": "bakmıyordu"}
    B = []
    for o in O:
        son = next((q for q in reversed(B) if norm(q["metin"])), None)
        if son and o["metin"].startswith("…") and son["metin"].endswith("…"):
            son["metin"] += " " + o["metin"]; son["e"] = o["e"]
            for x, y in (kesik or {}).items(): son["metin"] = son["metin"].replace(x, y)
        else: B.append(dict(o))
    O = B
    srt_m, alt_m = norm(" ".join(o["metin"] for o in O)), norm(" ".join(x["alt"] for x in satir))
    if srt_m == alt_m:
        r.ekle("srt_metin", "GEÇTİ", "SRT metni senaryo 'alt' ile birebir")
    else:
        a, b = srt_m.split(), alt_m.split()
        i = next((k for k in range(min(len(a), len(b))) if a[k] != b[k]), min(len(a), len(b)))
        r.ekle("srt_metin", "KALDI", f"ilk fark {i}. sözcükte: SRT «{' '.join(a[i:i + 6])}» ↔ alt «{' '.join(b[i:i + 6])}»")
    if not zamanli:
        return r.ekle("srt_ses", "ATLANDI", "timeline.js CUES yok: cümle zamanları bilinmiyor")
    # öbekleri cümlelere sözcük sayısıyla dağıt
    sira, j, kayan, bos = [], 0, [], []
    for x in satir:
        hedef, top, ilk = len(norm(x["alt"]).split()), 0, None
        while j < len(O) and top < hedef:
            if not norm(O[j]["metin"]): j += 1; continue      # yalnız [ses betimi] olan öbek söz sayılmaz
            ilk = O[j] if ilk is None else ilk
            top += len(norm(O[j]["metin"]).split()); son = O[j]; j += 1
        if ilk is None:
            bos.append(x["id"]); continue
        fark = ilk["s"] - x["s"]
        if len(ilk["satir"]) > 1 and re.fullmatch(r"\[[^\]]*\]", ilk["satir"][0].strip()) and -0.8 <= fark < 0: fark = 0.0      # üst satırı [ses notu]: öbek sesle başlar, sözden önce açılması beklenir
        if abs(fark) > SRT_KAYMA or son["e"] < x["e"] - 0.1:
            kayan.append(f"{x['id']} baş {fark:+.2f} sn, son {son['e'] - x['e']:+.2f} sn")
    neden = f"{len(satir) - len(kayan) - len(bos)}/{len(satir)} cümle sesle örtüşüyor (baş ±{SRT_KAYMA} sn, öbek sesin sonundan önce kapanmaz)"
    if kayan: neden += "; kayan: " + "; ".join(kayan[:5]) + (f" (+{len(kayan) - 5})" if len(kayan) > 5 else "")
    if bos: neden += "; öbeksiz: " + ", ".join(bos[:5])
    r.ekle("srt_ses", "KALDI" if (kayan or bos) else "GEÇTİ", neden)


# ---------- 5. video ----------
def ffprobe(p):
    kod, out = calistir(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", p])
    return json.loads(out) if kod == 0 else None


def video_denetimi(r, p):
    if not p or not os.path.exists(p):
        for ad in ("video_bicim", "video_renk", "ses_dili", "youtube_boyut", "loudness"):
            r.ekle(ad, "ATLANDI", "YouTube kopyası yok (--video ya da denetim.json 'video'; teslim dosyası depoda durmaz)")
        return None
    J = ffprobe(p)
    if not J:
        r.ekle("video_bicim", "KALDI", "ffprobe okuyamadı"); return None
    V = next((s for s in J["streams"] if s["codec_type"] == "video"), {})
    A = [s for s in J["streams"] if s["codec_type"] == "audio"]
    fps = V.get("avg_frame_rate", "0/1"); n, d = (int(x) for x in fps.split("/")); fps_f = n / d if d else 0
    h = []
    if (V.get("width"), V.get("height")) != (1920, 1080): h.append(f"{V.get('width')}×{V.get('height')}")
    if abs(fps_f - 30) > 0.01: h.append(f"{fps_f:.3f} fps")
    if V.get("codec_name") != "h264": h.append(f"görüntü {V.get('codec_name')}")
    if not A or A[0].get("codec_name") != "aac": h.append(f"ses {A[0].get('codec_name') if A else 'yok'}")
    r.ekle("video_bicim", "KALDI" if h else "GEÇTİ", "; ".join(h) if h else "1920×1080, 30 fps, H.264 + AAC")
    renk = {k: V.get(k) for k in ("color_primaries", "color_transfer", "color_space")}
    kotu = {k: v for k, v in renk.items() if v != "bt709"}
    r.ekle("video_renk", "KALDI" if kotu else "GEÇTİ", ("BT.709 değil: " + ", ".join(f"{k}={v}" for k, v in kotu.items())) if kotu else "BT.709 (primaries, transfer, matrix)")
    dil = (A[0].get("tags", {}) or {}).get("language") if A else None
    r.ekle("ses_dili", "GEÇTİ" if dil in ("tur", "tr") else "KALDI", f"ses dili etiketi: {dil or 'yok'} (beklenen tur)")
    boy = os.path.getsize(p)
    r.ekle("youtube_boyut", "GEÇTİ" if boy <= YT_TAVAN else "KALDI", f"{boy / 1048576:.1f} MiB (≤ 400 MiB)")
    kod, out = calistir(["ffmpeg", "-nostats", "-hide_banner", "-i", p, "-map", "0:a:0", "-af", "ebur128=peak=true", "-f", "null", "-"])
    I = re.findall(r"I:\s+(-?[\d.]+) LUFS", out); TP = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", out)
    if not I or not TP:
        r.ekle("loudness", "ATLANDI", "ebur128 ölçülemedi")
    else:
        i, tp = float(I[-1]), float(TP[-1])
        ok = abs(i - LUFS_HEDEF) <= LUFS_TOL and tp <= TP_TAVAN
        r.ekle("loudness", "GEÇTİ" if ok else "KALDI", f"{i:.1f} LUFS (hedef {LUFS_HEDEF:g} ± {LUFS_TOL}), gerçek tepe {tp:.1f} dBTP (≤ {TP_TAVAN:g})")
    donuk_denetimi(r, p)
    return float(J["format"].get("duration", 0)) or None


def donuk_denetimi(r, p):
    """Donuk plan ve takılma (araclar/denetim/donuk_kare.py; CLAUDE.md "donuk plan yok"). Bitiş kartı beklemesi (son 5 sn) hoş görülür."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    try:
        import donuk_kare
        d = donuk_kare.denetle(p, hosgor=5.0)
    except Exception as e:
        return r.ekle("donuk_plan", "ATLANDI", f"donuk_kare çalışmadı: {e}")
    if d["donuk"] or d["takilma"]:
        ara = ", ".join(f"{x['bas']:.1f}–{x['bit']:.1f} sn" for x in d["donuk"][:6])
        r.ekle("donuk_plan", "UYARI", f"{len(d['donuk'])} donuk aralık ({ara}); {len(d['takilma'])} takılma {d['takilma'][:6]}; karede bak")
    else:
        r.ekle("donuk_plan", "GEÇTİ", f"≥ 1,5 sn donuk aralık yok, takılma yok (hareket medyanı {d['hareket_medyan']})")


# ---------- 6. kapak ----------
def kapak_denetimi(r, kapaklar):
    if not kapaklar:
        return r.ekle("kapak", "ATLANDI", "kapak_*.jpg yok")
    from PIL import Image
    for p in kapaklar:
        h = []
        try:
            im = Image.open(p)
            if im.format != "JPEG": h.append(f"biçim {im.format}")
            if im.size != (1280, 720): h.append(f"{im.size[0]}×{im.size[1]}")
        except Exception as e:
            h.append(f"açılamadı: {e}")
        boy = os.path.getsize(p)
        if boy >= KAPAK_TAVAN: h.append(f"{boy / 1e6:.2f} MB")
        r.ekle(f"kapak {os.path.basename(p)}", "KALDI" if h else "GEÇTİ",
               "; ".join(h) if h else f"1280×720 JPG, {boy / 1e6:.2f} MB")


# ---------- 7. alt bant ----------
def alt_bant(r, klasor, ayar):
    for aday in ("tools/alt_bant.js", "test/alt_bant.js"):
        p = os.path.join(klasor, aday)
        if os.path.exists(p):
            kod, out = calistir(["node", p], cwd=klasor)
            temiz = "alt bant temiz" in out
            return r.ekle("alt_bant", "GEÇTİ" if temiz else "KALDI",
                          "ekran yazısı y ≤ 880" if temiz else (out.strip().splitlines() or [f"çıkış {kod}"])[0][:200])
    el = ayar.get("alt_bant")
    if el:
        return r.ekle("alt_bant", el.get("durum", "UYARI"), "elle ölçüm: " + el.get("kanit", ""))
    r.ekle("alt_bant", "ATLANDI", "projede tools/alt_bant.js yok (lale-cilginligi/tools/alt_bant.js kalıbı; film SHOTS/shotState/renderFrame vermeli) ve denetim.json'da elle ölçüm yok")


def konusmasiz_ses(r, vid, srt):
    """Anlatımın olmadığı yerlerde (SRT boşlukları ≥ 2 sn ve son öbekten sonraki kuyruk) ses düzeyi.
    Epiktetos dersi (16 Aralık): 72 sn'lik alev gürültüsü ve loudnorm'un kaldırdığı kuyruk genel LUFS'tan görünmedi;
    konuşmasız yerde düzey anlatımın yalnız 5-6 dB altındaydı. Müzik bilerek öne çıkıyorsa denetim.json 'sapmalar'."""
    if not vid or not srt or not os.path.exists(vid) or not os.path.exists(srt):
        r.ekle("konusmasiz_ses", "ATLANDI", "video ya da SRT yok"); return
    try:
        import numpy as np
    except ImportError:
        r.ekle("konusmasiz_ses", "ATLANDI", "numpy yok"); return
    SR = 16000
    ham = subprocess.run(["ffmpeg", "-v", "error", "-i", vid, "-map", "0:a:0", "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True).stdout
    x = np.frombuffer(ham, "<i2").astype(np.float32) / 32768
    if len(x) < SR * 10:
        r.ekle("konusmasiz_ses", "ATLANDI", "ses okunamadı"); return
    db = lambda a, b: 10 * np.log10(float((x[int(a * SR):int(b * SR)] ** 2).mean()) + 1e-12)
    ob = srt_oku(srt); sure = len(x) / SR
    konusma = float(np.median([db(o["s"], o["e"]) for o in ob if o["e"] - o["s"] > 0.5]))
    bos = [(a["e"] + 0.4, b["s"] - 0.3) for a, b in zip(ob, ob[1:]) if b["s"] - a["e"] >= 2.7]
    kuyruk = (ob[-1]["e"] + 0.5, sure - 1.0)
    olc = []          # (fark dB, başlangıç, bitiş, ad)
    for a, b in bos:
        olc.append((max(db(t, min(t + 1, b)) for t in np.arange(a, b - 0.5, 0.5)) - konusma, a, b, "boşluk"))
    if kuyruk[1] - kuyruk[0] >= 3:
        d = [db(t, t + 1) for t in np.arange(kuyruk[0], kuyruk[1] - 1, 1.0)]
        olc.append((float(np.median(d)) - konusma, kuyruk[0], kuyruk[1], "kuyruk"))
    if not olc:
        r.ekle("konusmasiz_ses", "GEÇTİ", "≥ 2,7 sn konuşmasız yer yok"); return
    zs = lambda t: f"{int(t // 60)}:{t % 60:04.1f}"
    k = [o for o in olc if o[3] == "kuyruk"]
    en = max(olc, key=lambda o: o[0])
    durum = "GEÇTİ"; not_ = []
    if k:
        f = k[0][0]; not_.append(f"kuyruk {zs(k[0][1])}–{zs(k[0][2])}: anlatımın {-f:.1f} dB altında")
        if f > -8: durum = "KALDI"
        elif f > -11: durum = "UYARI"
    if en[3] != "kuyruk":
        not_.append(f"en yüksek boşluk {zs(en[1])}–{zs(en[2])}: {en[0]:+.1f} dB")
        if en[0] > 0 and durum == "GEÇTİ": durum = "UYARI"
    r.ekle("konusmasiz_ses", durum, "; ".join(not_) + " (kuyruk < 8 dB altı kalır, < 11 uyarı: bitiş ekranında gürültü/uğultu mu, kulakla dinle)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("klasor"); ap.add_argument("--video"); ap.add_argument("--md")
    a = ap.parse_args()
    k = os.path.abspath(a.klasor)
    ayar = yukle_ayar(k)
    r = Rapor(ayar.get("sapmalar"))
    satir, zamanli = senaryo_ve_zaman(k) if os.path.exists(os.path.join(k, "senaryo.json")) else ([], False)
    acilis(r, satir, zamanli)
    if satir: senaryo_betikleri(r, k)
    baslik_kapak(r, k, ayar)
    vid = a.video or (yol(k, ayar["video"]) if ayar.get("video") else None)
    if not vid:
        mp4 = [p for p in bul(k, "**/*.mp4") if os.path.getsize(p) > 50 * 1048576]
        vid = max(mp4, key=os.path.getsize) if mp4 else None
    sure = video_denetimi(r, vid)
    srt = yol(k, ayar["srt"]) if ayar.get("srt") else next(iter(bul(k, "*.srt") + bul(k, "*/*.srt")), None)
    srt_denetimi(r, srt, satir, zamanli, sure, ayar.get("srt_ek") or (), ayar.get("srt_kesik"))
    konusmasiz_ses(r, vid, srt)
    kap = [yol(k, p) for p in ayar["kapaklar"]] if ayar.get("kapaklar") else bul(k, "kapak/kapak_*.jpg")
    kapak_denetimi(r, kap)
    alt_bant(r, k, ayar)
    baslik = f"# Teslim denetimi: {os.path.relpath(k, KOK)}\n\nvideo: {vid or 'yok'}\n"
    metin = baslik + "\n" + r.tablo()
    print(metin)
    if a.md:
        open(a.md, "w", encoding="utf-8").write(metin + "\n")
    sys.exit(1 if r.sonuc() == "KALDI" else 0)


if __name__ == "__main__":
    main()
