#!/usr/bin/env bash
# Senkron ölçümü için videonun bir parçasını K kat yavaşlatır (ses ve görüntü birlikte; göreli kayma korunur).
# Neon 1 kare/sn örnekliyor; K=4 ile gerçek zamanda 4 kare/sn olur. Neon'a farkı K'ya bölmesini söyle (istem_kayma.txt).
# Kullanım: araclar/izle/yavas.sh GIRDI.mp4 BASLANGIC_SN SURE_SN CIKTI.mp4 [K=4]
set -euo pipefail
K=${5:-4}; AT=""; k=$K; while [ "$k" -gt 1 ]; do AT="${AT:+$AT,}atempo=0.5"; k=$((k/2)); done
ffmpeg -v error -y -ss "$2" -t "$3" -i "$1" -filter_complex "[0:v]setpts=${K}*PTS[v];[0:a]${AT}[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 23 -preset veryfast -c:a aac "$4"
