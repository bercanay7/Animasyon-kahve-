#!/usr/bin/env bash
# Videoyu Gemini 4 Neon'a (Antigravity CLI, kullanıcının Google AI Pro girişi) doğrudan izletir.
# Kullanım: araclar/izle/izle.sh VIDEO.mp4 ISTEM.txt CIKTI.md [model]
# Video read_file ile çok kipli girdi olarak açılır (1 kare/sn + sesin tamamı); ffmpeg yolu yasak
# (Neon o yola girince 43 sn'lik Shorts'ta 14 dk'da bitiremedi).
set -euo pipefail
VIDEO=$(realpath "$1"); ISTEM=$(realpath "$2"); CIKTI=$(realpath -m "$3"); MODEL=${4:-"Gemini Neon (High)"}
S=${AGY_KOK:-/tmp/claude-0/agy}            # ikili ve giriş burada; kap yeniden başlarsa README'deki kurulum
AGY="$S/agy_bin/agy"; export HOME="$S/agy_home"
[ -x "$AGY" ] || { echo "agy yok: araclar/izle/README.md 'Kurulum'"; exit 2; }
"$AGY" login --status >/dev/null || { echo "Giriş yok: README 'Giriş' (kullanıcıdan tek kullanımlık kod)"; exit 3; }
IS=$(mktemp -d "$S/izle.XXXX")
# Küçük kopya (720p, ≤ ~8 MiB): büyük medya her turda yeniden gönderiliyor ve turu kilitliyor (agy issue #2094).
# IZLE_HAZIR=1: kopya zaten küçültülmüş, olduğu gibi verilir (14 dakikalık film 2 kare/sn, 640 px, mono 40k ile ≈ 10 MB).
if [ "${IZLE_HAZIR:-0}" = 1 ]; then cp "$VIDEO" "$IS/video.mp4"; else
ffmpeg -v error -y -i "$VIDEO" -vf "scale='min(1280,iw)':-2" -c:v libx264 -crf 28 -preset veryfast -c:a aac -b:a 96k "$IS/video.mp4"
fi
cd "$IS"
ON="Bu klasördeki video.mp4'ü YALNIZ read_file ile çok kipli girdi olarak aç. ffmpeg, python ya da başka komut ÇALIŞTIRMA, dosya yazma. Önce videoyu görüntü+ses olarak alıp almadığını söyle; alamıyorsan 'doğrudan izleyemiyorum' yaz ve dur. İzlediğini kanıtlamak için anlatıcının ilk ve son cümlesini kelimesi kelimesine yaz. Uydurma; saniye altı şeylerden emin değilsen söyle (1 kare/sn örnekleme)."
# ffmpeg/komut yasağı istemle değil izinle (yalnız bu koşu için; kalıcı ayarı değiştirmez).
AYAR='{"permissions":{"deny":["command(*)","write_file(*)"]}}'
KOD=0; timeout "${IZLE_SURE:-1800}" "$AGY" --sandbox --settings "$AYAR" -p "$ON

$(cat "$ISTEM")" --model "$MODEL" --print-timeout "${IZLE_SURE:-1800}s" > "$CIKTI" 2>&1 || KOD=$?
cd /; rm -rf "${IS:?}"
# Çıkış 0 "izledi" demek değil: engellenen araç headless'ta sessizce reddediliyor.
grep -q -i "auto-denied\|doğrudan izleyemiyorum\|AGY_ERROR" "$CIKTI" && echo "UYARI: koşu tam değil (izin reddi, izleyememe ya da hata); çıktıyı oku."
echo "çıkış kodu: $KOD (3 = zaman aşımı)"
tail -c 300 "$CIKTI"
