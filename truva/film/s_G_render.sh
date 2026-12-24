#!/bin/bash
# G'nin 540p mp4'ü: 4 saniyelik dilimler, tek süreç. kullanım: bash s_G_render.sh [bas bit]   (hikâye zamanı)
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1 BOY=${BOY:-540}; O=/tmp/claude-0/s/168265060195/scratchpad/truva/sahne_G/dilim; mkdir -p $O; P=/root/.venv-buyut/bin/python3
$P - "$@" <<'Y' > $O/liste
import sys, zaman as Z
a, b = Z.Z['SAHNE']['G'], Z.Z['SAHNE']['H']; s, e = (float(sys.argv[1]), float(sys.argv[2])) if len(sys.argv) > 2 else (a, b); n0 = round(Z.video(a+1e-4)*30); i = n0; son = round(Z.video(b-1e-4)*30)
while i < son:
    j = min(i+120, son); t0, t1 = Z.hikaye(i/30)[0], Z.hikaye(j/30)[0]
    if t1 > s and t0 < e: print(i/30, j/30, f'{i:06d}')
    i = j
Y
while read a b n; do nice -n 5 $P film.py parca $a $b $O/$n.mp4 >/dev/null 2>$O/$n.err || { echo "HATA $n"; tail -3 $O/$n.err; }; done < $O/liste
ls $O/*.mp4 | sort | sed "s/^/file '/;s/$/'/" > $O/birles.txt; ffmpeg -v error -y -f concat -safe 0 -i $O/birles.txt -c copy $O/../G_540.mp4; echo BITTI $(date +%H:%M:%S)
