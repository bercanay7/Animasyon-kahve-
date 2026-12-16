#!/usr/bin/env python3
"""Uyku derlemesi montajı: altı kaynak video + yedi geçiş klibi → tek video ve tek Türkçe SRT.

    python3 uyku-derlemesi/tools/montaj.py \
        --kaynak sisifos=/yol/sisifos.mp4 ikaros=/yol/ikaros.mp4 narkissos=... orfeus=... gilgamis=... prometheus=... \
        [--kesim uyku-derlemesi/kesim.json] [--gecis uyku-derlemesi/cikti/gecis] [--srt orfeus=/yol/orfeus.srt] \
        [--cikti uyku-derlemesi/cikti/uyku_icin_mitoloji.mp4] [--hedef -18] [--tavan -1.5] [--preset medium] [--sadece-srt] [--dogrula]

Ne yapar:
- kesim.json'daki her video için [baslangic, bitis] aralığını alır, `cikar` aralıklarını çıkarır; parçalar 1920×1080, 30 fps, yuv420p'ye getirilir.
- Mekân sıçramalarında (video ↔ geçiş sınırı) kararıp açılma: `yumusak_gecis` sn (görüntü ve ses birlikte). Videonun içindeki
  kesimlerde daha kısa (`ic_kesim_yumusak`). Geçiş klipleri kendi içinde kararıp açıldığı için onlara ek kararma konmaz.
- Ses: her kaynak videonun tutulan aralığı ölçülür (EBU R128) ve doğrusal kazançla hedefe getirilir (−18 LUFS; dinamik loudnorm
  değil: pompalama yok). Geçiş klipleri zaten −18'de (tools/ses.py). Sonra bütün ses birlikte hafif bir kompresörden
  (eşik −22 dB, oran 1,8; kaynak miksleri düz olduğu için müzik ayrı kısılamaz, tepeler yumuşar) ve limiter'dan geçer;
  son ölçümle kazanç düzeltilir, tavan −1,5 dBTP.
- Prometheus'un son `kararma.son_saniye` saniyesinde görüntü yavaşça `hedef_karanlik` oranında kararır (sonra G6'nın ateşi).
- SRT: her videonun SRT'si kesimlere göre kaydırılır (kesilen aralıktaki altyazı düşer, sınırdaki kırpılır); geçiş metinleri
  zaman.json'daki ölçülmüş ifade sınırlarından eklenir. Orfeus'un SRT'si depoda yok: --srt orfeus=... verilmezse o bölüm altyazısız kalır (uyarı).
Ara dosyalar --is klasöründe (varsayılan cikti/.montaj); bitince silinebilir. mp4/wav depoya girmez.
"""
import argparse, json, os, re, shutil, subprocess, sys
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent          # uyku-derlemesi/
DEPO = KOK.parent
FPS = 30


def calis(cmd, yakala=False):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.stderr.write(' '.join(map(str, cmd)) + '\n' + r.stderr[-3000:]); raise SystemExit(f'ffmpeg hatası ({cmd[0]})')
    return r


def sure(f):
    return float(calis(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(f)]).stdout.strip())


def ses_var(f):
    return 'audio' in calis(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type', '-of', 'csv=p=0', str(f)]).stdout


def olc(f, a=None, b=None, af=''):
    """EBU R128: (integrated LUFS, true peak dBTP)"""
    cmd = ['ffmpeg', '-hide_banner', '-nostats']
    if a is not None: cmd += ['-ss', f'{a:.3f}', '-to', f'{b:.3f}']
    cmd += ['-i', str(f), '-vn', '-af', (af + ',' if af else '') + 'ebur128=peak=true', '-f', 'null', '-']
    err = calis(cmd).stderr
    m = re.findall(r'I:\s+(-?[\d.]+) LUFS', err); I = float(m[-1]) if m else -70.0
    tp = re.findall(r'Peak:\s+(-?[\d.]+|-inf) dBFS', err)
    return I, (float(tp[-1]) if tp and tp[-1] != '-inf' else -99.0)


# ------------------------------------------------------------------ SRT
def srt_oku(f):
    txt = Path(f).read_text(encoding='utf-8-sig').replace('\r\n', '\n')
    out = []
    for blok in re.split(r'\n\s*\n', txt.strip()):
        sat = blok.strip().split('\n')
        m = next((re.match(r'(\d+):(\d+):(\d+)[,.](\d+)\s*-->\s*(\d+):(\d+):(\d+)[,.](\d+)', s) for s in sat if '-->' in s), None)
        if not m: continue
        g = list(map(int, m.groups()))
        s = g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 1000; e = g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 1000
        i = next(k for k, x in enumerate(sat) if '-->' in x)
        out.append((s, e, '\n'.join(sat[i + 1:]).strip()))
    return out


def zt(x):
    ms = int(round(x * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f'{h:02d}:{m:02d}:{s:02d},{ms:03d}'


def sar(metin, n=42):
    """altyazı satırı en çok ~42 karakter, en çok 2 satır"""
    if len(metin) <= n: return metin
    k = metin.split(); en = None
    for i in range(1, len(k)):
        a, b = ' '.join(k[:i]), ' '.join(k[i:])
        d = max(len(a), len(b))
        if en is None or d < en[0]: en = (d, a + '\n' + b)
    return en[1]


def gecis_srt(gid, Z):
    """zaman.json ifadelerinden cümle cümle altyazı (klibin kendi zamanı)"""
    g = Z['gecisler'][gid]; L = Z['LEAD']; out = []; buf = []
    for p in g['ifadeler']:
        buf.append(p)
        if re.search(r'[.!?…]$', p['metin']) or p is g['ifadeler'][-1]:
            metin = ' '.join(x['metin'] for x in buf)
            if len(metin) > 84 and len(buf) > 1:             # uzun cümle: ifadelerden ikiye böl
                h = len(buf) // 2
                for parca in (buf[:h], buf[h:]): out.append((L + parca[0]['s'], L + parca[-1]['e'] + .25, sar(' '.join(x['metin'] for x in parca))))
            else:
                out.append((L + buf[0]['s'], L + buf[-1]['e'] + .25, sar(metin)))
            buf = []
    return out


# ------------------------------------------------------------------ plan
def plan_kur(kesim, kaynak, gdir, Z):
    """sıra → parça listesi: {tur, ad, dosya, a, b, fade_in, fade_out, kararma}"""
    P = []; Y = kesim.get('yumusak_gecis', 1.2); YI = kesim.get('ic_kesim_yumusak', .6)
    for ad in kesim['sira']:
        if ad in Z['gecisler']:
            f = Path(gdir) / f'{ad}.mp4'
            if not f.exists(): raise SystemExit(f'geçiş klibi yok: {f} (önce: node {KOK}/render.js)')
            P.append({'tur': 'gecis', 'ad': ad, 'dosya': str(f), 'a': 0.0, 'b': sure(f), 'fi': 0, 'fo': 0}); continue
        v = kesim['videolar'][ad]
        if ad not in kaynak: raise SystemExit(f'kaynak video verilmedi: {ad}=... (--kaynak)')
        f = kaynak[ad]; D = sure(f)
        a = float(v.get('baslangic') or 0); b = v.get('bitis')
        if b is None: print(f'UYARI: {ad} için bitis yok; videonun tamamı alınıyor ({D:.1f} sn). Bitiş ekranı ve abone çağrısı içeride kalır.'); b = D
        b = min(float(b), D)
        if v.get('sure') and abs(v['sure'] - D) > 1.0:
            print(f'UYARI: {ad} süresi {D:.2f} sn, kesim.json {v["sure"]} sn diyor: kesim saniyeleri kaymış olabilir, doğrula.')
        araliklar = [[a, b]]
        for c0, c1 in sorted(v.get('cikar', [])):
            yeni = []
            for x0, x1 in araliklar:
                if c1 <= x0 or c0 >= x1: yeni.append([x0, x1]); continue
                if c0 > x0: yeni.append([x0, c0])
                if c1 < x1: yeni.append([c1, x1])
            araliklar = yeni
        for k, (x0, x1) in enumerate(araliklar):
            P.append({'tur': 'video', 'ad': ad, 'dosya': str(f), 'a': x0, 'b': x1, 'fi': Y if k == 0 else YI, 'fo': Y if k == len(araliklar) - 1 else YI,
                      'kararma': v.get('kararma') if k == len(araliklar) - 1 else None, 'srt': v.get('srt')})
    for p in P: p['d'] = round((p['b'] - p['a']) * FPS) / FPS          # kare sınırına oturt
    return P


# ------------------------------------------------------------------ ara parçalar
def parca_kodla(p, i, isdir, kazanc, preset):
    out = Path(isdir) / f'p{i:03d}_{p["ad"]}.mkv'
    d = p['d']
    v = ['scale=1920:1080:force_original_aspect_ratio=decrease', 'pad=1920:1080:(ow-iw)/2:(oh-ih)/2:black', 'fps=30', 'setsar=1', 'format=yuv420p']
    if p['fi']: v.append(f'fade=t=in:st=0:d={p["fi"]}')
    if p['fo']: v.append(f'fade=t=out:st={d - p["fo"]:.3f}:d={p["fo"]}')
    fc = f'[0:v]{",".join(v)}[v0]'
    if p.get('kararma'):
        k = p['kararma']; L = min(float(k['son_saniye']), d); st = max(0.0, d - L)
        fc += (f';color=c=black:s=1920x1080:r=30:d={d:.3f},format=rgba,colorchannelmixer=aa={float(k["hedef_karanlik"]):.3f},'
               f'fade=t=in:st={st:.3f}:d={L - p["fo"]:.3f}:alpha=1[k];[v0][k]overlay=shortest=1:format=auto,format=yuv420p[v1]')
        vout = '[v1]'
    else:
        vout = '[v0]'
    a = [f'volume={kazanc:.2f}dB', 'aresample=48000', 'aformat=sample_fmts=s16:channel_layouts=stereo', 'apad', f'atrim=0:{d:.3f}', 'asetpts=N/SR/TB']
    if p['fi']: a.append(f'afade=t=in:st=0:d={p["fi"]}')
    if p['fo']: a.append(f'afade=t=out:st={d - p["fo"]:.3f}:d={p["fo"]}')
    giris = ['-ss', f'{p["a"]:.3f}', '-i', p['dosya']]
    if ses_var(p['dosya']):
        fc += f';[0:a]{",".join(a)}[a0]'
    else:                                                               # sessiz kaynak: boş ses
        giris += ['-f', 'lavfi', '-t', f'{d:.3f}', '-i', 'anullsrc=r=48000:cl=stereo']
        fc += f';[1:a]{",".join(a[1:])}[a0]'
    cmd = ['ffmpeg', '-y', '-v', 'error', *giris, '-filter_complex', fc, '-map', vout, '-map', '[a0]', '-t', f'{d:.3f}',
           '-c:v', 'libx264', '-preset', preset, '-crf', '17', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-g', '60', '-bf', '3',
           '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
           '-c:a', 'pcm_s16le', str(out)]
    calis(cmd)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--kaynak', nargs='+', default=[], help='ad=yol (sisifos ikaros narkissos orfeus gilgamis prometheus)')
    ap.add_argument('--srt', nargs='*', default=[], help='ad=yol ile SRT ekle ya da değiştir (Orfeus için)')
    ap.add_argument('--kesim', default=str(KOK / 'kesim.json'))
    ap.add_argument('--gecis', default=str(KOK / 'cikti' / 'gecis'))
    ap.add_argument('--cikti', default=str(KOK / 'cikti' / 'uyku_icin_mitoloji.mp4'))
    ap.add_argument('--is', dest='isdir', default=str(KOK / 'cikti' / '.montaj'))
    ap.add_argument('--hedef', type=float, default=-18.0)
    ap.add_argument('--tavan', type=float, default=-1.5)
    ap.add_argument('--preset', default='medium')
    ap.add_argument('--sadece-srt', action='store_true')
    ap.add_argument('--dogrula', action='store_true', help='her kesim noktasından önce/sonra kare ve 6 sn ses örneği çıkar (kulak ve göz denetimi)')
    A = ap.parse_args()

    kesim = json.loads(Path(A.kesim).read_text(encoding='utf-8'))
    Z = json.loads((KOK / 'zaman.json').read_text(encoding='utf-8'))
    kaynak = dict(x.split('=', 1) for x in A.kaynak)
    srt_ek = dict(x.split('=', 1) for x in A.srt)
    for k, f in kaynak.items():
        if not Path(f).exists(): raise SystemExit(f'yok: {f}')
    P = plan_kur(kesim, kaynak, A.gecis, Z)
    isdir = Path(A.isdir); isdir.mkdir(parents=True, exist_ok=True)
    cikti = Path(A.cikti); cikti.parent.mkdir(parents=True, exist_ok=True)

    # ---------------- zaman çizelgesi ve SRT
    t = 0.0; srt = []; cizelge = []
    for p in P:
        p['o'] = t
        if p['tur'] == 'gecis':
            for s, e, m in gecis_srt(p['ad'], Z): srt.append((t + s, t + min(e, p['d']), m))
        else:
            f = srt_ek.get(p['ad']) or (str(DEPO / p['srt']) if p.get('srt') else None)
            if not f:
                if p is next(q for q in P if q['ad'] == p['ad']): print(f'UYARI: {p["ad"]} için SRT yok; bu bölüm altyazısız (--srt {p["ad"]}=...)')
            else:
                for s, e, m in srt_oku(f):
                    s2, e2 = max(s, p['a']), min(e, p['a'] + p['d'])
                    if e2 - s2 < .3: continue
                    srt.append((t + s2 - p['a'], t + e2 - p['a'], m))
        cizelge.append(f'{zt(t)[:8]}  {p["ad"]:<11} {p["a"]:8.2f}–{p["a"] + p["d"]:8.2f}  ({p["d"]:.2f} sn)')
        t += p['d']
    srt.sort()
    srt_yol = cikti.with_suffix('.tr.srt')
    srt_yol.write_text('\n'.join(f'{i}\n{zt(s)} --> {zt(e)}\n{m}\n' for i, (s, e, m) in enumerate(srt, 1)), encoding='utf-8')
    print('\n'.join(cizelge)); print(f'toplam {t / 60:.1f} dk | SRT {len(srt)} altyazı → {srt_yol}')
    (cikti.with_suffix('.cizelge.txt')).write_text('\n'.join(cizelge) + f'\ntoplam {t:.2f} sn\n', encoding='utf-8')
    if A.sadece_srt: return

    if A.dogrula:                                                       # kesim noktalarında kare + ses örneği
        dd = isdir / 'dogrula'; dd.mkdir(exist_ok=True)
        for p in P:
            if p['tur'] != 'video': continue
            for ad, x in (('bas', p['a']), ('son', p['a'] + p['d'])):
                calis(['ffmpeg', '-y', '-v', 'error', '-ss', f'{max(0, x - .5):.2f}', '-i', p['dosya'], '-frames:v', '1', str(dd / f'{p["ad"]}_{ad}_{x:.1f}.jpg')])
                if ses_var(p['dosya']): calis(['ffmpeg', '-y', '-v', 'error', '-ss', f'{max(0, x - 3):.2f}', '-t', '6', '-i', p['dosya'], '-vn', '-ac', '1', str(dd / f'{p["ad"]}_{ad}_{x:.1f}.m4a')])
        print(f'doğrulama örnekleri: {dd}')

    # ---------------- kazançlar: video başına tutulan aralığın ölçümü
    kaz = {}
    for p in P:
        if p['tur'] == 'gecis': kaz[p['ad']] = 0.0; continue
        if p['ad'] in kaz: continue
        if not ses_var(p['dosya']): kaz[p['ad']] = 0.0; continue
        v = [q for q in P if q['ad'] == p['ad']]
        I, tp = olc(p['dosya'], v[0]['a'], v[-1]['a'] + v[-1]['d'])
        kaz[p['ad']] = A.hedef - I
        print(f'{p["ad"]}: {I:.1f} LUFS, tepe {tp:.1f} dBFS → kazanç {kaz[p["ad"]]:+.1f} dB')

    # ---------------- ara parçalar
    parcalar = []
    for i, p in enumerate(P):
        print(f'kodlanıyor {i + 1}/{len(P)}: {p["ad"]} ({p["d"]:.1f} sn)', flush=True)
        parcalar.append(parca_kodla(p, i, isdir, kaz[p['ad']], A.preset))
    liste = isdir / 'liste.txt'
    liste.write_text(''.join(f"file '{x.resolve()}'\n" for x in parcalar), encoding='utf-8')

    # ---------------- ses: birleştir, kompresör, ölç, kazanç + limiter
    ham = isdir / 'ses_ham.wav'
    calis(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', str(liste), '-vn',
           '-af', 'acompressor=threshold=-22dB:ratio=1.8:attack=25:release=350:knee=6', '-c:a', 'pcm_s24le', str(ham)])
    I, tp = olc(ham)
    g = A.hedef - I
    lim = 10 ** ((A.tavan - .5) / 20)                                  # örnek tepe limiter'ı: gerçek tepe için 0,5 dB pay
    son = isdir / 'ses_son.wav'
    calis(['ffmpeg', '-y', '-v', 'error', '-i', str(ham), '-af', f'volume={g:.2f}dB,alimiter=limit={lim:.4f}:attack=5:release=80:level=disabled', '-c:a', 'pcm_s24le', str(son)])

    # ---------------- son çıktı: görüntü kopyalanır, ses AAC
    calis(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', str(liste), '-i', str(son), '-map', '0:v', '-map', '1:a',
           '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-metadata:s:a:0', 'language=tur', '-metadata:s:v:0', 'language=tur',
           '-movflags', '+faststart', '-shortest', str(cikti)])
    I2, tp2 = olc(cikti)
    D = sure(cikti)
    print(f'\nHazır: {cikti}  {D / 60:.1f} dk, {cikti.stat().st_size / 1e6:.0f} MB | {I2:.1f} LUFS, gerçek tepe {tp2:.1f} dBTP (hedef {A.hedef}, tavan {A.tavan})')
    if abs(D - t) > .5: print(f'UYARI: çıktı süresi {D:.2f}, plan {t:.2f} sn: SRT kayabilir')
    print(f'SRT: {srt_yol}')


if __name__ == '__main__':
    main()
