#!/bin/bash
# Kalan bölümleri sırayla, yalnız gereken saniyelerle ve sessiz render eder (ses birleşimde eklenir); parça önbelleği iş bitince silinir.
D=$(cd "$(dirname "$0")" && pwd)
for x in "epiktetos 525.0" "seneca 490.4" "marcus 448.9" "aristoteles 374.835"; do
  set -- $x; b=$1; e=$2
  cd "$D/is/$b" && ARALIK=0-$e NOAUDIO=1 node "$D/is/$b/render.js" "$D/is/$b/video.mp4" > "/tmp/claude-0/render_$b.log" 2>&1 && rm -rf "$D/is/$b"/.parts* && echo "$b bitti $(date +%T)" || echo "$b HATA $(date +%T)"
done
