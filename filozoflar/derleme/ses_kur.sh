#!/bin/bash
# Bölüm kopyasında sesi baştan kurar: build_vo → sessizlestir → score (müzik, efekt) → mix (−14 LUFS)
# ./ses_kur.sh <bölüm> ...
set -e
D=$(cd "$(dirname "$0")" && pwd)
for b in "$@"; do
  cd "$D/is/$b"
  python3 tools/build_vo.py | tail -1
  python3 "$D/sessizlestir.py" "$b"
  python3 audio/score.py > /dev/null
  STEM=efekt python3 audio/score.py > /dev/null
  python3 audio/mix_ffmpeg.py | tail -2
  echo "== $b tamam"
done
