#!/usr/bin/env bash
# Videoyu Gemini 4 Neon'a (Antigravity CLI, kullanıcının Google AI Pro girişi) doğrudan izletir.
# Kullanım: araclar/izle/izle.sh VIDEO.mp4 ISTEM.txt CIKTI.md [model]
# Video read_file ile çok kipli girdi olarak açılır (1 kare/sn + sesin tamamı); ffmpeg yolu yasak
# (Neon o yola girince 43 sn'lik Shorts'ta 14 dk'da bitiremedi).
set -euo pipefail
VIDEO=$(realpath "$1"); ISTEM=$(realpath "$2"); CIKTI=$(realpath -m "$3"); MODEL=${4:-"Gemini 4 Neon (High)"}
S=${AGY_KOK:-/tmp/claude-0/agy}            # ikili ve giriş burada; kap yeniden başlarsa README'deki kurulum
AGY="$S/agy_bin/agy"; export HOME="$S/agy_home"
[ -x "$AGY" ] || { echo "agy yok: araclar/izle/README.md 'Kurulum'"; exit 2; }
"$AGY" login --status >/dev/null || { echo "Giriş yok: README 'Giriş' (kullanıcıdan tek kullanımlık kod)"; exit 3; }
IS=$(mktemp -d "$S/izle.XXXX"); ln -s "$VIDEO" "$IS/video.mp4"
cd "$IS"
ON="Bu klasördeki video.mp4'ü YALNIZ read_file ile çok kipli girdi olarak aç. ffmpeg, python ya da başka komut ÇALIŞTIRMA, dosya yazma. Önce videoyu görüntü+ses olarak alıp almadığını söyle; alamıyorsan 'doğrudan izleyemiyorum' yaz ve dur. İzlediğini kanıtlamak için anlatıcının ilk ve son cümlesini kelimesi kelimesine yaz. Uydurma; saniye altı şeylerden emin değilsen söyle (1 kare/sn örnekleme)."
timeout "${IZLE_SURE:-1800}" "$AGY" --sandbox -p "$ON

$(cat "$ISTEM")" --model "$MODEL" --print-timeout "${IZLE_SURE:-1800}s" > "$CIKTI" 2>&1 || true
cd /; rm -rf "${IS:?}"
tail -c 300 "$CIKTI"
