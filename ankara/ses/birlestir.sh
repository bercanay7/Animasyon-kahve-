#!/bin/bash
# Pilotu birleştirir: ses + gömülü altyazı. Yazı tipi klasörü verilmezse altyazı başka tiple basılır ve yama kayar.
# bash birlestir.sh GORUNTU.mp4 SES.wav ALTYAZI.ass CIKTI.mp4 [CRF]
F="$(cd "$(dirname "$0")/../film/font" && pwd)"
ffmpeg -y -loglevel error -i "$1" -i "$2" -vf "ass=$3:fontsdir=$F" -c:v libx264 -preset veryfast -crf "${5:-19}" -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 384k -shortest -movflags +faststart "$4"
