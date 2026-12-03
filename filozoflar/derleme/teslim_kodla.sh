#!/bin/bash
# Teslim kopyaları (merkezin K2 kararı: YouTube kopyası H.265 iki geçiş, 8 bit, hvc1, BT.709; 43 dk ≤ 400 MiB).
# Girdi: is/ara_master.mp4 (birlestir.py video, ultrafast CRF 14 ara kopya) + is/derleme_ses.wav (−14 LUFS).
set -e
D=$(cd "$(dirname "$0")" && pwd); cd "$D"
M=is/ara_master.mp4; A=is/derleme_ses.wav; O=teslim/filozoflarin-hayati.mp4
C="-colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv"
X="-c:v libx265 -preset medium -b:v 1080k -pix_fmt yuv420p -tag:v hvc1"
ffmpeg -v error -y -i $M -an $X -x265-params "pass=1:stats=is/x265.log:log-level=error" $C -f null -
ffmpeg -v error -y -i $M -i $A -map 0:v -map 1:a $X -x265-params "pass=2:stats=is/x265.log:log-level=error" $C \
  -c:a aac -b:a 192k -ar 48000 -metadata:s:a:0 language=tur -movflags +faststart $O
# telefon: 720p H.265 CRF 30, ses YouTube kopyasından
ffmpeg -v error -y -i $O -map 0:v -map 0:a -vf scale=1280:720:flags=lanczos -c:v libx265 -preset medium -crf 30 -pix_fmt yuv420p -tag:v hvc1 -x265-params log-level=error $C -c:a copy -movflags +faststart teslim/filozoflarin-hayati-telefon.mp4
rm -f is/x265.log*
ls -la teslim
