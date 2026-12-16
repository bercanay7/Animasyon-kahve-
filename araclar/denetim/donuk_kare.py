#!/usr/bin/env python3
"""Donuk plan ve takılma denetimi ("animasyon hiç durmasın", kullanıcının önerisi; CLAUDE.md "donuk plan yok").

Fikir kaynağı (16 Aralık 2026): fornhere/edit-motoru'nun donuk kare / hücre takılması yaklaşımı. O depoda lisans
dosyası yok; kod alınmadı, yöntem bu dosyada baştan yazıldı.

Ne ölçer (videoyu 160×90 gri olarak çözer, ardışık kareler arası mutlak fark, 0–255):
  - hücre ızgarası 8×6: her karede EN ÇOK değişen hücrenin farkı. Küçük bir yerel hareket (yanan kor, kayan duman)
    planı "canlı" sayar; bütün karenin ortalaması yerel hareketi yutardı.
  - DONUK ARALIK: en çok değişen hücre bile eşiğin altında kalırken geçen ≥ --en-az saniye. Sessiz bitiş kartı
    gibi bilinçli duruşlar --hosgor ile verilir (ör. son 5 sn).
  - TAKILMA: hareketin ortasında tek ya da iki kare sıfır fark (render'da kaybolan/tekrarlanan kare).
Kullanım:
  python3 araclar/denetim/donuk_kare.py video.mp4 [--esik 0.6] [--en-az 1.5] [--hosgor SON_SN] [--json cikti.json]
Sınama (16 Aralık): sentetik 2 sn dondurma 3,03–5,03 sn doğru bulundu. Theodora teslimi (10:44): 9 aralık, 1,5–2,3 sn; karede bakıldı: biri çok yavaş kayan gemi, biri duran kitap sayfaları, yani "neredeyse durgun" anlar. Eşik bilerek hassas: işaret, karar değil.
Çıkış kodu 0; denetim yalnız işaret koyar. teslim_denetimi.py bunu UYARI olarak çağırır.
"""
import argparse, json, subprocess, sys
import numpy as np

W, H, GX, GY = 160, 90, 8, 6


def kareler(yol):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", yol, "-vf", f"scale={W}:{H},format=gray",
                          "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    n = W * H
    while True:
        b = p.stdout.read(n)
        if len(b) < n: break
        yield np.frombuffer(b, np.uint8).reshape(H, W).astype(np.int16)
    p.wait()


def fps_al(yol):
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=avg_frame_rate",
                        "-of", "csv=p=0", yol], capture_output=True, text=True).stdout.strip()
    a, b = (int(x) for x in o.split("/")); return a / b if b else 30.0


def olc(yol):
    hy, hx = H // GY, W // GX
    onceki, seri = None, []
    for k in kareler(yol):
        if onceki is not None:
            d = np.abs(k - onceki)[:hy * GY, :hx * GX].reshape(GY, hy, GX, hx).mean(axis=(1, 3))
            seri.append(float(d.max()))
        onceki = k
    return np.array(seri)


def denetle(yol, esik=0.6, en_az=1.5, hosgor=0.0):
    fps = fps_al(yol); m = olc(yol); sure = (len(m) + 1) / fps
    donuk, i = [], 0
    while i < len(m):
        if m[i] < esik:
            j = i
            while j < len(m) and m[j] < esik: j += 1
            bas, bit = (i + 1) / fps, (j + 1) / fps
            if bit - bas >= en_az and not (hosgor and bas >= sure - hosgor - 0.05):
                donuk.append({"bas": round(bas, 2), "bit": round(bit, 2), "sn": round(bit - bas, 2)})
            i = j
        else:
            i += 1
    takilma = []
    for i in range(3, len(m) - 3):
        if m[i] < 0.05 and min(m[i - 3:i]) > 2 * esik and min(m[i + 1:i + 4]) > 2 * esik:
            takilma.append(round((i + 1) / fps, 2))
    return {"video": yol, "fps": fps, "sure": round(sure, 2), "esik": esik, "en_az": en_az,
            "donuk": donuk, "takilma": takilma,
            "hareket_medyan": round(float(np.median(m)), 3) if len(m) else 0}


def main():
    a = argparse.ArgumentParser()
    a.add_argument("video"); a.add_argument("--esik", type=float, default=0.6)
    a.add_argument("--en-az", type=float, default=1.5); a.add_argument("--hosgor", type=float, default=0.0)
    a.add_argument("--json")
    g = a.parse_args()
    r = denetle(g.video, g.esik, g.en_az, g.hosgor)
    if g.json: json.dump(r, open(g.json, "w"), ensure_ascii=False, indent=1)
    print(f"{r['video']}: {r['sure']} sn, hareket medyanı {r['hareket_medyan']}")
    print(f"donuk aralık (≥ {r['en_az']} sn, en çok değişen hücre < {r['esik']}): {len(r['donuk'])}")
    for d in r["donuk"]: print(f"  {d['bas']:8.2f} – {d['bit']:8.2f}  ({d['sn']} sn)")
    print(f"takılma (hareket ortasında sıfır fark): {len(r['takilma'])}" + (f"  {r['takilma'][:20]}" if r["takilma"] else ""))


if __name__ == "__main__":
    main()
