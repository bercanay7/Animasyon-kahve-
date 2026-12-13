#!/usr/bin/env python3
"""Neon/Carbon eval seti: cevabı bilinen kısa kliplerle okuyucunun isabetini ölçer (13 Aralık 2026).

Neden: okuyucunun bulguları iddiadır; aynı yanlış iddia (Theodora P125 "başsız gövde") dört kez geldi.
Model ya da istem değişince bu set yeniden koşulur; isabet ve yanlış alarm sayısı kayda geçer.

Kullanım:
  python3 eval.py durum   [--kaynak ad=/yol.mp4 ...]          # hangi kaynak var, hangi vaka koşabilir
  python3 eval.py hazirla --kaynak ad=/yol.mp4 ... --dizin D   # klipleri keser (+ bozma), her vakaya istem yazar
  python3 eval.py calistir --dizin D [--model "Gemini 4 Carbon (High)"]   # araclar/izle/izle.sh ile koşar
  python3 eval.py puanla  --dizin D                            # D/<id>.md cevaplarını beklenenle karşılaştırır

Kaynak yolları --kaynak ile ya da EVAL_<AD> ortam değişkeniyle (EVAL_THEODORA=/yol.mp4) verilir.
Klipler ve cevaplar depoya girmez; D scratchpad'de tutulur. Sonuç tablosu `sonuclar.md`'ye elle eklenir.
"""
import argparse, json, os, re, subprocess, sys

BURA = os.path.dirname(os.path.abspath(__file__))
V = json.load(open(os.path.join(BURA, "vakalar.json"), encoding="utf-8"))
CEVAP_KALIBI = ("\n\nCevabının SON satırı tam olarak 'CEVAP: EVET' ya da 'CEVAP: HAYIR' olsun. "
                "Emin değilsen yine birini seç ve bir önceki satırda nedenini yaz.")


def kaynaklar(arg):
    k = {ad: os.environ.get("EVAL_" + ad.upper()) for ad in V["kaynaklar"]}
    for x in arg or []:
        ad, _, p = x.partition("="); k[ad] = p
    return {ad: p for ad, p in k.items() if p}


def durum(a):
    k = kaynaklar(a.kaynak)
    for ad, bilgi in V["kaynaklar"].items():
        p = k.get(ad)
        var = bool(p and os.path.exists(p))
        print(f"{'VAR ' if var else 'EKSİK'} {ad}: {bilgi['aciklama']} · {bilgi['dosya_adi']} · {bilgi['nerede']}" + (f" → {p}" if p else ""))
    for v in V["vakalar"]:
        p = k.get(v["kaynak"])
        print(f"  {'hazır' if p and os.path.exists(p) else 'eksik'}  {v['id']} ({v['tur']}, beklenen {v['beklenen']})")


def hazirla(a):
    k = kaynaklar(a.kaynak); os.makedirs(a.dizin, exist_ok=True)
    eksik = []
    for v in V["vakalar"]:
        src = k.get(v["kaynak"])
        if not src or not os.path.exists(src):
            eksik.append(v["id"]); continue
        out = os.path.join(a.dizin, v["id"] + ".mp4")
        cmd = ["ffmpeg", "-v", "error", "-y", "-ss", str(v["bas"]), "-t", str(v["sure"]), "-i", src]
        if v.get("bozma"):
            cmd += V["bozmalar"][v["bozma"]].split()
        else:
            cmd += ["-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-c:a", "aac"]
        subprocess.run(cmd + [out], check=True)
        open(os.path.join(a.dizin, v["id"] + ".txt"), "w", encoding="utf-8").write(
            "Bu bir kısa klip; yalnız sorulan şeye cevap ver.\n\nSoru: " + v["soru"] + CEVAP_KALIBI + "\n")
        print("kesildi", out)
    if eksik:
        print("kaynak dosyası olmadığı için kesilmedi:", ", ".join(eksik))


def calistir(a):
    izle = os.path.join(os.path.dirname(BURA), "izle.sh")
    for v in V["vakalar"]:
        mp4, ist = (os.path.join(a.dizin, v["id"] + e) for e in (".mp4", ".txt"))
        if not os.path.exists(mp4):
            continue
        arg = [izle, mp4, ist, os.path.join(a.dizin, v["id"] + ".md")] + ([a.model] if a.model else [])
        print(">>", v["id"]); subprocess.run(arg)


def puanla(a):
    sat, dogru, yanlis_alarm, kacan, toplam = [], 0, 0, 0, 0
    for v in V["vakalar"]:
        p = os.path.join(a.dizin, v["id"] + ".md")
        if not os.path.exists(p):
            sat.append((v["id"], v["beklenen"], "—", "koşmadı")); continue
        t = open(p, encoding="utf-8").read()
        m = re.findall(r"CEVAP:\s*\**\s*(EVET|HAYIR)", t, re.I)
        c = m[-1].upper() if m else "?"
        ok = c == v["beklenen"]
        not_ = ""
        if ok and v.get("zaman") is not None:
            z = re.findall(r"ZAMAN:\s*\**\s*(\d+(?:[.,]\d+)?)", t)
            zz = float(z[-1].replace(",", ".")) if z else None
            ok = zz is not None and abs(zz - v["zaman"]) <= v.get("zaman_tol", 1.0)
            not_ = f"zaman {zz} (beklenen {v['zaman']} ± {v.get('zaman_tol', 1.0)})"
        toplam += 1; dogru += ok
        if not ok and c == "EVET" and v["beklenen"] == "HAYIR": yanlis_alarm += 1; not_ = "yanlış alarm " + not_
        if not ok and c == "HAYIR" and v["beklenen"] == "EVET": kacan += 1; not_ = "kaçırdı " + not_
        sat.append((v["id"], v["beklenen"], c, ("doğru " if ok else "YANLIŞ ") + not_))
    print("| vaka | beklenen | cevap | sonuç |\n|---|---|---|---|")
    for s in sat: print("| " + " | ".join(s) + " |")
    print(f"\nİsabet {dogru}/{toplam} · yanlış alarm {yanlis_alarm} · kaçan {kacan}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("is_", choices=["durum", "hazirla", "calistir", "puanla"])
    ap.add_argument("--kaynak", action="append"); ap.add_argument("--dizin"); ap.add_argument("--model")
    a = ap.parse_args()
    if a.is_ != "durum" and not a.dizin:
        sys.exit("--dizin gerekli (scratchpad'de bir klasör)")
    {"durum": durum, "hazirla": hazirla, "calistir": calistir, "puanla": puanla}[a.is_](a)


if __name__ == "__main__":
    main()
