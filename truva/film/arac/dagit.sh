#!/bin/bash
# dagit.sh IS HARFLER : eksik 1080p dilimleri (verilen sahneler) IS koşut listeye böler, çizer. Aynı dilimi iki süreç birden çizmesin: aynı anda bir kez çalıştırılır.
A=$(cd "$(dirname "$0")" && pwd); PY=${PY:-/root/.venv-buyut/bin/python3}; export BOY=1080 FPS=30 OMP_NUM_THREADS=1; L=$(mktemp); $PY $A/eksik.py | grep "^[$2] " | awk '{print $2" "$3}' > $L; wc -l < $L
for i in $(seq 0 $(($1-1))); do (awk -v n=$1 -v i=$i 'NR%n==i' $L | while read a b; do nice -n 12 $PY $A/../render.py yok.mp4 --birlestirme --a $a --b $b --is 1 | tail -1; done) & done; wait; $PY $A/eksik.py | grep -c "^[$2] "
