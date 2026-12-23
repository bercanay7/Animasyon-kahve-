#!/usr/bin/env bash
# son_render.sh KLASOR FPS SURE [SUREC=4] [PARCA_SN=15] : filmi kısa parçalara bölüp paralel çizer; biten parça yeniden çizilmez (yarıda kalırsa aynı komut sürdürür).
# Bir sahne değişince o parçaların p_*.mp4 dosyası silinir, komut yeniden koşar. Depo kökünden.
set -u; D=$1; F=$2; S=$3; N=${4:-4}; P=${5:-15}; mkdir -p "$D"
python3 - "$F" "$S" "$P" > "$D/liste" <<'P'
import sys; f,s,p=int(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]); n=round(s*f); k=round(p*f)
for i,a in enumerate(range(0,n,k)): print(f'{i:03d}', a/f, min(a+k,n)/f)
P
export D F PRESET=${PRESET:-ultrafast} CRF=${CRF:-12}
xargs -P "$N" -L1 bash -c '[ -f "$D/p_$0.mp4" ] || { nice node mitolojiler/tools/film_render.js VIDEO "$D/y_$0.mp4" $1 $2 $F >> "$D/gunluk" 2>&1 && mv "$D/y_$0.mp4" "$D/p_$0.mp4"; }' < "$D/liste"
cut -d' ' -f1 "$D/liste" | while read i; do echo "file 'p_$i.mp4'"; done > "$D/birlestir"
E=$(while read i _; do [ -f "$D/p_$i.mp4" ] || echo -n "$i "; done < "$D/liste"); [ -z "$E" ] && echo BITTI || { echo "EKSIK $E"; exit 1; }   # tek dosyaya birleştirilmez (8 GB, dakikalar): kodlama birlestir listesini okur
